#!/usr/bin/env python3
"""
文献搜索结果聚合与去重工具 v0.0.2

功能：
- 合并多个数据库的搜索结果
- 基于 DOI 和标题相似度去重
- 按引用数、年份等排序
- 输出多种格式（JSON、Markdown、TSV、RIS）

用法:
    python aggregate_results.py file1.json file2.json [options]

示例:
    python aggregate_results.py openalex.json semantic.json --deduplicate
    python aggregate_results.py *.json --sort cited --format markdown -o combined.md
    python aggregate_results.py results/*.json --export-ris -o references.ris
"""

import argparse
import json
import sys
import re
from datetime import datetime
from pathlib import Path
from difflib import SequenceMatcher

try:
    from unidecode import unidecode
    HAS_UNIDECODE = True
except ImportError:
    HAS_UNIDECODE = False


def normalize_title(title: str) -> str:
    """规范化标题用于比较"""
    if not title:
        return ""

    # 转换为小写
    title = title.lower()

    # 移除 Unicode 重音符号
    if HAS_UNIDECODE:
        title = unidecode(title)

    # 移除标点符号和多余空格
    title = re.sub(r'[^\w\s]', ' ', title)
    title = re.sub(r'\s+', ' ', title).strip()

    return title


def normalize_doi(doi: str) -> str:
    """规范化 DOI"""
    if not doi:
        return ""

    # 提取 DOI 核心部分
    doi = doi.lower().strip()
    doi = re.sub(r'^https?://(dx\.)?doi\.org/', '', doi)
    doi = re.sub(r'^doi:', '', doi)

    return doi


def title_similarity(title1: str, title2: str) -> float:
    """计算两个标题的相似度（0-1）"""
    t1 = normalize_title(title1)
    t2 = normalize_title(title2)

    if not t1 or not t2:
        return 0.0

    return SequenceMatcher(None, t1, t2).ratio()


def is_duplicate(item1: dict, item2: dict, threshold: float = 0.9) -> bool:
    """判断两条记录是否重复"""
    # 首先检查 DOI
    doi1 = normalize_doi(item1.get("doi", ""))
    doi2 = normalize_doi(item2.get("doi", ""))

    if doi1 and doi2:
        return doi1 == doi2

    # 如果没有 DOI，检查标题相似度
    title1 = item1.get("title", "")
    title2 = item2.get("title", "")

    similarity = title_similarity(title1, title2)
    return similarity >= threshold


def deduplicate(items: list, threshold: float = 0.9, verbose: bool = False) -> tuple[list, list]:
    """去除重复项，返回 (唯一项, 重复项)"""
    unique = []
    duplicates = []

    for item in items:
        is_dup = False
        for existing in unique:
            if is_duplicate(item, existing, threshold):
                is_dup = True
                duplicates.append({
                    "item": item,
                    "duplicate_of": existing.get("title", "Unknown")
                })
                if verbose:
                    print(f"[DUP] '{item.get('title', '')[:50]}...' = '{existing.get('title', '')[:50]}...'",
                          file=sys.stderr)
                break

        if not is_dup:
            unique.append(item)

    return unique, duplicates


