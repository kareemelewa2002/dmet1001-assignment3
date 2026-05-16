"""Render Assignment_3_Report.md to Assignment_3_Report.pdf using xhtml2pdf."""
import os
import sys
from pathlib import Path

import markdown2
from xhtml2pdf import pisa


HERE = Path(__file__).resolve().parent
MD = HERE / "Assignment_3_Report.md"
PDF = HERE / "Assignment_3_Report.pdf"

CSS = """
@page { size: A4; margin: 0.7in 0.7in 0.7in 0.7in; }
body { font-family: 'Helvetica', 'Arial', sans-serif; font-size: 10pt; color: #1a1a1a; line-height: 1.35; }
h1 { font-size: 18pt; color: #14387f; margin-top: 0; }
h2 { font-size: 14pt; color: #14387f; margin-top: 14pt; border-bottom: 0.5pt solid #cccccc; padding-bottom: 2pt; }
h3 { font-size: 12pt; color: #14387f; margin-top: 10pt; }
p, li { font-size: 10pt; }
code { font-family: 'Courier New', monospace; font-size: 9pt; background: #f4f4f8; padding: 1pt 3pt; }
pre  { font-family: 'Courier New', monospace; font-size: 9pt; background: #f4f4f8; padding: 6pt; border: 0.5pt solid #ddd; }
table { width: 100%; border-collapse: collapse; margin: 6pt 0; }
th, td { border: 0.5pt solid #999; padding: 3pt 6pt; font-size: 9.5pt; }
th { background: #ececf3; }
img { max-width: 100%; height: auto; margin: 6pt 0; }
.figure-caption { font-style: italic; color: #555; font-size: 9pt; }
hr { border: 0; border-top: 0.5pt solid #cccccc; margin: 10pt 0; }
"""

HTML_TEMPLATE = """<!doctype html>
<html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>
"""


def main() -> int:
    md_text = MD.read_text(encoding="utf-8")
    html_body = markdown2.markdown(
        md_text,
        extras=[
            "tables",
            "fenced-code-blocks",
            "code-friendly",
            "cuddled-lists",
            "footnotes",
            "header-ids",
        ],
    )
    html = HTML_TEMPLATE.format(css=CSS, body=html_body)
    with PDF.open("wb") as fp:
        result = pisa.CreatePDF(html, dest=fp, encoding="utf-8")
    if result.err:
        print(f"xhtml2pdf reported {result.err} errors")
        return 1
    print(f"Wrote {PDF}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
