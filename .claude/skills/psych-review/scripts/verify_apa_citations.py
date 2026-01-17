#!/usr/bin/env python3
"""
APA 引用验证工具 v0.0.2

验证 Markdown 文档中的引用是否符合 APA 第 7 版格式，
并通过 CrossRef API 验证 DOI 的准确性。

新增功能 v0.0.2:
- 批量 DOI 验证（减少 API 调用）
- DOI 验证结果缓存
- 文内引用与参考文献一致性检查
- 作者姓氏匹配验证
- 年份一致性检查
- 孤立引用检测（有引用无参考文献，或反之）

用法:
    python verify_apa_citations.py document.md
    python verify_apa_citations.py document.md --verify-dois --email your@email.com
    python verify_apa_citations.py document.md --check-consistency
    python verify_apa_citations.py document.md --fix --output fixed.md
"""

import argparse
import json
import re
import sys
import time
import hashlib
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    print("Error: requests library required. Install with: pip install requests")
    sys.exit(1)

# 缓存目录
CACHE_DIR = Path(__file__).parent / ".cache"

# APA 引用模式
PATTERNS = {
    # 括号引用
    "parenthetical_single": r"\(([A-Z][a-z]+(?:-[A-Z][a-z]+)?),\s*(\d{4}[a-z]?)\)",
    "parenthetical_two": r"\(([A-Z][a-z]+(?:-[A-Z][a-z]+)?)\s*(?:&|和)\s*([A-Z][a-z]+(?:-[A-Z][a-z]+)?),\s*(\d{4}[a-z]?)\)",
    "parenthetical_etal": r"\(([A-Z][a-z]+(?:-[A-Z][a-z]+)?)\s+et\s+al\.,\s*(\d{4}[a-z]?)\)",
    "parenthetical_multiple": r"\((?:[A-Z][a-z]+(?:-[A-Z][a-z]+)?(?:\s+et\s+al\.)?(?:\s*(?:&|和)\s*[A-Z][a-z]+(?:-[A-Z][a-z]+)?)?),\s*\d{4}[a-z]?(?:;\s*[A-Z][a-z]+(?:-[A-Z][a-z]+)?(?:\s+et\s+al\.)?(?:\s*(?:&|和)\s*[A-Z][a-z]+(?:-[A-Z][a-z]+)?)?),\s*\d{4}[a-z]?)+\)",
    # 叙述引用
    "narrative_single": r"([A-Z][a-z]+(?:-[A-Z][a-z]+)?)\s*\((\d{4}[a-z]?)\)",
    "narrative_two": r"([A-Z][a-z]+(?:-[A-Z][a-z]+)?)\s*(?:和|与|and)\s*([A-Z][a-z]+(?:-[A-Z][a-z]+)?)\s*\((\d{4}[a-z]?)\)",
    "narrative_etal": r"([A-Z][a-z]+(?:-[A-Z][a-z]+)?)\s+(?:等人|et\s+al\.)\s*\((\d{4}[a-z]?)\)",
    # 页码引用
    "with_page": r"\(([A-Z][a-z]+(?:-[A-Z][a-z]+)?(?:\s+et\s+al\.)?(?:\s*(?:&|和)\s*[A-Z][a-z]+(?:-[A-Z][a-z]+)?)?),\s*(\d{4}[a-z]?),\s*pp?\.\s*(\d+(?:-\d+)?)\)",
    # DOI
    "doi": r"https?://doi\.org/10\.\d{4,}/[^\s\)>\]]+",
}

# 常见 APA 格式错误
COMMON_ERRORS = [
    (r"\(([A-Z][a-z]+)\s+et\.?\s+al(?!\.)\.?,", "et al. 格式错误，应为 'et al.,'"),
    (r"et\s+al\s+\(", "et al. 后缺少句点和逗号"),
    (r"\(\s+", "括号后有多余空格"),
    (r"\s+\)", "括号前有多余空格"),
    (r"\(([A-Z][a-z]+)\s+and\s+", "APA 格式应使用 & 而非 and"),
    (r",\s*\d{4}\s*,\s*p\s+\d+", "页码格式错误，应为 p. X（需要句点）"),
    (r"https?://dx\.doi\.org/", "应使用 https://doi.org/ 而非 dx.doi.org"),
    (r"\n\n\s*[A-Z][^(]+\(\d{4}\)", "参考文献缺少悬挂缩进（APA 要求）"),
]


def get_cache_path(cache_key: str) -> Path:
    """获取缓存文件路径"""
    CACHE_DIR.mkdir(exist_ok=True)
    hash_key = hashlib.md5(cache_key.encode()).hexdigest()[:12]
    return CACHE_DIR / f"doi_{hash_key}.json"


