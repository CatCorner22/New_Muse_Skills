#!/usr/bin/env python3
"""Count obligation words in any text, .md, .docx or .pdf — the first check on a vendor package.
Usage: modal_census.py FILE...   Prints a table: must, must not, shall, shall not, may, may not, will, should, and/or, words, sentences>35w.
"""
import re, sys
def text_of(f):
    if f.endswith(".docx"):
        import docx
        d = docx.Document(f); return "\n".join(p.text for p in d.paragraphs)
    if f.endswith(".pdf"):
        from pdfminer.high_level import extract_text; return extract_text(f)
    return open(f, encoding="utf-8", errors="ignore").read()
cols = [("must not", r"\bmust not\b"), ("must", r"\bmust\b(?! not)"), ("shall not", r"\bshall not\b"), ("shall", r"\bshall\b(?! not)"),
        ("may not", r"\bmay not\b"), ("may", r"\bmay\b(?! not)"), ("will", r"\bwill\b"), ("should", r"\bshould\b"), ("and/or", r"\band/or\b")]
print("| file | " + " | ".join(c for c, _ in cols) + " | words | sent>35w |")
print("|" + "---|" * (len(cols) + 3))
for f in sys.argv[1:]:
    t = text_of(f)
    n = [len(re.findall(p, t, re.I)) for _, p in cols]
    long = sum(1 for s in re.split(r"(?<=[.;])\s+", t) if len(s.split()) > 35)
    print(f"| {f.split('/')[-1]} | " + " | ".join(map(str, n)) + f" | {len(t.split())} | {long} |")
