"""Idea map for a living reference: body topics -> rules as a mind map, `§` cross-references as labelled links.

Called by refresh_reference.py when the file has an `<!-- ideamap:start -->` block. Standard library only.
"""
import re

import ideamap

FIELD = re.compile(r"^\*\*([^*]+?)\.\*\*")
XREF = re.compile(r"§([A-Za-z0-9][\w.\-]*)")
CONFLICT = re.compile(r"\b(contradict|conflict|inconsistent|overrul|supersed)", re.I)


def is_body(sid):
    m = re.match(r"(\d+)", sid)
    return bool(m) and 10 <= int(m.group(1)) <= 79


def build(title, sections):
    """Return (lines for the ideamap block, findings). `sections` come from refresh_reference.parse."""
    body = [s for s in sections if is_body(s["id"])]
    nodes, top = [], None
    for s in body:
        if s["level"] <= 2:
            top = s["id"]
            nodes.append((s["id"], s["title"], None))
        else:
            nodes.append((s["id"], s["title"], top))
    ids = {n[0] for n in nodes}
    links, seen = [], set()
    for s in body:
        for ln in s["scan"].split("\n"):
            for ref in XREF.findall(ln):
                ref = ref.rstrip(".")
                if ref == s["id"] or ref not in ids or (s["id"], ref) in seen:
                    continue
                seen.add((s["id"], ref))
                f = FIELD.match(ln.strip())
                label = "conflicts with" if CONFLICT.search(ln) else "refers to" + (" (%s)" % f.group(1).lower() if f else "")
                links.append((s["id"], label, ref, ""))
    findings = [f for f in ideamap.check(nodes, links) if "has no label" not in f]
    out = ["### Mind map: topics and rules", ""] + ideamap.mindmap(title, nodes)
    out += ["", "### Link graph: cross-references between rules", ""] + ideamap.link_graph(nodes, links)
    out += ["", "_Map: %s._" % ideamap.counts(nodes, links)]
    return out, ["- Map: " + f for f in findings]