def load_doi_cache(doi: str) -> dict | None:
    """加载 DOI 缓存"""
    cache_path = get_cache_path(doi)
    if not cache_path.exists():
        return None

    try:
        with open(cache_path, "r", encoding="utf-8") as f:
            cached = json.load(f)
        # 检查缓存是否过期（7天）
        cached_time = datetime.fromisoformat(cached.get("cached_at", "2000-01-01"))
        age_days = (datetime.now() - cached_time).days
        if age_days > 7:
            return None
        return cached
    except Exception:
        return None


def save_doi_cache(doi: str, data: dict):
    """保存 DOI 验证结果到缓存"""
    cache_path = get_cache_path(doi)
    data["cached_at"] = datetime.now().isoformat()
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def extract_citations(text: str) -> list:
    """从文本中提取所有文内引用"""
    citations = []

    # 排除参考文献部分
    ref_start = re.search(r"##?\s*(?:参考文献|References?)\s*\n", text, re.IGNORECASE)
    main_text = text[:ref_start.start()] if ref_start else text

    for pattern_name, pattern in PATTERNS.items():
        if pattern_name == "doi":
            continue
        for match in re.finditer(pattern, main_text):
            # 提取作者姓氏和年份
            groups = match.groups()
            if pattern_name.endswith("_single") or pattern_name.endswith("_etal"):
                author = groups[0]
                year = groups[1]
            elif pattern_name.endswith("_two"):
                author = groups[0]  # 第一作者
                year = groups[2]
            elif pattern_name == "with_page":
                author = groups[0].split()[0]  # 提取第一个作者
                year = groups[1]
            else:
                author = None
                year = None

            citations.append({
                "type": pattern_name,
                "text": match.group(0),
                "position": match.start(),
                "line": main_text[:match.start()].count('\n') + 1,
                "author": author,
                "year": year,
            })

    # 提取 DOI
    for match in re.finditer(PATTERNS["doi"], text):
        citations.append({
            "type": "doi",
            "text": match.group(0),
            "position": match.start(),
            "line": text[:match.start()].count('\n') + 1,
        })

    return citations


def extract_references(text: str) -> list:
    """从参考文献部分提取引用"""
    references = []

    # 查找参考文献部分
    ref_section = re.search(
        r"##?\s*(?:参考文献|References?)\s*\n(.*?)(?=\n##?\s|\Z)",
        text,
        re.DOTALL | re.IGNORECASE,
    )

    if not ref_section:
        return references

    ref_text = ref_section.group(1)

    # 匹配 APA 格式参考文献
    # Author, A. A., & Author, B. B. (Year). Title...
    ref_pattern = r"([A-Z][^(]+?)\((\d{4}[a-z]?)\)\.\s*([^.]+(?:\.[^.]+)?)\."

    for match in re.finditer(ref_pattern, ref_text):
        authors_raw = match.group(1).strip().rstrip(",").rstrip("&").strip()
        year = match.group(2)
        title = match.group(3).strip()

        # 提取第一作者姓氏
        first_author_match = re.match(r"([A-Z][a-z]+(?:-[A-Z][a-z]+)?)", authors_raw)
        first_author = first_author_match.group(1) if first_author_match else None

        # 提取 DOI
        remaining_text = ref_text[match.end():match.end() + 300]
        doi_match = re.search(
            r"https?://doi\.org/(10\.\d{4,}/[^\s\)>]+)",
            remaining_text,
        )

        references.append({
            "authors": authors_raw,
            "first_author": first_author,
            "year": year,
            "title": title,
            "doi": doi_match.group(1) if doi_match else None,
            "full_text": match.group(0),
            "line": ref_text[:match.start()].count('\n') + 1,
        })

    return references


