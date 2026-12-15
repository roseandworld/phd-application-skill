"""Check that every cold-email draft keeps the finalized template word for word.

Usage:
    python template_diff.py --template template_body.txt --drafts <folder>

template_body.txt: the finalized body. Mark editable spots with <...> and the optional
sentence with [...] exactly as in templates/cold-email-short.md.
Each draft .md must contain the body between the first two lines that are exactly '---'.

Prints OK / DIFF per file, and for DIFF the first differing words.
"""
import argparse
import difflib
import pathlib
import re


def to_regex(template):
    t = template.strip()
    out, i = "", 0
    for m in re.finditer(r"\[[^\]]*\]|<[^>]*>", t):
        out += re.escape(t[i:m.start()])
        out += r"(?:.*?)" if m.group().startswith("[") else r".+?"
        i = m.end()
    out += re.escape(t[i:])
    out = re.sub(r"(\\\s|\\\n|\s)+", r"\\s+", out)
    return re.compile("^" + out + "$", re.S)


def body_of(md):
    parts = re.split(r"^---\s*$", md, flags=re.M)
    return parts[1].strip() if len(parts) >= 3 else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", required=True)
    ap.add_argument("--drafts", required=True)
    args = ap.parse_args()
    tpl = pathlib.Path(args.template).read_text(encoding="utf-8")
    rx = to_regex(tpl)
    for f in sorted(pathlib.Path(args.drafts).glob("*.md")):
        if f.name.startswith("00-"):
            continue
        body = body_of(f.read_text(encoding="utf-8"))
        if rx.match(body):
            print(f"OK    {f.name}  ({len(body.split())} words)")
            continue
        print(f"DIFF  {f.name}")
        diff = difflib.ndiff(tpl.split(), body.split())
        shown = [d for d in diff if d[0] in "+-"][:12]
        print("      " + " ".join(shown))


if __name__ == "__main__":
    main()
