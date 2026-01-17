#!/usr/bin/env python3
"""
APA 格式 PDF 生成工具 v0.0.2

将 Markdown 文档转换为符合 APA 第 7 版格式的 PDF。

功能：
- APA 格式页面设置（边距、字体、行距）
- Running head 和页码
- 标题页生成
- 参考文献悬挂缩进
- 表格和图的 APA 格式

依赖：
- weasyprint: PDF 生成引擎
- markdown: Markdown 解析

安装：
    pip install weasyprint markdown

用法:
    python generate_apa_pdf.py document.md -o output.pdf
    python generate_apa_pdf.py document.md --running-head "MINDFULNESS" --title-page

示例:
    python generate_apa_pdf.py my_review.md --running-head "CBT META-ANALYSIS" -o review.pdf
"""

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

try:
    import markdown
except ImportError:
    print("Error: markdown library required. Install with: pip install markdown")
    sys.exit(1)

try:
    from weasyprint import HTML, CSS
    HAS_WEASYPRINT = True
except ImportError:
    HAS_WEASYPRINT = False
    print("Warning: weasyprint not installed. HTML output only.", file=sys.stderr)
    print("Install with: pip install weasyprint", file=sys.stderr)

# APA 7 样式表
APA7_CSS = """
@page {
    size: letter;
    margin: 1in;
    @top-right {
        content: counter(page);
        font-family: "Times New Roman", Times, serif;
        font-size: 12pt;
    }
}

@page :first {
    @top-right {
        content: counter(page);
    }
}

@page with-running-head {
    @top-left {
        content: "{running_head}";
        font-family: "Times New Roman", Times, serif;
        font-size: 12pt;
        text-transform: uppercase;
    }
}

body {
    font-family: "Times New Roman", Times, serif;
    font-size: 12pt;
    line-height: 2;
    text-align: left;
    color: #000;
}

/* 标题层级 */
h1 {
    text-align: center;
    font-weight: bold;
    font-size: 12pt;
    margin-top: 0;
    margin-bottom: 0;
    page-break-after: avoid;
}

h2 {
    text-align: left;
    font-weight: bold;
    font-size: 12pt;
    margin-top: 0;
    margin-bottom: 0;
    page-break-after: avoid;
}

h3 {
    text-align: left;
    font-weight: bold;
    font-style: italic;
    font-size: 12pt;
    margin-top: 0;
    margin-bottom: 0;
    page-break-after: avoid;
}

h4 {
    text-indent: 0.5in;
    font-weight: bold;
    font-size: 12pt;
    margin-top: 0;
    margin-bottom: 0;
    display: inline;
}

h4::after {
    content: ". ";
}

/* 段落 */
p {
    text-indent: 0.5in;
    margin: 0;
    orphans: 2;
    widows: 2;
}

p.no-indent {
    text-indent: 0;
}

/* 块引用 */
blockquote {
    margin-left: 0.5in;
    margin-right: 0.5in;
    text-indent: 0;
    font-size: 12pt;
}

/* 参考文献 - 悬挂缩进 */
.references p,
.reference-list p,
#references ~ p,
#references + p,
section.references p {
    text-indent: -0.5in;
    padding-left: 0.5in;
    margin-bottom: 0;
}

.references h1,
.references h2,
#references {
    text-align: center;
    font-weight: bold;
}

/* 表格 */
table {
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
    font-size: 12pt;
}

table caption {
    text-align: left;
    font-style: italic;
    caption-side: top;
    margin-bottom: 0.5em;
}

th, td {
    border-top: 1px solid black;
    border-bottom: 1px solid black;
    padding: 0.25em 0.5em;
    text-align: left;
}

thead tr:first-child th,
thead tr:first-child td {
    border-top: 2px solid black;
}

tbody tr:last-child th,
tbody tr:last-child td {
    border-bottom: 2px solid black;
}

/* 图 */
figure {
    margin: 1em 0;
    text-align: center;
}

figure img {
    max-width: 100%;
}

figcaption {
    text-align: left;
    font-style: italic;
    margin-top: 0.5em;
}

/* 统计符号斜体 */
.stat {
    font-style: italic;
}

/* 标题页 */
.title-page {
    page: title;
    text-align: center;
    padding-top: 3in;
}

.title-page h1 {
    font-weight: bold;
    margin-bottom: 2em;
}

.title-page .author {
    margin: 0;
}

.title-page .affiliation {
    margin: 0;
}

.title-page .course {
    margin: 0;
}

.title-page .instructor {
    margin: 0;
}

.title-page .date {
    margin: 0;
}

/* 摘要 */
.abstract {
    page-break-before: always;
}

.abstract h1 {
    text-align: center;
    font-weight: bold;
}

.abstract p {
    text-indent: 0;
}

.abstract .keywords {
    text-indent: 0.5in;
}

.abstract .keywords strong {
    font-style: italic;
}

/* 列表 */
ul, ol {
    margin-left: 0.5in;
    padding-left: 0;
}

li {
    margin-bottom: 0;
}

/* 分页 */
.page-break {
    page-break-before: always;
}

/* 注释 */
.note {
    font-size: 10pt;
    margin-top: 0.5em;
}
"""