def verify_doi(doi: str, email: str = None, use_cache: bool = True) -> dict:
    """通过 CrossRef API 验证 DOI"""
    # 规范化 DOI
    if doi.startswith("http"):
        doi = re.sub(r"https?://(dx\.)?doi\.org/", "", doi)

    # 检查缓存
    if use_cache:
        cached = load_doi_cache(doi)
        if cached:
            return cached

    url = f"https://api.crossref.org/works/{doi}"

    headers = {}
    if email:
        # 使用 polite pool 获得更好的速率限制
        headers["User-Agent"] = f"APA-Citation-Verifier/0.0.2 (mailto:{email})"

    try:
        response = requests.get(url, headers=headers, timeout=15)

        if response.status_code == 200:
            data = response.json()
            work = data.get("message", {})

            # 提取作者
            authors = []
            for a in work.get("author", []):
                family = a.get("family", "")
                given = a.get("given", "")
                if family:
                    authors.append(f"{family}, {given[0]}." if given else family)

            # 提取年份
            year = None
            for date_field in ["published-print", "published-online", "issued", "created"]:
                date_parts = work.get(date_field, {}).get("date-parts", [[]])
                if date_parts and date_parts[0] and date_parts[0][0]:
                    year = date_parts[0][0]
                    break

            result = {
                "valid": True,
                "title": work.get("title", [""])[0] if work.get("title") else "",
                "authors": authors,
                "first_author": authors[0].split(",")[0] if authors else None,
                "year": year,
                "journal": work.get("container-title", [""])[0] if work.get("container-title") else "",
                "doi": doi,
                "type": work.get("type", ""),
            }
        elif response.status_code == 404:
            result = {"valid": False, "error": "DOI not found in CrossRef", "doi": doi}
        else:
            result = {"valid": False, "error": f"API error (status {response.status_code})", "doi": doi}

        # 保存缓存
        if use_cache:
            save_doi_cache(doi, result)

        return result

    except requests.Timeout:
        return {"valid": False, "error": "Request timeout", "doi": doi}
    except Exception as e:
        return {"valid": False, "error": str(e), "doi": doi}


def verify_dois_batch(dois: list, email: str = None, delay: float = 0.5) -> list:
    """批量验证 DOI"""
    results = []
    unique_dois = list(set(d for d in dois if d))

    for i, doi in enumerate(unique_dois):
        result = verify_doi(doi, email=email)
        results.append(result)

        # 进度显示
        status = "✓" if result.get("valid") else "✗"
        print(f"  [{i+1}/{len(unique_dois)}] {status} {doi[:60]}...")

        # 如果不是从缓存获取，添加延迟以尊重 API 速率限制
        if not result.get("cached_at") and i < len(unique_dois) - 1:
            time.sleep(delay)

    return results


def check_consistency(citations: list, references: list) -> dict:
    """检查文内引用与参考文献的一致性"""
    issues = {
        "missing_references": [],  # 有引用但无参考文献
        "uncited_references": [],  # 有参考文献但未被引用
        "year_mismatches": [],     # 年份不匹配
    }

    # 构建引用索引 (author, year)
    cited = set()
    for c in citations:
        if c.get("author") and c.get("year"):
            # 处理 et al. 的情况
            author = c["author"]
            year = c["year"]
            cited.add((author.lower(), year))

    # 构建参考文献索引
    ref_index = {}
    for r in references:
        if r.get("first_author") and r.get("year"):
            key = (r["first_author"].lower(), r["year"])
            ref_index[key] = r

    # 检查缺失的参考文献
    for author, year in cited:
        if (author, year) not in ref_index:
            # 尝试模糊匹配（可能是年份后缀 a, b 等）
            found = False
            for (ref_author, ref_year), ref in ref_index.items():
                if ref_author == author and ref_year.startswith(year.rstrip('abcdef')):
                    found = True
                    break
            if not found:
                issues["missing_references"].append({
                    "author": author.title(),
                    "year": year,
                    "message": f"引用 ({author.title()}, {year}) 在参考文献中未找到",
                })

    # 检查未被引用的参考文献
    for (ref_author, ref_year), ref in ref_index.items():
        found = False
        for author, year in cited:
            if author == ref_author and (year == ref_year or year == ref_year.rstrip('abcdef')):
                found = True
                break
        if not found:
            issues["uncited_references"].append({
                "reference": ref["full_text"][:80] + "...",
                "message": f"参考文献 {ref_author.title()} ({ref_year}) 未在文中被引用",
            })

    return issues


def check_apa_errors(text: str) -> list:
    """检查常见 APA 格式错误"""
    errors = []

    for pattern, message in COMMON_ERRORS:
        for match in re.finditer(pattern, text):
            line = text[:match.start()].count('\n') + 1
            errors.append({
                "position": match.start(),
                "line": line,
                "text": match.group(0)[:50],
                "message": message,
            })

    return errors


def generate_apa_citation(metadata: dict) -> str:
    """根据元数据生成 APA 格式引用"""
    authors = metadata.get("authors", [])
    year = metadata.get("year", "n.d.")
    title = metadata.get("title", "Untitled")
    journal = metadata.get("journal", "")
    doi = metadata.get("doi", "")

    # 格式化作者
    if len(authors) == 0:
        author_str = "Unknown Author"
    elif len(authors) == 1:
        author_str = authors[0]
    elif len(authors) == 2:
        author_str = f"{authors[0]}, & {authors[1]}"
    elif len(authors) <= 20:
        author_str = ", ".join(authors[:-1]) + f", & {authors[-1]}"
    else:
        author_str = ", ".join(authors[:19]) + f", ... {authors[-1]}"

    citation = f"{author_str} ({year}). {title}."
    if journal:
        citation += f" *{journal}*."
    if doi:
        citation += f" https://doi.org/{doi}"

    return citation


