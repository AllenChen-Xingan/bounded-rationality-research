#!/usr/bin/env python3
"""
Semantic Scholar 心理学文献搜索工具 v0.0.2

Semantic Scholar 是免费的学术搜索引擎，覆盖 2 亿+ 论文，
特别适合心理学、认知科学、神经科学等领域。

功能：
- 关键词搜索
- 领域过滤（心理学、神经科学等）
- 引用数过滤
- 开放获取过滤
- 作者搜索
- 论文推荐

用法:
    python search_semantic_scholar.py "search terms" [options]

示例:
    python search_semantic_scholar.py "cognitive behavioral therapy"
    python search_semantic_scholar.py "emotion regulation" --field Psychology --year 2020-2024
    python search_semantic_scholar.py "ADHD treatment" --min-citations 50 --open-access
"""

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    print("Error: requests library required. Install with: pip install requests")
    sys.exit(1)

# Semantic Scholar API 端点
BASE_URL = "https://api.semanticscholar.org/graph/v1"

# 心理学相关领域
PSYCHOLOGY_FIELDS = [
    "Psychology",
    "Cognitive Science",
    "Neuroscience",
    "Sociology",
    "Medicine",
]

# API 返回字段
PAPER_FIELDS = [
    "paperId",
    "title",
    "abstract",
    "year",
    "authors",
    "venue",
    "publicationVenue",
    "citationCount",
    "referenceCount",
    "influentialCitationCount",
    "isOpenAccess",
    "openAccessPdf",
    "fieldsOfStudy",
    "s2FieldsOfStudy",
    "externalIds",
    "url",
]


def search_papers(query: str, args, debug: bool = False) -> dict:
    """搜索论文"""
    url = f"{BASE_URL}/paper/search"

    params = {
        "query": query,
        "limit": min(args.limit, 100),  # API 限制
        "offset": args.offset,
        "fields": ",".join(PAPER_FIELDS),
    }

    # 年份范围
    if args.year:
        if "-" in args.year:
            start, end = args.year.split("-")
            params["year"] = f"{start}-{end}"
        else:
            params["year"] = args.year

    # 领域过滤
    if args.field:
        params["fieldsOfStudy"] = args.field

    # 开放获取
    if args.open_access:
        params["openAccessPdf"] = ""

    # 最少引用数
    if args.min_citations:
        params["minCitationCount"] = args.min_citations

    headers = {}
    if args.api_key:
        headers["x-api-key"] = args.api_key

    if debug:
        print(f"[DEBUG] URL: {url}", file=sys.stderr)
        print(f"[DEBUG] Params: {json.dumps(params, indent=2)}", file=sys.stderr)

    try:
        response = requests.get(url, params=params, headers=headers, timeout=30)

        if debug:
            print(f"[DEBUG] Status: {response.status_code}", file=sys.stderr)

        # 处理速率限制
        if response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", 60))
            print(f"Rate limited. Waiting {retry_after} seconds...", file=sys.stderr)
            time.sleep(retry_after)
            return search_papers(query, args, debug)

        response.raise_for_status()
        return response.json()

    except requests.RequestException as e:
        print(f"Error: API request failed: {e}", file=sys.stderr)
        sys.exit(1)


