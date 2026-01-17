#!/usr/bin/env python3
"""
OpenAlex 心理学文献搜索工具 v0.0.2

修复：概念过滤现在使用正确的 OpenAlex URL 格式
新增：支持多概念 OR 搜索、分页、缓存、调试模式

用法:
    python search_openalex.py "search terms" [options]

示例:
    python search_openalex.py "cognitive behavioral therapy depression"
    python search_openalex.py "mindfulness" --concept Psychology --from-year 2020
    python search_openalex.py "ADHD" --concepts Psychology,Neuroscience --cited-by-count ">50"
    python search_openalex.py "emotion regulation" --page 2 --per-page 100
"""

import argparse
import json
import sys
import os
import hashlib
from urllib.parse import quote, urlencode
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    print("Error: requests library required. Install with: pip install requests")
    sys.exit(1)

# 心理学相关概念 - 使用完整 OpenAlex URL 格式
PSYCHOLOGY_CONCEPTS = {
    "Psychology": "https://openalex.org/C15744967",
    "Clinical Psychology": "https://openalex.org/C144024400",
    "Cognitive Psychology": "https://openalex.org/C138885662",
    "Social Psychology": "https://openalex.org/C134560507",
    "Developmental Psychology": "https://openalex.org/C2908647359",
    "Neuroscience": "https://openalex.org/C86803240",
    "Psychiatry": "https://openalex.org/C2779134604",
    "Mental Health": "https://openalex.org/C2778407487",
    "Cognitive Science": "https://openalex.org/C41008148",
    "Behavioral Neuroscience": "https://openalex.org/C28490314",
    "Psychotherapy": "https://openalex.org/C2778793908",
    "Anxiety": "https://openalex.org/C2777462167",
    "Depression": "https://openalex.org/C2777023890",
}

BASE_URL = "https://api.openalex.org/works"
CACHE_DIR = Path(__file__).parent / ".cache"


def get_cache_path(query_hash: str) -> Path:
    """获取缓存文件路径"""
    CACHE_DIR.mkdir(exist_ok=True)
    return CACHE_DIR / f"{query_hash}.json"


def get_query_hash(params: dict) -> str:
    """生成查询参数的哈希值"""
    param_str = json.dumps(params, sort_keys=True)
    return hashlib.md5(param_str.encode()).hexdigest()[:12]


def load_cache(query_hash: str, max_age_hours: int = 24) -> dict | None:
    """加载缓存结果"""
    cache_path = get_cache_path(query_hash)
    if not cache_path.exists():
        return None

    try:
        with open(cache_path, "r", encoding="utf-8") as f:
            cached = json.load(f)

        # 检查缓存是否过期
        cached_time = datetime.fromisoformat(cached.get("cached_at", "2000-01-01"))
        age_hours = (datetime.now() - cached_time).total_seconds() / 3600
        if age_hours > max_age_hours:
            return None

        return cached
    except Exception:
        return None


def save_cache(query_hash: str, data: dict):
    """保存结果到缓存"""
    cache_path = get_cache_path(query_hash)
    data["cached_at"] = datetime.now().isoformat()
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def build_filter(args) -> str | None:
    """构建 OpenAlex API 过滤器"""
    filters = []

    # 概念过滤 - 支持单个或多个概念
    if args.concept:
        concept_id = PSYCHOLOGY_CONCEPTS.get(args.concept)
        if concept_id:
            filters.append(f"concepts.id:{concept_id}")
        elif args.concept.startswith("https://"):
            filters.append(f"concepts.id:{args.concept}")

    # 多概念 OR 搜索
    if args.concepts:
        concept_list = [c.strip() for c in args.concepts.split(",")]
        concept_ids = []
        for c in concept_list:
            if c in PSYCHOLOGY_CONCEPTS:
                concept_ids.append(PSYCHOLOGY_CONCEPTS[c])
            elif c.startswith("https://"):
                concept_ids.append(c)
        if concept_ids:
            # OpenAlex 使用 | 作为 OR 操作符
            filters.append(f"concepts.id:{('|'.join(concept_ids))}")

    # 年份过滤 - OpenAlex 使用 publication_year:>YYYY 或 publication_year:<YYYY
    if args.from_year:
        filters.append(f"publication_year:>{args.from_year - 1}")
    if args.to_year:
        filters.append(f"publication_year:<{args.to_year + 1}")

    # 引用数过滤
    if args.cited_by_count:
        filters.append(f"cited_by_count:{args.cited_by_count}")

    # 开放获取
    if args.open_access:
        filters.append("is_oa:true")

    # 类型过滤
    if args.type:
        filters.append(f"type:{args.type}")
    elif args.peer_reviewed:
        filters.append("type:journal-article")

    return ",".join(filters) if filters else None


