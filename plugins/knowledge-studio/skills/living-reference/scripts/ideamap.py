"""Shared idea-map engine: one outline in, a Mermaid mind map, a link graph and a node check out.

A node is (id, text, parent_id). A link is (from_id, label, to_id, broken_when).
Every node appears once in the outline and once in the mind map; every link appears
once in the link list and once in the link graph. Standard library only.
This file is copied unchanged into each skill that draws a map; tests check the copies match.
"""
import re

UNSAFE = re.compile(r'["`|<>{}\[\]()]')


def clean(text, limit=60):
    """Text a Mermaid label can hold: no quotes, brackets, pipes or angle brackets; one line; cut at `limit`."""
    t = UNSAFE.sub(" ", re.sub(r"\*\*|__|\*", "", str(text)))
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= limit else t[: limit - 1].rstrip() + "…"


def key(node_id):
    """A Mermaid-safe node key for an ID such as `T1.2` or `zone2-cardio`."""
    return "n_" + re.sub(r"[^A-Za-z0-9_]", "_", node_id)


def mindmap(root_text, nodes):
    """Mermaid `mindmap` of the hierarchy. `nodes` are (id, text, parent) in outline order; parent None = under root."""
    kids = {}
    for nid, text, parent in nodes:
        kids.setdefault(parent, []).append((nid, text))
    out = ["```mermaid", "mindmap", '  root(("%s"))' % clean(root_text, 50)]

    def walk(parent, depth):
        for nid, text in kids.get(parent, []):
            out.append("  " * depth + '%s["%s"]' % (key(nid), clean("%s %s" % (nid, text))))
            walk(nid, depth + 1)

    walk(None, 2)
    out.append("```")
    return out


def link_graph(nodes, links):
    """Mermaid `graph LR` of the labelled links. Only nodes that take part in a link are drawn."""
    text = {nid: t for nid, t, _ in nodes}
    used = []
    for a, _, b, _ in links:
        for n in (a, b):
            if n not in used:
                used.append(n)
    if not links:
        return ["_No links yet._"]
    out = ["```mermaid", "graph LR"]
    for n in used:
        out.append('  %s["%s"]' % (key(n), clean("%s %s" % (n, text.get(n, "(missing)")))))
    for a, label, b, _ in links:
        arrow = "-.->" if label.lower().startswith(("contradict", "conflict", "disagree", "refute")) else "-->"
        out.append('  %s %s|"%s"| %s' % (key(a), arrow, clean(label, 40) or "UNLABELED", key(b)))
    out.append("```")
    return out


def check(nodes, links, max_children=7, max_depth=5):
    """Findings for the node check: duplicate IDs, dangling links, unlabeled links, crowded or deep branches."""
    findings, ids, depth = [], {}, {}
    for nid, _, parent in nodes:
        ids[nid] = ids.get(nid, 0) + 1
        depth[nid] = 1 if parent is None else depth.get(parent, 0) + 1
    for nid, n in ids.items():
        if n > 1:
            findings.append("Duplicate node ID %s (x%d): each idea has one home" % (nid, n))
    children = {}
    for nid, _, parent in nodes:
        if parent is not None and parent not in ids:
            findings.append("Node %s has a parent %s that is not in the outline" % (nid, parent))
        children[parent] = children.get(parent, 0) + 1
    for parent, n in children.items():
        if n > max_children:
            findings.append("%s has %d children (more than %d): group them under new branches" % (parent or "Root", n, max_children))
    for nid, d in depth.items():
        if d > max_depth:
            findings.append("Node %s sits %d levels deep (more than %d): promote it or split the branch" % (nid, d, max_depth))
    for a, label, b, _ in links:
        for n in (a, b):
            if n not in ids:
                findings.append("Link %s -> %s names %s, which is not in the outline" % (a, b, n))
        if not label.strip():
            findings.append("Link %s -> %s has no label: say what %s takes from %s" % (a, b, b, a))
    return findings


def counts(nodes, links):
    return "%d nodes, %d links" % (len(nodes), len(links))


def replace_block(text, name, body_lines):
    """Rewrite the lines between `<!-- name:start -->` and `<!-- name:end -->`. Returns (text, found)."""
    pat = re.compile(r"(<!-- %s:start -->\n).*?(<!-- %s:end -->)" % (name, name), re.S)
    if not pat.search(text):
        return text, False
    body = "\n".join(body_lines)
    return pat.sub(lambda m: m.group(1) + body + ("\n" if body else "") + m.group(2), text, count=1), True
