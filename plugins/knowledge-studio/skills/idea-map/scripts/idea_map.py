#!/usr/bin/env python3
"""Redraw an idea map from its outline and links, and check it.

Usage: idea_map.py FILE.md [--check] [--max-children 7] [--max-depth 5]

FILE.md holds 2 hand-written parts and 3 generated blocks:
  ## Outline   indented bullets:  - **T1** Theme text   (2 spaces per level; the ID is bold)
  ## Links     one per line:      - T1 -->|what T2 takes from T1| T2 — broken when: the condition
  <!-- mindmap:start/end -->   Mermaid mind map of the outline
  <!-- links:start/end -->     Mermaid link graph and the link table
  <!-- check:start/end -->     counts and findings
The root of the map is the text after the dash in the `# Idea map — <topic>` title.
--check exits 1 when there are findings. Idempotent. Standard library only.
"""
import argparse, datetime, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ideamap  # noqa: E402

NODE = re.compile(r"^(\s*)[-*] \*\*([A-Za-z0-9][\w.\-]*)\*\*\s*(.*)$")
LINK = re.compile(r"^[-*] ([A-Za-z0-9][\w.\-]*)\s*(-->|-\.->)\s*(?:\|([^|]*)\|)?\s*([A-Za-z0-9][\w.\-]*)(?:\s*[—-]+\s*broken when:\s*(.*))?\s*$", re.I)
SECTION = re.compile(r"^##\s+(.*)$")


def sections(text):
    """Map each `##` heading (lower case) to its lines, skipping generated blocks and code fences."""
    out, cur, skip = {}, None, False
    for ln in text.split("\n"):
        if re.match(r"\s*<!-- \w+:start -->", ln):
            skip = True
            continue
        if re.match(r"\s*<!-- \w+:end -->", ln):
            skip = False
            continue
        m = SECTION.match(ln)
        if m and not skip:
            cur = m.group(1).strip().lower()
            out[cur] = []
        elif cur is not None and not skip:
            out[cur].append(ln)
    return out


def parse(text):
    secs = sections(text)
    nodes, stack, stray = [], [], []
    for ln in secs.get("outline", []):
        m = NODE.match(ln)
        if not m:
            if ln.strip().startswith(("-", "*")):
                stray.append(ln.strip())
            continue
        indent = len(m.group(1).replace("\t", "  "))
        while stack and stack[-1][0] >= indent:
            stack.pop()
        nodes.append((m.group(2), m.group(3).strip(), stack[-1][1] if stack else None))
        stack.append((indent, m.group(2)))
    links = []
    for ln in secs.get("links", []):
        s = ln.strip()
        if not s.startswith(("-", "*")) or s.lower().startswith(("- none", "* none")):
            continue
        m = LINK.match(s)
        if m:
            links.append((m.group(1), (m.group(3) or "").strip(), m.group(4), (m.group(5) or "").strip()))
        else:
            stray.append(s)
    t = re.search(r"^#\s+(?:Idea map\s*[—:-]\s*)?(.+)$", text, re.M)
    return (t.group(1).strip() if t else "Idea map"), nodes, links, stray


def link_table(links):
    if not links:
        return []
    rows = ["", "| From | To | Label | Broken when |", "|---|---|---|---|"]
    for a, label, b, broken in links:
        rows.append("| %s | %s | %s | %s |" % (a, b, label.replace("|", "/") or "**UNLABELED**", broken.replace("|", "/") or "—"))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--max-children", type=int, default=7)
    ap.add_argument("--max-depth", type=int, default=5)
    a = ap.parse_args(argv)
    if not os.path.isfile(a.file):
        print("idea_map: no such file: %s" % a.file, file=sys.stderr)
        return 2
    text = open(a.file, encoding="utf-8").read()
    root, nodes, links, stray = parse(text)
    findings = ideamap.check(nodes, links, a.max_children, a.max_depth)
    findings += ["Line not read (use `- **ID** text` or `- A -->|label| B`): %s" % s for s in stray]
    if not nodes:
        findings.append("The outline has no nodes: add `- **T1** text` lines under `## Outline`")
    stamp = "_Redrawn %s: %s._" % (datetime.date.today().isoformat(), ideamap.counts(nodes, links))
    new, hits = text, []
    for name, body in (("mindmap", ideamap.mindmap(root, nodes)),
                       ("links", ideamap.link_graph(nodes, links) + link_table(links)),
                       ("check", [stamp] + (["- " + f for f in findings] or ["- No findings."]))):
        new, ok = ideamap.replace_block(new, name, body)
        hits.append((name, ok))
    if new != text:
        open(a.file, "w", encoding="utf-8").write(new)
    print(stamp)
    for name, ok in hits:
        print("  %s: %s" % (name, "updated" if ok else "no block found (add <!-- %s:start --> and <!-- %s:end -->)" % (name, name)))
    if findings:
        print("  findings:\n" + "\n".join("   - " + f for f in findings))
        return 1 if a.check else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