def search_openalex(query: str, args, debug: bool = False) -> dict:
    """执行 OpenAlex 搜索"""
    params = {
        "search": query,
        "per_page": min(args.per_page, 200),
        "page": args.page,
        "mailto": args.email or "research@example.com",
    }

    filter_str = build_filter(args)
    if filter_str:
        params["filter"] = filter_str

    # 排序
    sort_map = {
        "cited": "cited_by_count:desc",
        "recent": "publication_date:desc",
        "relevance": "relevance_score:desc",
        "oldest": "publication_date:asc",
    }
    if args.sort in sort_map:
        params["sort"] = sort_map[args.sort]

    # 选择返回的字段以减少响应大小
    params["select"] = ",".join([
        "id", "title", "publication_year", "doi", "authorships",
        "primary_location", "cited_by_count", "open_access",
        "abstract_inverted_index", "concepts", "type"
    ])

    if debug:
        print(f"[DEBUG] API URL: {BASE_URL}", file=sys.stderr)
        print(f"[DEBUG] Params: {json.dumps(params, indent=2)}", file=sys.stderr)

    # 检查缓存
    if not args.no_cache:
        query_hash = get_query_hash(params)
        cached = load_cache(query_hash)
        if cached:
            print("[INFO] Using cached results", file=sys.stderr)
            return cached

    try:
        response = requests.get(BASE_URL, params=params, timeout=30)

        if debug:
            print(f"[DEBUG] Response status: {response.status_code}", file=sys.stderr)
            print(f"[DEBUG] Request URL: {response.url}", file=sys.stderr)

        response.raise_for_status()
        data = response.json()

        # 保存缓存
        if not args.no_cache:
            save_cache(query_hash, data)

        return data
    except requests.RequestException as e:
        print(f"Error: API request failed: {e}", file=sys.stderr)
        if debug and hasattr(e, 'response') and e.response is not None:
            print(f"[DEBUG] Response text: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)


def reconstruct_abstract(inverted_index: dict | None) -> str:
    """从倒排索引重建摘要文本"""
    if not inverted_index:
        return ""

    # 创建位置到词的映射
    position_word = {}
    for word, positions in inverted_index.items():
        for pos in positions:
            position_word[pos] = word

    # 按位置排序并拼接
    if not position_word:
        return ""

    max_pos = max(position_word.keys())
    words = [position_word.get(i, "") for i in range(max_pos + 1)]
    return " ".join(words)


def format_authors_apa(authors: list) -> str:
    """格式化作者为 APA 格式"""
    if not authors:
        return "Unknown Author"

    formatted = []
    for author in authors[:20]:
        name = author.get("author", {}).get("display_name", "Unknown")
        parts = name.split()
        if len(parts) >= 2:
            # Last, F. M.
            last = parts[-1]
            initials = " ".join(f"{p[0]}." for p in parts[:-1])
            formatted.append(f"{last}, {initials}")
        else:
            formatted.append(name)

    if len(authors) > 20:
        return ", ".join(formatted[:19]) + ", ... " + formatted[-1]
    elif len(formatted) == 1:
        return formatted[0]
    elif len(formatted) == 2:
        return f"{formatted[0]}, & {formatted[1]}"
    else:
        return ", ".join(formatted[:-1]) + f", & {formatted[-1]}"


def format_result(work: dict) -> dict:
    """格式化单个搜索结果"""
    # 基本信息
    title = work.get("title", "Untitled") or "Untitled"
    year = work.get("publication_year", "n.d.")
    doi = work.get("doi", "") or ""

    # 作者
    authors = format_authors_apa(work.get("authorships", []))

    # 期刊信息
    primary_location = work.get("primary_location") or {}
    source = primary_location.get("source") or {}
    journal = source.get("display_name", "Unknown Source") or "Unknown Source"

    # 引用数
    cited_by = work.get("cited_by_count", 0) or 0

    # 开放获取
    oa_info = work.get("open_access") or {}
    is_oa = oa_info.get("is_oa", False)
    oa_url = oa_info.get("oa_url", "") or ""

    # 摘要
    abstract = reconstruct_abstract(work.get("abstract_inverted_index"))

    # 概念
    concepts = [
        {"name": c.get("display_name"), "score": c.get("score")}
        for c in (work.get("concepts") or [])[:5]
    ]

    # APA 格式引用
    apa_citation = f"{authors} ({year}). {title}. *{journal}*."
    if doi:
        apa_citation += f" {doi}"

    return {
        "title": title,
        "authors": authors,
        "year": year,
        "journal": journal,
        "doi": doi,
        "cited_by_count": cited_by,
        "is_open_access": is_oa,
        "oa_url": oa_url,
        "apa_citation": apa_citation,
        "openalex_id": work.get("id", ""),
        "abstract": abstract[:500] + "..." if len(abstract) > 500 else abstract,
        "concepts": concepts,
        "type": work.get("type", ""),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Search OpenAlex for psychology literature (v0.0.2)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Available concepts:
  Psychology, Clinical Psychology, Cognitive Psychology, Social Psychology,
  Developmental Psychology, Neuroscience, Psychiatry, Mental Health,
  Cognitive Science, Behavioral Neuroscience, Psychotherapy, Anxiety, Depression

Examples:
  %(prog)s "cognitive behavioral therapy" --from-year 2020
  %(prog)s "mindfulness depression" --concept Psychology --cited-by-count ">100"
  %(prog)s "ADHD" --concepts "Psychology,Neuroscience" --open-access
        """
    )
    parser.add_argument("query", help="Search query")
    parser.add_argument(
        "--concept",
        choices=list(PSYCHOLOGY_CONCEPTS.keys()),
        help="Filter by single psychology concept",
    )
    parser.add_argument(
        "--concepts",
        help="Filter by multiple concepts (comma-separated, OR logic)",
    )
    parser.add_argument("--from-year", type=int, help="Start year (inclusive)")
    parser.add_argument("--to-year", type=int, help="End year (inclusive)")
    parser.add_argument(
        "--cited-by-count",
        help="Citation filter (e.g., '>10', '>50', '100-500')",
    )
    parser.add_argument(
        "--open-access",
        action="store_true",
        help="Only open access articles",
    )
    parser.add_argument(
        "--peer-reviewed",
        action="store_true",
        help="Only peer-reviewed journal articles",
    )
    parser.add_argument(
        "--type",
        choices=["journal-article", "book-chapter", "dissertation", "book", "review"],
        help="Filter by work type",
    )
    parser.add_argument(
        "--sort",
        choices=["relevance", "cited", "recent", "oldest"],
        default="relevance",
        help="Sort order (default: relevance)",
    )
    parser.add_argument(
        "--per-page",
        type=int,
        default=50,
        help="Results per page (max 200, default: 50)",
    )
    parser.add_argument(
        "--page",
        type=int,
        default=1,
        help="Page number (default: 1)",
    )
    parser.add_argument("--email", help="Your email for polite API usage")
    parser.add_argument("--output", "-o", help="Output JSON file")
    parser.add_argument(
        "--format",
        choices=["json", "apa", "brief", "tsv"],
        default="brief",
        help="Output format (default: brief)",
    )
    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Disable caching",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug output",
    )

    args = parser.parse_args()

    print(f"Searching OpenAlex for: {args.query}", file=sys.stderr)

    data = search_openalex(args.query, args, debug=args.debug)

    meta = data.get("meta", {})
    total_count = meta.get("count", 0)
    per_page = meta.get("per_page", args.per_page)
    total_pages = (total_count + per_page - 1) // per_page if per_page > 0 else 0

    results = {
        "query": args.query,
        "total_count": total_count,
        "page": args.page,
        "per_page": per_page,
        "total_pages": total_pages,
        "search_date": datetime.now().isoformat(),
        "filters": {
            "concept": args.concept,
            "concepts": args.concepts,
            "from_year": args.from_year,
            "to_year": args.to_year,
            "cited_by_count": args.cited_by_count,
            "open_access": args.open_access,
            "peer_reviewed": args.peer_reviewed,
            "type": args.type,
        },
        "results": [format_result(w) for w in data.get("results", [])],
    }

    print(f"Found {total_count} results (page {args.page}/{total_pages})", file=sys.stderr)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"Results saved to: {args.output}", file=sys.stderr)
    elif args.format == "json":
        print(json.dumps(results, indent=2, ensure_ascii=False))
    elif args.format == "apa":
        for r in results["results"]:
            print(r["apa_citation"])
            print()
    elif args.format == "tsv":
        # TSV 格式便于导入 Excel
        print("Title\tAuthors\tYear\tJournal\tDOI\tCited By\tOpen Access")
        for r in results["results"]:
            print(f"{r['title']}\t{r['authors']}\t{r['year']}\t{r['journal']}\t{r['doi']}\t{r['cited_by_count']}\t{r['is_open_access']}")
    else:
        for i, r in enumerate(results["results"], 1):
            print(f"{i}. {r['title']} ({r['year']})")
            print(f"   Authors: {r['authors']}")
            print(f"   Journal: {r['journal']}")
            print(f"   Cited by: {r['cited_by_count']}")
            if r["doi"]:
                print(f"   DOI: {r['doi']}")
            if r["concepts"]:
                concepts_str = ", ".join(c["name"] for c in r["concepts"] if c["name"])
                print(f"   Concepts: {concepts_str}")
            print()


if __name__ == "__main__":
    main()