def load_results(filepath: str) -> list:
    """加载 JSON 结果文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 支持不同的 JSON 结构
        if isinstance(data, list):
            return data
        elif isinstance(data, dict):
            if "results" in data:
                return data["results"]
            elif "items" in data:
                return data["items"]
            elif "data" in data:
                return data["data"]

        return []
    except Exception as e:
        print(f"Error loading {filepath}: {e}", file=sys.stderr)
        return []


def sort_results(items: list, sort_by: str, reverse: bool = True) -> list:
    """排序结果"""
    def get_sort_key(item):
        if sort_by == "cited":
            return item.get("cited_by_count", 0) or 0
        elif sort_by == "year":
            return item.get("year", 0) or item.get("publication_year", 0) or 0
        elif sort_by == "title":
            return item.get("title", "").lower()
        elif sort_by == "author":
            return item.get("authors", "").lower()
        else:
            return 0

    return sorted(items, key=get_sort_key, reverse=reverse)


def format_markdown(items: list, include_abstract: bool = False) -> str:
    """格式化为 Markdown"""
    lines = [
        f"# 文献搜索结果",
        f"",
        f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"**文献数量**: {len(items)}",
        f"",
        "---",
        ""
    ]

    for i, item in enumerate(items, 1):
        title = item.get("title", "Untitled")
        authors = item.get("authors", "Unknown")
        year = item.get("year", item.get("publication_year", "n.d."))
        journal = item.get("journal", "Unknown")
        doi = item.get("doi", "")
        cited = item.get("cited_by_count", 0)

        lines.append(f"## {i}. {title}")
        lines.append("")
        lines.append(f"- **Authors**: {authors}")
        lines.append(f"- **Year**: {year}")
        lines.append(f"- **Journal**: {journal}")
        lines.append(f"- **Cited by**: {cited}")
        if doi:
            lines.append(f"- **DOI**: [{doi}]({doi})")

        if include_abstract and item.get("abstract"):
            lines.append("")
            lines.append(f"**Abstract**: {item['abstract']}")

        lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def format_tsv(items: list) -> str:
    """格式化为 TSV（可导入 Excel）"""
    headers = ["Title", "Authors", "Year", "Journal", "DOI", "Cited By", "Open Access", "Source"]
    lines = ["\t".join(headers)]

    for item in items:
        row = [
            item.get("title", "").replace("\t", " ").replace("\n", " "),
            item.get("authors", "").replace("\t", " "),
            str(item.get("year", item.get("publication_year", ""))),
            item.get("journal", "").replace("\t", " "),
            item.get("doi", ""),
            str(item.get("cited_by_count", 0)),
            str(item.get("is_open_access", False)),
            item.get("source", ""),
        ]
        lines.append("\t".join(row))

    return "\n".join(lines)


def format_ris(items: list) -> str:
    """格式化为 RIS（可导入 Zotero/EndNote）"""
    entries = []

    for item in items:
        entry = []
        entry.append("TY  - JOUR")  # 类型：期刊文章

        # 标题
        if item.get("title"):
            entry.append(f"TI  - {item['title']}")

        # 作者
        authors = item.get("authors", "")
        if authors:
            # 尝试分割作者
            if ", &" in authors:
                author_list = authors.replace(", &", ",").split(",")
            else:
                author_list = [authors]
            for author in author_list:
                author = author.strip()
                if author:
                    entry.append(f"AU  - {author}")

        # 年份
        year = item.get("year") or item.get("publication_year")
        if year:
            entry.append(f"PY  - {year}")

        # 期刊
        if item.get("journal"):
            entry.append(f"JO  - {item['journal']}")

        # DOI
        doi = item.get("doi", "")
        if doi:
            # 规范化 DOI
            doi = normalize_doi(doi)
            entry.append(f"DO  - {doi}")
            entry.append(f"UR  - https://doi.org/{doi}")

        # 摘要
        if item.get("abstract"):
            entry.append(f"AB  - {item['abstract']}")

        # 来源数据库
        if item.get("source"):
            entry.append(f"DB  - {item['source']}")

        entry.append("ER  - ")  # 记录结束
        entries.append("\n".join(entry))

    return "\n\n".join(entries)


def format_apa_list(items: list) -> str:
    """格式化为 APA 引用列表"""
    citations = []

    for item in items:
        citation = item.get("apa_citation", "")
        if not citation:
            # 生成 APA 引用
            authors = item.get("authors", "Unknown")
            year = item.get("year", item.get("publication_year", "n.d."))
            title = item.get("title", "Untitled")
            journal = item.get("journal", "")
            doi = item.get("doi", "")

            citation = f"{authors} ({year}). {title}."
            if journal:
                citation += f" *{journal}*."
            if doi:
                citation += f" {doi}"

        citations.append(citation)

    return "\n\n".join(citations)


def main():
    parser = argparse.ArgumentParser(
        description="Aggregate and deduplicate literature search results (v0.0.2)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s openalex.json semantic.json --deduplicate
  %(prog)s *.json --sort cited --format markdown -o results.md
  %(prog)s results/*.json --export-ris -o references.ris
  %(prog)s data.json --threshold 0.85 --verbose
        """
    )

    parser.add_argument("files", nargs="+", help="JSON files to aggregate")
    parser.add_argument(
        "--deduplicate", "-d",
        action="store_true",
        help="Remove duplicate entries"
    )
    parser.add_argument(
        "--threshold", "-t",
        type=float,
        default=0.9,
        help="Title similarity threshold for deduplication (default: 0.9)"
    )
    parser.add_argument(
        "--sort", "-s",
        choices=["cited", "year", "title", "author"],
        default="cited",
        help="Sort order (default: cited)"
    )
    parser.add_argument(
        "--reverse",
        action="store_true",
        default=True,
        help="Reverse sort order"
    )
    parser.add_argument(
        "--format", "-f",
        choices=["json", "markdown", "tsv", "apa", "ris"],
        default="json",
        help="Output format (default: json)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output file (default: stdout)"
    )
    parser.add_argument(
        "--export-ris",
        action="store_true",
        help="Export as RIS format (shortcut for --format ris)"
    )
    parser.add_argument(
        "--include-abstract",
        action="store_true",
        help="Include abstracts in output (markdown format)"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show detailed progress"
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show statistics only"
    )

    args = parser.parse_args()

    # 加载所有文件
    all_items = []
    sources = {}

    for filepath in args.files:
        path = Path(filepath)
        if not path.exists():
            print(f"Warning: File not found: {filepath}", file=sys.stderr)
            continue

        items = load_results(filepath)
        source_name = path.stem

        # 标记来源
        for item in items:
            item["source"] = item.get("source", source_name)

        all_items.extend(items)
        sources[source_name] = len(items)

        if args.verbose:
            print(f"Loaded {len(items)} items from {filepath}", file=sys.stderr)

    print(f"Total items loaded: {len(all_items)}", file=sys.stderr)

    # 去重
    duplicates = []
    if args.deduplicate:
        all_items, duplicates = deduplicate(all_items, args.threshold, args.verbose)
        print(f"After deduplication: {len(all_items)} unique, {len(duplicates)} duplicates removed",
              file=sys.stderr)

    # 排序
    all_items = sort_results(all_items, args.sort, args.reverse)

    # 统计信息
    if args.stats:
        print("\n=== Statistics ===", file=sys.stderr)
        print(f"Total unique items: {len(all_items)}", file=sys.stderr)
        print(f"Duplicates removed: {len(duplicates)}", file=sys.stderr)
        print("\nBy source:", file=sys.stderr)
        for source, count in sources.items():
            print(f"  {source}: {count}", file=sys.stderr)

        # 年份分布
        years = {}
        for item in all_items:
            year = item.get("year") or item.get("publication_year")
            if year:
                years[year] = years.get(year, 0) + 1

        print("\nBy year:", file=sys.stderr)
        for year in sorted(years.keys(), reverse=True)[:10]:
            print(f"  {year}: {years[year]}", file=sys.stderr)

        return

    # 格式化输出
    output_format = "ris" if args.export_ris else args.format

    if output_format == "json":
        output = json.dumps({
            "aggregated_at": datetime.now().isoformat(),
            "total_count": len(all_items),
            "duplicates_removed": len(duplicates),
            "sources": sources,
            "results": all_items
        }, indent=2, ensure_ascii=False)
    elif output_format == "markdown":
        output = format_markdown(all_items, args.include_abstract)
    elif output_format == "tsv":
        output = format_tsv(all_items)
    elif output_format == "apa":
        output = format_apa_list(all_items)
    elif output_format == "ris":
        output = format_ris(all_items)
    else:
        output = json.dumps(all_items, indent=2, ensure_ascii=False)

    # 输出
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Results saved to: {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