def process_markdown_for_apa(content: str) -> str:
    """处理 Markdown 内容以符合 APA 格式"""

    # 处理统计符号斜体
    # M, SD, t, F, p, d, r, R², η², etc.
    stat_symbols = [
        r'\bM\b', r'\bSD\b', r'\bt\b', r'\bF\b', r'\bp\b',
        r'\bd\b', r'\br\b', r'\bR²\b', r'\bη²\b', r'\bω²\b',
        r'\bN\b', r'\bn\b', r'\bdf\b', r'\bCI\b', r'\bSE\b',
    ]

    for symbol in stat_symbols:
        # 在统计上下文中添加斜体
        # 例如: M = 4.5 -> <em>M</em> = 4.5
        content = re.sub(
            rf'({symbol})\s*=',
            r'<span class="stat">\1</span> =',
            content
        )

    # 处理 p < .001 格式
    content = re.sub(
        r'\bp\s*<\s*\.(\d+)',
        r'<span class="stat">p</span> < .\1',
        content
    )

    # 处理参考文献部分
    content = re.sub(
        r'^(##?\s*(?:References?|参考文献))\s*$',
        r'<section class="references">\n\1',
        content,
        flags=re.MULTILINE
    )

    return content


def generate_title_page(title: str, author: str = "", affiliation: str = "",
                        course: str = "", instructor: str = "") -> str:
    """生成 APA 格式标题页"""
    date = datetime.now().strftime("%B %Y")

    html = f'''
    <div class="title-page">
        <h1>{title}</h1>
        <p class="author">{author}</p>
        <p class="affiliation">{affiliation}</p>
    '''

    if course:
        html += f'<p class="course">{course}</p>'
    if instructor:
        html += f'<p class="instructor">{instructor}</p>'

    html += f'''
        <p class="date">{date}</p>
    </div>
    <div class="page-break"></div>
    '''

    return html


def markdown_to_html(content: str) -> str:
    """将 Markdown 转换为 HTML"""
    # 预处理
    content = process_markdown_for_apa(content)

    # Markdown 扩展
    extensions = [
        'tables',
        'fenced_code',
        'footnotes',
        'toc',
        'smarty',
    ]

    md = markdown.Markdown(extensions=extensions)
    html = md.convert(content)

    return html


def generate_html_document(body: str, title: str = "Document",
                           running_head: str = "", css: str = APA7_CSS) -> str:
    """生成完整的 HTML 文档"""

    # 替换 running head
    if running_head:
        css = css.replace("{running_head}", running_head.upper()[:50])
    else:
        css = css.replace("{running_head}", "")

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
{css}
    </style>
</head>
<body>
{body}
</body>
</html>
'''
    return html


def convert_to_pdf(html: str, output_path: str):
    """将 HTML 转换为 PDF"""
    if not HAS_WEASYPRINT:
        print("Error: weasyprint required for PDF generation", file=sys.stderr)
        print("Install with: pip install weasyprint", file=sys.stderr)
        return False

    try:
        HTML(string=html).write_pdf(output_path)
        return True
    except Exception as e:
        print(f"Error generating PDF: {e}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Generate APA 7th edition formatted PDF from Markdown (v0.0.2)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s document.md -o output.pdf
  %(prog)s document.md --running-head "MINDFULNESS" --title-page
  %(prog)s document.md --html-only -o output.html

Note: For PDF generation, weasyprint must be installed:
  pip install weasyprint
        """
    )

    parser.add_argument("file", help="Markdown file to convert")
    parser.add_argument(
        "--output", "-o",
        help="Output file (PDF or HTML)"
    )
    parser.add_argument(
        "--running-head",
        help="Running head text (max 50 characters, will be uppercased)"
    )
    parser.add_argument(
        "--title-page",
        action="store_true",
        help="Generate APA title page"
    )
    parser.add_argument(
        "--title",
        help="Document title (for title page)"
    )
    parser.add_argument(
        "--author",
        default="",
        help="Author name(s)"
    )
    parser.add_argument(
        "--affiliation",
        default="",
        help="Institutional affiliation"
    )
    parser.add_argument(
        "--course",
        default="",
        help="Course name (student paper)"
    )
    parser.add_argument(
        "--instructor",
        default="",
        help="Instructor name (student paper)"
    )
    parser.add_argument(
        "--html-only",
        action="store_true",
        help="Output HTML instead of PDF"
    )
    parser.add_argument(
        "--custom-css",
        help="Additional CSS file to include"
    )

    args = parser.parse_args()

    # 读取输入文件
    input_path = Path(args.file)
    if not input_path.exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 提取标题（如果未指定）
    title = args.title
    if not title:
        title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
        if title_match:
            title = title_match.group(1)
        else:
            title = input_path.stem

    # 转换 Markdown 为 HTML
    body_html = markdown_to_html(content)

    # 添加标题页
    if args.title_page:
        title_page = generate_title_page(
            title=title,
            author=args.author,
            affiliation=args.affiliation,
            course=args.course,
            instructor=args.instructor
        )
        body_html = title_page + body_html

    # 加载自定义 CSS
    css = APA7_CSS
    if args.custom_css:
        custom_css_path = Path(args.custom_css)
        if custom_css_path.exists():
            with open(custom_css_path, "r", encoding="utf-8") as f:
                css += "\n" + f.read()

    # 生成完整 HTML
    html = generate_html_document(
        body=body_html,
        title=title,
        running_head=args.running_head or "",
        css=css
    )

    # 确定输出路径
    if args.output:
        output_path = Path(args.output)
    else:
        suffix = ".html" if args.html_only else ".pdf"
        output_path = input_path.with_suffix(suffix)

    # 输出
    if args.html_only or output_path.suffix.lower() == ".html":
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"HTML saved to: {output_path}")
    else:
        if not HAS_WEASYPRINT:
            # 回退到 HTML
            html_output = output_path.with_suffix(".html")
            with open(html_output, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"WeasyPrint not available. HTML saved to: {html_output}")
            print("Install weasyprint for PDF: pip install weasyprint")
            sys.exit(1)

        if convert_to_pdf(html, str(output_path)):
            print(f"PDF saved to: {output_path}")
        else:
            sys.exit(1)


if __name__ == "__main__":
    main()
