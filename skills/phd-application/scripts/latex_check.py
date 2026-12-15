"""Compile a statement .tex twice, clean aux files, and report pages, words and style issues.

Usage:
    python latex_check.py path/to/statement.tex [--max-pages 2] [--max-words 1000]

Checks: page count, approximate word count (via pdftotext if available, else from the
.tex source), leftover \\todo, and em dashes (--- or the unicode character).
"""
import argparse
import pathlib
import re
import shutil
import subprocess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex")
    ap.add_argument("--max-pages", type=int, default=0)
    ap.add_argument("--max-words", type=int, default=0)
    args = ap.parse_args()

    tex = pathlib.Path(args.tex).resolve()
    for _ in range(2):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex.name],
                       cwd=tex.parent, stdout=subprocess.DEVNULL)
    for ext in (".aux", ".log", ".out"):
        p = tex.with_suffix(ext)
        if p.exists():
            p.unlink()

    pdf = tex.with_suffix(".pdf")
    if not pdf.exists():
        print("FAILED: no PDF produced, rerun pdflatex manually to see the error")
        return

    raw = pdf.read_bytes()
    pages = len(re.findall(rb"/Type\s*/Page[^s]", raw))

    if shutil.which("pdftotext"):
        text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout
    else:
        src = tex.read_text(encoding="utf-8")
        body = src.split(r"\begin{document}")[-1]
        body = re.sub(r"%.*", "", body)
        text = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", body)
        text = re.sub(r"[{}]", " ", text)
    words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*|\d+(?:\.\d+)?", text))

    src = tex.read_text(encoding="utf-8")
    issues = []
    body = src.split(r"\begin{document}")[-1]
    if re.search(r"\\todo\{", body):
        issues.append("leftover \\todo{}")
    if "---" in re.sub(r"%.*", "", body) or "\u2014" in body:
        issues.append("em dash found")

    print(f"PDF: {pdf.name}")
    print(f"pages: {pages}" + (f" (limit {args.max_pages}) OVER" if args.max_pages and pages > args.max_pages else ""))
    print(f"words: ~{words}" + (f" (limit {args.max_words}) OVER" if args.max_words and words > args.max_words else ""))
    print("issues: " + (", ".join(issues) if issues else "none"))


if __name__ == "__main__":
    main()
