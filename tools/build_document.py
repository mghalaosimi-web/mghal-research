#!/usr/bin/env python3
"""Build DOCX and HTML from Markdown; optional PDF via Pandoc + LaTeX."""
from pathlib import Path
import argparse
import html
import subprocess
import sys
import markdown
from docx import Document
from docx.shared import Inches, Pt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--pdf", action="store_true")
    args = parser.parse_args()
    if not args.source.is_file():
        print(f"ERROR: source not found: {args.source}")
        return 2
    out = args.out_dir or args.source.parent.parent / "output"
    out.mkdir(parents=True, exist_ok=True)
    source = args.source.read_text(encoding="utf-8")
    title = next((line[2:].strip() for line in source.splitlines() if line.startswith("# ")), args.source.stem)

    body = markdown.markdown(source, extensions=["tables", "fenced_code", "toc"])
    html_doc = ("<!doctype html><html lang='en'><head><meta charset='utf-8'>"
                f"<title>{html.escape(title)}</title></head><body>{body}</body></html>")
    html_path = out / f"{args.source.stem}.html"
    html_path.write_text(html_doc, encoding="utf-8")

    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Inches(0.8)
    sec.bottom_margin = Inches(0.8)
    sec.left_margin = Inches(1.0)
    sec.right_margin = Inches(1.0)
    doc.styles["Normal"].font.name = "Times New Roman"
    doc.styles["Normal"].font.size = Pt(11)
    for line in source.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("# "):
            doc.add_heading(s[2:], 0)
        elif s.startswith("## "):
            doc.add_heading(s[3:], 1)
        elif s.startswith("### "):
            doc.add_heading(s[4:], 2)
        elif s.startswith(("- ", "* ")):
            doc.add_paragraph(s[2:], style="List Bullet")
        else:
            doc.add_paragraph(s)
    doc.core_properties.title = title
    doc.core_properties.subject = "Academic research manuscript"
    docx_path = out / f"{args.source.stem}.docx"
    doc.save(docx_path)
    print(f"Created {html_path}")
    print(f"Created {docx_path}")

    if args.pdf:
        pdf_path = out / f"{args.source.stem}.pdf"
        try:
            subprocess.run(["pandoc", str(args.source), "-o", str(pdf_path)], check=True)
            print(f"Created {pdf_path}")
        except (FileNotFoundError, subprocess.CalledProcessError) as exc:
            print(f"PDF not created: {exc}", file=sys.stderr)
            return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
