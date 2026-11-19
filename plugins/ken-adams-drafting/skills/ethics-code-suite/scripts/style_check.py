#!/usr/bin/env python3
"""MSCD one-way-code style checker for .md or .docx drafts.

Usage: style_check.py [--actors Provider,Clinic,...] [--convention must|shall] [--max-words 35] [--summary] FILE...

Flags: passive voice, and/or, forbidden modals for the chosen convention, spelled-out numbers,
"such" as a determiner, archaisms, doublets, "may ... only", "agrees to", stacked duties,
sentences over --max-words. Exit 1 only on hard flags (passive, and/or, wrong modal, spelled number, such, archaism, doublet,
agrees to, is required to, may not). Stacked duties, long prose sentences, "may ... only" and
"in the event that" are advisory: fix them when you can, release with them when you must.
"""
import re, sys, argparse

ap = argparse.ArgumentParser()
ap.add_argument("files", nargs="+")
ap.add_argument("--actors", default="Provider,Clinic,Facilitator,Staff,Prescriber,Monitor,Practitioner,Licensee,Member,Firm,Employee,Organization")
ap.add_argument("--convention", choices=["must", "shall"], default="must")
ap.add_argument("--max-words", type=int, default=35)
ap.add_argument("--summary", action="store_true", help="print counts only")
a = ap.parse_args()
actors = "|".join(x.strip() for x in a.actors.split(",") if x.strip())

IRREG = "born|made|held|kept|given|taken|seen|done|put|set|shown|known|written|told|found|paid|sent|left|met|read|dealt|built|lost|brought|caught|taught|thought|sold|bought|spent|felt|heard|led|fed|chosen|frozen|spoken|stolen|driven|hidden|forbidden|bitten|beaten|eaten|fallen|gotten|forgotten|understood|withdrawn|drawn|worn|torn|sworn"
PAT = {
    "passive": re.compile(rf"\b(am|is|are|was|were|be|been|being)\s+(\w+ed|\w+en|{IRREG})\b(?!\s+(to|in|as|with|of|for|by)\s+\w+ing)", re.I),
    "and/or": re.compile(r"\band/or\b", re.I),
    "will-duty": re.compile(rf"\b(?:{actors})\s+will\b"),
    "should-duty": re.compile(rf"\b(?:{actors})\s+should\b"),
    "spelled-number": re.compile(r"(?<![\w-])(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|forty|fifty|sixty|ninety|hundred)(?![\w-])", re.I),
    "such-determiner": re.compile(r"\bsuch (?!as\b)", re.I),
    "archaism": re.compile(r"\b(herein|thereof|hereby|hereinafter|thereto|whereas|aforesaid|witnesseth|said (?:Patient|Provider|Clinic|Client|person))\b", re.I),
    "doublet": re.compile(r"\b(any and all|null and void|each and every|full and complete|terms and conditions|due and payable|including,? but not limited to|including without limitation|cease and desist|over and above)\b", re.I),
    "may-only": re.compile(r"\bmay\b[^.;]{0,40}\bonly\b", re.I),
    "agrees-to": re.compile(r"\b(agrees?|undertakes?) to\b", re.I),
    "is-required-to": re.compile(r"\b(is|are) (required|obligated|entitled) to\b", re.I),
    "may-not": re.compile(r"\bmay not\b", re.I),
    "in-the-event": re.compile(r"\b(in the event that|provided that|prior to|subsequent to)\b", re.I),
}
if a.convention == "must":
    PAT["shall"] = re.compile(r"\bshall\b", re.I)
else:
    PAT["must-duty"] = re.compile(rf"\b(?:{actors})\s+must\b")
ADVISORY = {"stacked-duties", "long-prose", "may-only", "in-the-event"}  # reported, not release-blocking
STACKED = re.compile(rf"\b(?:{actors})\s+must\b[^.;]*\band\s+must\b", re.I)

def text_of(f):
    if f.endswith(".docx"):
        import docx
        d = docx.Document(f)
        parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for r in t.rows:
                for c in r.cells:
                    parts.append(c.text)
        return "\n".join(parts)
    return open(f, encoding="utf-8", errors="ignore").read()

total = 0
for f in a.files:
    t = text_of(f)
    counts = {}
    for name, p in PAT.items():
        for m in p.finditer(t):
            counts[name] = counts.get(name, 0) + 1
            if not a.summary:
                s = max(0, m.start() - 50); e = min(len(t), m.end() + 50)
                print(f"{f}: [{name}] …{t[s:e].replace(chr(10), ' ')}…")
    for m in STACKED.finditer(t):
        counts["stacked-duties"] = counts.get("stacked-duties", 0) + 1
        if not a.summary:
            print(f"{f}: [stacked-duties] …{t[max(0,m.start()-20):m.end()+20].replace(chr(10),' ')}…")
    long_tab = long_prose = 0
    for sent in re.split(r"(?<=[.;:])\s+", t):
        if len(sent.split()) > a.max_words:
            if re.search(r"\(\w\)|\n-|\|", sent):
                long_tab += 1
            else:
                long_prose += 1
                if not a.summary:
                    print(f"{f}: [long>{a.max_words}w] {sent[:90]}…")
    counts["long-prose"] = long_prose
    hard = {k: v for k, v in counts.items() if k not in ADVISORY and v}
    soft = {k: v for k, v in counts.items() if k in ADVISORY and v}
    print(f"== {f}: {sum(hard.values())} hard flags {dict(sorted(hard.items()))}; advisory {dict(sorted(soft.items()))}; tabulated long clauses: {long_tab}")
    total += sum(hard.values())
sys.exit(1 if total else 0)
