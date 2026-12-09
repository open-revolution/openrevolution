#!/usr/bin/env python3
"""Build media/diginomics-101.epub from the site's lesson pages.

Run from the repository root: python3 projects/2026-email-crm/build-diginomics-epub.py
Needs pandoc. The lesson pages are the source; rerun after editing them.
"""
import pathlib, re, subprocess, tempfile

ROOT = pathlib.Path.cwd()
SITE = "https://openrevolution.net"
LESSONS = sorted((ROOT / "diginomics").glob("[1-7]-*.md"))

def split(path):
    text = path.read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta, body = m.group(1), text[m.end():]
    title = re.search(r'^title:\s*"?(.*?)"?\s*$', meta, re.M).group(1)
    return title, body

def clean(body):
    body = re.split(r"\n---\n\s*\n?(\[All lessons\]|←)", body)[0]          # drop prev/next nav
    body = re.sub(r"\]\(/assets/", "](assets/", body)                      # images: local files
    body = re.sub(r'src="/assets/', 'src="assets/', body)
    body = re.sub(r"\]\(/(?!assets/)", f"]({SITE}/", body)                 # other site links: absolute
    body = re.sub(r'href="/(?!assets/)', f'href="{SITE}/', body)
    body = re.sub(r"^(#+) ", r"#\1 ", body, flags=re.M)                    # lesson headings sit under the lesson title
    return body.strip() + "\n"

_, intro = split(ROOT / "diginomics" / "index.md")
intro = intro.split("## The seven lessons")[0]
intro = re.sub(r"<p><a [^>]*or-button[^>]*>.*?</a></p>\s*", "", intro)
parts = ["# About this course\n\n" + clean(intro)]
for path in LESSONS:
    title, body = split(path)
    parts.append(f"# {title}\n\n" + clean(body))
parts.append(f"# Where next\n\nRead the course online, with links between lessons, at <{SITE}/diginomics>. Read the book behind it, The Open Revolution, free at <{SITE}/book>. And for the practical side, how we pay for the first copy, see <{SITE}/funding>.\n")

meta = """---
title: "Diginomics 101"
subtitle: "Become expert on the digital economy in 7 lessons"
author: [Rufus Pollock, Theo Cox]
lang: en-GB
rights: "Free to share. openrevolution.net"
---
"""
with tempfile.TemporaryDirectory() as tmp:
    src = pathlib.Path(tmp) / "course.md"
    src.write_text(meta + "\n\n".join(parts))
    out = ROOT / "media" / "diginomics-101.epub"
    subprocess.run(["pandoc", str(src), "-o", str(out), "--toc", "--toc-depth=1", "--split-level=1",
                    "--resource-path", str(ROOT), "--epub-cover-image", str(ROOT / "assets/diginomics/day-1-digital-world.jpeg"),
                    "-f", "markdown+smart"], check=True)
    print(out, out.stat().st_size)