def get_paper_details(paper_id: str, api_key: str = None) -> dict:
    """获取论文详细信息"""
    url = f"{BASE_URL}/paper/{paper_id}"
    params = {"fields": ",".join(PAPER_FIELDS)}

    headers = {}
    if api_key:
        headers["x-api-key"] = api_key

    try:
        response = requests.get(url, params=params, headers=headers, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error getting paper details: {e}", file=sys.stderr)
        return {}


def format_authors_apa(authors: list) -> str:
    """格式化作者为 APA 格式"""
    if not authors:
        return "Unknown Author"

    formatted = []
    for author in authors[:20]:
        name = author.get("name", "Unknown")
        parts = name.split()
        if len(parts) >= 2:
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


def format_result(paper: dict) -> dict:
    """格式化单个搜索结果"""
    title = paper.get("title", "Untitled") or "Untitled"
    year = paper.get("year", "n.d.")
    authors = format_authors_apa(paper.get("authors", []))

    # 期刊信息
    venue = paper.get("venue", "")
    pub_venue = paper.get("publicationVenue") or {}
    journal = pub_venue.get("name") or venue or "Unknown Source"

    # DOI
    external_ids = paper.get("externalIds") or {}
    doi = external_ids.get("DOI", "")
    if doi:
        doi = f"https://doi.org/{doi}"

    # 引用数
    cited_by = paper.get("citationCount", 0) or 0
    influential = paper.get("influentialCitationCount", 0) or 0

    # 开放获取
    is_oa = paper.get("isOpenAccess", False)
    oa_pdf = paper.get("openAccessPdf") or {}
    oa_url = oa_pdf.get("url", "")

    # 领域
    fields = paper.get("fieldsOfStudy") or []
    s2_fields = paper.get("s2FieldsOfStudy") or []
    all_fields = fields + [f.get("category", "") for f in s2_fields]
    unique_fields = list(dict.fromkeys(f for f in all_fields if f))

    # 摘要
    abstract = paper.get("abstract", "") or ""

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
        "influential_citations": influential,
        "is_open_access": is_oa,
        "oa_url": oa_url,
        "apa_citation": apa_citation,
        "semantic_scholar_id": paper.get("paperId", ""),
        "url": paper.get("url", ""),
        "abstract": abstract[:500] + "..." if len(abstract) > 500 else abstract,
        "fields": unique_fields[:5],
        "source": "Semantic Scholar",
    }


def main():
    parser = argparse.ArgumentParser(
        description="Search Semantic Scholar for psychology literature (v0.0.2)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Available fields:
  Psychology, Cognitive Science, Neuroscience, Sociology, Medicine

Examples:
  %(prog)s "cognitive behavioral therapy" --field Psychology
  %(prog)s "emotion regulation" --year 2020-2024 --min-citations 50
  %(prog)s "ADHD treatment" --open-access --format apa
        """
    )

    parser.add_argument("query", help="Search query")
    parser.add_argument(
        "--field",
        choices=PSYCHOLOGY_FIELDS,
        help="Filter by field of study"
    )
    parser.add_argument(
        "--year",
        help="Year or year range (e.g., '2020' or '2020-2024')"
    )
    parser.add_argument(
        "--min-citations",
        type=int,
        help="Minimum citation count"
    )
    parser.add_argument(
        "--open-access",
        action="store_true",
        help="Only open access papers"
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=50,
        help="Maximum results (max 100, default: 50)"
    )
    parser.add_argument(
        "--offset",
        type=int,
        default=0,
        help="Offset for pagination (default: 0)"
    )
    parser.add_argument(
        "--api-key",
        help="Semantic Scholar API key (optional, for higher rate limits)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output JSON file"
    )
    parser.add_argument(
        "--format",
        choices=["json", "apa", "brief"],
        default="brief",
        help="Output format (default: brief)"
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug output"
    )

    args = parser.parse_args()

    print(f"Searching Semantic Scholar for: {args.query}", file=sys.stderr)

    data = search_papers(args.query, args, debug=args.debug)

    total = data.get("total", 0)
    papers = data.get("data", [])

    results = {
        "query": args.query,
        "total_count": total,
        "offset": args.offset,
        "limit": args.limit,
        "search_date": datetime.now().isoformat(),
        "filters": {
            "field": args.field,
            "year": args.year,
            "min_citations": args.min_citations,
            "open_access": args.open_access,
        },
        "results": [format_result(p) for p in papers],
    }

    print(f"Found {total} results (showing {len(papers)})", file=sys.stderr)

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
    else:
        for i, r in enumerate(results["results"], 1):
            print(f"{i}. {r['title']} ({r['year']})")
            print(f"   Authors: {r['authors']}")
            print(f"   Journal: {r['journal']}")
            print(f"   Cited by: {r['cited_by_count']} (influential: {r['influential_citations']})")
            if r["doi"]:
                print(f"   DOI: {r['doi']}")
            if r["fields"]:
                print(f"   Fields: {', '.join(r['fields'])}")
            print()


if __name__ == "__main__":
    main()
