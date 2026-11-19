---
name: idea-map
description: Build and keep an idea map (mind map) for a topic, plan, project, or argument - one Markdown outline with stable node IDs plus labelled links, redrawn by a script into a Mermaid mind map, a Mermaid link graph, and a node check (duplicate IDs, dangling or unlabeled links, crowded or deep branches). Use when the user asks for a mind map, idea map, concept map, map of the ideas, "how do these connect", brainstorming structure, or a visual overview of themes, decisions, evidence, and open questions. Not for ingesting a source (use ingest-source) or for a rule-by-rule reference (use living-reference); both of those already draw their own map with the same engine.
---

# Idea map

> **Muse.** Read `adapters/muse.md` before the first step. It maps this skill's tools to Muse and adds run rules for Muse's known failure modes.

An idea map shows two things at once: where each idea lives (the hierarchy) and how ideas depend on each other (the links). Keep both in one file, write each once, and let the script draw the pictures.

## The file

Start from `templates/IDEA-MAP.template.md`. Save it where the user keeps the work, usually `IDEA-MAP.md`.

| Part | You write it? | What it holds |
|---|---|---|
| `# Idea map — <topic>` | yes | The root of the map. State the goal in the user's words. |
| `## Outline` | yes | Indented bullets, 2 spaces per level: `- **T1** Theme stated as a claim`. |
| `## Links` | yes | `- T1.1 -->\|supplies the evidence for\| T2 — broken when: the source is withdrawn` |
| `## Mind map` | no | Mermaid `mindmap`, generated from the outline. |
| `## Link graph` | no | Mermaid `graph LR` and a link table, generated from the links. |
| `## Node check` | no | Counts and findings. |

## How to build it

1. **Root.** One line: the goal or question the map serves.
2. **Branches.** 3 to 7 top-level nodes. Pick one kind of branch and stay with it: themes, criteria, options, or stages. Mixed kinds make a map hard to read.
3. **Nodes.** Each node is a short claim, not a topic word. "Short sessions keep people coming back", not "Retention". Give each a stable ID (`T1`, `T1.2`, `D-003`) and never reuse or renumber it.
4. **Node kinds.** Use ID prefixes so the reader can scan: `T` theme, `I` idea, `D` decision, `E` evidence, `Q` open question, `R` risk. Put each open question under the branch it blocks; use a top-level `Q` node only when it blocks everything.
5. **One home.** Each idea appears once in the outline. If it belongs in two places, keep one home and add a link.
6. **Links.** Draw a link only when one node depends on, supports, or conflicts with another. The label says what the second node takes from the first. Use `-.->` or a label that starts with `contradicts` for conflict; it draws as a dashed line. Add `broken when:` for links that could stop being true.
7. **Redraw.** Run:
   ```bash
   python3 <skill-dir>/scripts/idea_map.py IDEA-MAP.md --check
   ```
   Fix each finding and run again until it exits 0.
8. **Read it back.** Look at the map and ask: Is any branch much bigger than the rest? Split it. Is any node linked to nothing and under a thin branch? It may not matter. Is any `Q` node blocking a decision? Say so to the user.

## Limits that keep the map readable

- At most 7 children under one node and 5 levels deep. The script flags more.
- Labels are cut at 60 characters in the diagram. The outline keeps the full text.
- Quotes, brackets, pipes, and angle brackets are removed from diagram labels so Mermaid always renders.
- If the map passes about 60 nodes, split it into one map per top-level branch and keep a top map that links them.

## Rendering

GitHub, GitLab, VS Code, Obsidian, and most Markdown viewers draw Mermaid blocks. To make an image file, use Mermaid CLI if it is installed:

```bash
npx -y @mermaid-js/mermaid-cli -i IDEA-MAP.md -o IDEA-MAP.svg
```

## Report

Give the user the map file path, the node and link counts the script printed, and any open question or conflict the map exposed.

## Script reference

`idea_map.py FILE.md [--check] [--max-children 7] [--max-depth 5]`. Standard library only. Idempotent: it rewrites only the generated blocks. `scripts/ideamap.py` is the shared engine; the `ingest-source` and `living-reference` skills carry identical copies.
