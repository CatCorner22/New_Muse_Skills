#!/usr/bin/env python3
"""Split evidence.md ("## ID — Title [Grade X]" blocks) into knowledge/sources/<slug>.md + knowledge/INDEX.md
(ingest-source layout: source, origin, date, grade, stratum = session/date, tags).
Usage: build_knowledge.py [--evidence evidence.md] [--out knowledge] [--session devin-...] [--project slug]
"""
import re, datetime, os, argparse
ap = argparse.ArgumentParser(); ap.add_argument("--evidence", default="evidence.md"); ap.add_argument("--out", default="knowledge")
ap.add_argument("--session", default="unknown-session"); ap.add_argument("--project", default="model-code-suite"); a = ap.parse_args()
today = datetime.date.today().isoformat(); os.makedirs(f"{a.out}/sources", exist_ok=True)
txt = open(a.evidence, encoding="utf-8").read()
index = ["# Knowledge Base Index", "", f"Stratum S1 = session {a.session} ({today}). Grades: A primary/official, B peer-reviewed/professional body, C reputable secondary/market, D community.", ""]
n = 0
for b in re.split(r"\n(?=## )", txt):
    m = re.match(r"## ([A-Z0-9/\-]+) — (.+?)(?:\[Grade ([^\]]+)\])?\s*\n(.*)", b, re.S)
    if not m: continue
    sid, title, grade, body = m.group(1), m.group(2).strip(), (m.group(3) or "unknown").strip(), m.group(4).strip()
    slug = sid.lower().replace("/", "-"); url = re.search(r"https?://\S+", body)
    yr = re.search(r"((?:19|20)\d\d)", title + body)
    conf = "high" if grade.startswith("A") else "medium" if grade.startswith("B") else "low-medium"
    note = f"""# {title}

- **Source:** {url.group(0) if url else 'see captures/ or research-log.md'}
- **Author/Origin:** {title.split('—')[0].split(',')[0].strip()}
- **Date:** {yr.group(1) if yr else 'unknown'}
- **Ingested:** {today}
- **Grade:** {grade}
- **Stratum:** S1 ({a.session}, {today}); disturbance markers: none (first ingestion); integrity confidence: {conf}
- **Tags:** {a.project}, {slug}

## Summary

{body[:600].splitlines()[0] if body else ''}

## Key passages and findings

{body}

## Relation to existing knowledge

- Cross-referenced in claims.md and conflicts.md of the case folder.
"""
    open(f"{a.out}/sources/{slug}.md", "w", encoding="utf-8").write(note)
    index.append(f"- [{title[:90]}](sources/{slug}.md) — grade {grade} (tags: {slug})"); n += 1
open(f"{a.out}/INDEX.md", "w", encoding="utf-8").write("\n".join(index) + "\n")
print(f"wrote {n} notes to {a.out}/sources and {a.out}/INDEX.md")
