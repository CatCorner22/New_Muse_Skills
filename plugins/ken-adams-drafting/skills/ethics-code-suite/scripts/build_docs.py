#!/usr/bin/env python3
"""drafts/*.md -> deliverables/*.docx with python-docx (pip install python-docx).

Usage: build_docs.py [--src drafts] [--out deliverables] [--names names.json]
names.json maps draft basename -> output name, e.g. {"doc1_provider_code": "01_Model_Provider_Code_of_Ethics"}.
A draft whose basename contains "poster" is built in poster mode (20-pt body, centered 28/36-pt headings).
Markdown subset: #/##/### headings, paragraphs, "- " bullets, "1. " numbered, "|" tables, "---" page break,
**bold**, *italic*, "(a) " tabulated items (indented), "7.3 " section numbers (indented).
"""
import re, os, glob, json, argparse
import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

ap = argparse.ArgumentParser(); ap.add_argument("--src", default="drafts"); ap.add_argument("--out", default="deliverables"); ap.add_argument("--names")
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
NAMES = json.load(open(a.names)) if a.names else {}

def add_runs(p, text, size=None):
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if not tok: continue
        if tok.startswith("**"): r = p.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*"): r = p.add_run(tok[1:-1]); r.italic = True
        else: r = p.add_run(tok)
        if size: r.font.size = Pt(size)

def build(md, out, poster=False):
    d = docx.Document()
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(20 if poster else 11)
    for s in d.sections: s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)
    lines = open(md, encoding="utf-8").read().split("\n"); i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if ln.strip() == "---": d.add_page_break(); i += 1; continue
        if not ln.strip(): i += 1; continue
        m = re.match(r"^(#+)\s+(.*)", ln)
        if m:
            lvl = len(m.group(1)); h = d.add_heading(m.group(2), level=min(lvl, 3))
            if poster and lvl <= 2:
                h.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in h.runs: r.font.size = Pt(36 if lvl == 2 else 28)
            i += 1; continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[\s\-:|]+\|$", lines[i]):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            if rows:
                t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"
                for r, row in enumerate(rows):
                    for c, cell in enumerate(row[:len(rows[0])]):
                        p = t.cell(r, c).paragraphs[0]; add_runs(p, cell, size=9)
                        if r == 0:
                            for run in p.runs: run.bold = True
                d.add_paragraph()
            continue
        m = re.match(r"^[-•]\s+(.*)", ln)
        if m: p = d.add_paragraph(style="List Bullet"); add_runs(p, m.group(1)); i += 1; continue
        m = re.match(r"^\d+\.\s+(.*)", ln)
        if m and not re.match(r"^\d+\.\d", ln): p = d.add_paragraph(style="List Number"); add_runs(p, m.group(1)); i += 1; continue
        p = d.add_paragraph(); add_runs(p, ln)
        if re.match(r"^\(([a-z]|[ivx]+)\)\s", ln): p.paragraph_format.left_indent = Inches(0.5)
        elif re.match(r"^\d+\.\d+[A-Z]?\s", ln): p.paragraph_format.left_indent = Inches(0.25)
        i += 1
    d.save(out); return out

for md in sorted(glob.glob(f"{a.src}/*.md")):
    base = os.path.basename(md)[:-3]; name = NAMES.get(base, base)
    print("built", build(md, f"{a.out}/{name}.docx", poster=("poster" in base)))
