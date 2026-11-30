#!/usr/bin/env python3
"""Export a Markdown resume / cover letter to .docx or .pdf.

Graceful fallback chain (never fails silently):
  1. pandoc, if on PATH        -> best-fidelity .docx / .pdf
  2. python-docx, if installed -> basic .docx
  3. otherwise                 -> keep the .md and print how to enable exports

Usage:
    python3 export.py SRC.md --to docx [-o OUT.docx]
    python3 export.py SRC.md -o OUT.pdf
"""
import argparse
import os
import shutil
import subprocess
import sys


def export_with_pandoc(src: str, out: str) -> None:
    subprocess.run(["pandoc", src, "-o", out], check=True)


def export_docx_python(src: str, out: str) -> bool:
    try:
        from docx import Document  # python-docx
    except ImportError:
        return False

    doc = Document()
    in_comment = False
    with open(src, encoding="utf-8") as fh:
        for raw in fh.read().splitlines():
            line = raw.rstrip()
            # HTML comments (such as the lineage stamp) stay in the source, not the document.
            if in_comment or line.lstrip().startswith("<!--"):
                in_comment = "-->" not in line
                continue
            if line.startswith("### "):
                doc.add_heading(line[4:], level=3)
            elif line.startswith("## "):
                doc.add_heading(line[3:], level=2)
            elif line.startswith("# "):
                doc.add_heading(line[2:], level=1)
            elif line.startswith(("- ", "* ")):
                doc.add_paragraph(line[2:], style="List Bullet")
            else:
                doc.add_paragraph(line)
    doc.save(out)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Export a Markdown file to .docx or .pdf.")
    parser.add_argument("src", help="source .md file")
    parser.add_argument("-o", "--out", help="output path; default: src with the target extension")
    parser.add_argument("--to", choices=["docx", "pdf"], help="target format (inferred from --out if omitted)")
    args = parser.parse_args()

    if not os.path.isfile(args.src):
        sys.exit(f"source not found: {args.src}")

    fmt = args.to or (os.path.splitext(args.out)[1].lstrip(".").lower() if args.out else "docx")
    if fmt not in ("docx", "pdf"):
        sys.exit(f"unsupported target format: {fmt}")
    out = args.out or (os.path.splitext(args.src)[0] + "." + fmt)

    # 1. pandoc
    if shutil.which("pandoc"):
        try:
            export_with_pandoc(args.src, out)
            print(f"exported via pandoc -> {out}")
            return
        except subprocess.CalledProcessError as exc:
            print(f"pandoc failed ({exc}); trying fallback", file=sys.stderr)

    # 2. python-docx (docx only)
    if fmt == "docx" and export_docx_python(args.src, out):
        print(f"exported via python-docx -> {out}")
        return

    # 3. keep markdown, explain how to enable the requested format
    if fmt == "docx":
        hint = "install pandoc, or `pip install python-docx`"
    else:
        hint = "install pandoc + a PDF engine (weasyprint or a LaTeX distribution)"
    print(f"could not produce {fmt}: {hint}.", file=sys.stderr)
    print(f"kept Markdown source: {args.src}")
    sys.exit(3)


if __name__ == "__main__":
    main()
