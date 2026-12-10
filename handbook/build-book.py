#!/usr/bin/env python3
"""Build the handbook as one EPUB and one PDF from the chapter pages.

Run from anywhere: python3 handbook/build-book.py
Needs pandoc and Google Chrome. Writes assets/handbook/how-to-fund-your-information-good.{epub,pdf}.
"""
import re, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://openrevolution.net"
OUT = ROOT / "assets" / "handbook" / "how-to-fund-your-information-good"
CHAPTERS = [
    "handbook/why-digital-goods-are-different.md", "handbook/what-are-you-trying-to-do.md", "handbook/building-blocks.md",
    "handbook/the-seven-models.md", "handbook/how-to-choose.md", "handbook/worked-example-emissions-database.md",
    "funding/terminology.md", "funding/why-only-these-models.md",
]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def chapter(path):
    text = (ROOT / path).read_text()
    front, body = text.split("\n---\n", 1)
    title = re.search(r'^title: "(.*)"$', front, re.M).group(1)
    body = re.sub(r'<p class="book-nav">.*?</p>\n?', "", body)
    body = re.sub(r"^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", body, flags=re.M)  # one level down, under the chapter title
    body = re.sub(r'(<svg[^>]*?)style="[^"]*"', r'\1style="max-width: 100%; height: auto"', body)
    body = body.replace("var(--or-ink, #1c1b19)", "#1c1b19").replace("var(--or-muted, #77736a)", "#77736a")
    body = body.replace("var(--or-accent, #f8d858)", "#f8d858").replace("var(--or-diagram-fill, none)", "none")
    body = re.sub(r'(\]\(|href=")/(?!/|assets/)', rf"\1{SITE}/", body)  # site links: absolute
    body = re.sub(r"\]\(/assets/", f"]({ROOT}/assets/", body)          # images: local files
    return f"# {title}\n\n{body.strip()}\n"


def main():
    book = "\n\n".join(chapter(p) for p in CHAPTERS)
    meta = ["--metadata", "title=How to fund your information good", "--metadata", "author=Rufus Pollock and Theo Cox",
            "--metadata", "lang=en-GB", "--toc", "--toc-depth=1"]
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "book.md"
        src.write_text(book)
        OUT.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pandoc", str(src), "-f", "markdown+raw_html", "-o", f"{OUT}.epub", *meta], check=True)
        css = Path(tmp) / "print.css"
        css.write_text("body{font-family:Georgia,serif;font-size:11pt;line-height:1.5;max-width:34em;margin:0 auto}h1{page-break-before:always;font-weight:400;font-size:22pt}h1.title{page-break-before:avoid}"
                       "table{border-collapse:collapse;font-size:9pt}td,th{border-bottom:1px solid #ccc;padding:3px 6px;text-align:left;vertical-align:top}img,svg{max-width:100%}a{color:inherit}figure{margin:1em 0}")
        html = Path(tmp) / "book.html"
        subprocess.run(["pandoc", str(src), "-f", "markdown+raw_html", "-s", "--embed-resources", "-c", str(css), "-o", str(html), *meta], check=True)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={OUT}.pdf", f"file://{html}"], check=True, capture_output=True)
    print("written", f"{OUT}.epub", f"{OUT}.pdf")


if __name__ == "__main__":
    main()