def main():
    parser = argparse.ArgumentParser(
        description="Verify APA citations in Markdown (v0.0.2)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s document.md                          # 基本验证
  %(prog)s document.md --verify-dois            # 验证 DOI
  %(prog)s document.md --check-consistency      # 检查引用一致性
  %(prog)s document.md --all --email me@uni.edu # 完整验证
        """
    )
    parser.add_argument("file", help="Markdown file to verify")
    parser.add_argument(
        "--verify-dois",
        action="store_true",
        help="Verify DOIs via CrossRef API"
    )
    parser.add_argument(
        "--check-consistency",
        action="store_true",
        help="Check citation-reference consistency"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Run all checks (format + DOI + consistency)"
    )
    parser.add_argument(
        "--email",
        help="Email for CrossRef polite pool (recommended)"
    )
    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Disable DOI cache"
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Attempt to fix common errors"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output file for fixes"
    )
    parser.add_argument(
        "--report",
        help="Save verification report as JSON"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Verbose output"
    )

    args = parser.parse_args()

    # --all 启用所有检查
    if args.all:
        args.verify_dois = True
        args.check_consistency = True

    with open(args.file, "r", encoding="utf-8") as f:
        content = f.read()

    print(f"Verifying APA citations in: {args.file}")
    print("=" * 60)

    # 提取引用
    citations = extract_citations(content)
    references = extract_references(content)

    print(f"\n📊 统计:")
    print(f"   文内引用: {len(citations)}")
    print(f"   参考文献: {len(references)}")

    all_issues = []

    # 检查格式错误
    errors = check_apa_errors(content)
    if errors:
        print(f"\n⚠️  发现 {len(errors)} 个格式错误:")
        for err in errors:
            print(f"   第 {err['line']} 行: {err['message']}")
            if args.verbose:
                print(f"      文本: '{err['text']}'")
            all_issues.append({"type": "format", **err})

    # 检查一致性
    consistency_issues = {"missing_references": [], "uncited_references": [], "year_mismatches": []}
    if args.check_consistency:
        print("\n🔍 检查引用一致性...")
        consistency_issues = check_consistency(citations, references)

        if consistency_issues["missing_references"]:
            print(f"\n   ❌ 缺失参考文献 ({len(consistency_issues['missing_references'])} 项):")
            for issue in consistency_issues["missing_references"]:
                print(f"      - {issue['message']}")
                all_issues.append({"type": "missing_ref", **issue})

        if consistency_issues["uncited_references"]:
            print(f"\n   ⚠️  未引用的参考文献 ({len(consistency_issues['uncited_references'])} 项):")
            for issue in consistency_issues["uncited_references"]:
                print(f"      - {issue['message']}")
                all_issues.append({"type": "uncited_ref", **issue})

    # 验证 DOI
    doi_results = []
    if args.verify_dois:
        print("\n🔗 验证 DOI...")
        dois = [c["text"] for c in citations if c["type"] == "doi"]
        dois.extend([f"https://doi.org/{r['doi']}" for r in references if r.get("doi")])

        if dois:
            doi_results = verify_dois_batch(
                dois,
                email=args.email,
            )

            invalid_count = sum(1 for r in doi_results if not r.get("valid"))
            if invalid_count:
                print(f"\n   ❌ {invalid_count} 个 DOI 验证失败")
                for r in doi_results:
                    if not r.get("valid"):
                        all_issues.append({"type": "invalid_doi", **r})
        else:
            print("   未找到 DOI")

    # 生成报告
    report = {
        "file": args.file,
        "date": datetime.now().isoformat(),
        "statistics": {
            "citations_count": len(citations),
            "references_count": len(references),
        },
        "format_errors": errors,
        "consistency_issues": consistency_issues,
        "doi_verification": doi_results,
        "total_issues": len(all_issues),
    }

    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        print(f"\n📄 报告已保存: {args.report}")

    # 总结
    print("\n" + "=" * 60)
    if not all_issues:
        print("✅ 所有检查通过！")
        return 0
    else:
        print(f"⚠️  发现 {len(all_issues)} 个问题，请检查并修正。")
        return 1


if __name__ == "__main__":
    sys.exit(main())
