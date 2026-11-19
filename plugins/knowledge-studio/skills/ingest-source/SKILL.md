---
name: ingest-source
description: Capture one source (URL, PDF, article, video transcript, pasted text, or file) into the project's knowledge base as an analyzed note, then rebuild knowledge/INDEX.md and the knowledge idea map (knowledge/MAP.md). Use when the user says "ingest", "save this to my project", "add this to my knowledge base", "remember this source", or asks a question the knowledge base may already answer. Not for building a rule-by-rule reference document (use living-reference) or for mapping a topic that has no sources yet (use idea-map).
---

# Ingest source

> **Muse.** Read `adapters/muse.md` before the first step. It maps this skill's tools to Muse and adds run rules for Muse's known failure modes.

Research disappears when the session ends. This skill keeps it. It turns each source into one analyzed note, so later sessions read a short index instead of the whole source.

Do not store raw dumps. Write the note a future reader needs: what the source says, the numbers worth keeping, and how it fits with what is already known.

## Layout

```
knowledge/
  INDEX.md          generated: one line per source, grouped by first tag. Read this first.
  MAP.md            generated: idea map of the knowledge base (mind map + link graph + check)
  sources/<slug>.md one analyzed note per source. The only files you edit.
```

`scripts/kb.py` creates the folders on first use. Never edit `INDEX.md` or `MAP.md` by hand.

## Workflow

1. **Get the source.**
   - URL: fetch it. If the page needs JavaScript, use a browser tool.
   - PDF or file: read it. For a long PDF, read every page you cite.
   - Pasted text or transcript: use it as given.
   - If you cannot read it, say so and stop. Never ingest what you have not read.
2. **Check what exists.** Read `knowledge/INDEX.md`. Open only the notes on the same topic. If this source is already there, you will replace its note (same slug), not add a second one.
3. **Analyze.** In your own words, pull out:
   - What it is and who made it: author or origin, outlet, date.
   - 3 to 10 key concepts, each one clear without the original.
   - Concrete data: numbers with units, steps, exact quotes with page or timestamp.
   - How it relates to existing notes: agrees with, contradicts, or extends.
4. **Write the note** from `templates/source-note.template.md` to a scratch file named `<slug>.md`. The slug is short kebab-case, such as `huberman-zone2-protocol`.
   - Fill every field. Write `unknown` for anything the source does not state.
   - `Tags`: the first tag is the note's home branch in the mind map. Reuse existing tags from `INDEX.md` before you invent one.
   - `Answers`: one line on the questions this note answers. It becomes the index line.
   - Under `## Relation to existing knowledge`, name each related note as `` `slug` `` after a verb: `agrees with`, `contradicts`, `extends`, `applies`, `updates`. Each becomes a labelled link in the map. Write "First source on this topic." if there are none.
5. **Add and rebuild.** Run:
   ```bash
   python3 <skill-dir>/scripts/kb.py add path/to/<slug>.md --kb knowledge --check
   ```
   It copies the note into `knowledge/sources/`, replaces any note with the same slug, and rebuilds `INDEX.md` and `MAP.md`. Fix every finding it prints (missing fields, links to notes that do not exist) and run `kb.py refresh --kb knowledge --check` until it exits 0.
6. **Report** in 3 to 5 lines: the note path, the key concepts, and any conflict with an existing note the user should know about.

## Answering questions later

When a question touches an ingested topic:

1. Read `knowledge/INDEX.md`. Pick the notes whose `Answers` line fits.
2. Read `knowledge/MAP.md` when the question spans topics. The link graph shows which notes agree or conflict.
3. Open only those notes. Answer from them and cite each note by slug. Say when the knowledge base does not cover the question.

## Rules

- One note per source. Re-ingesting replaces the note.
- Never invent an author, date, outlet, or URL. Write `unknown`.
- Keep notes self-contained. A reader should not need the original.
- Keep a source's conflict visible. Do not quietly pick a winner; record `contradicts` and say which claim has better evidence.
- When notes on one topic pile up (about 5 or more), offer to turn them into a living reference with the `living-reference` skill.

## Script reference

`kb.py add NOTE.md [NOTE.md ...] [--kb DIR] [--check]` and `kb.py refresh [--kb DIR] [--check]`. Standard library only. Idempotent. `--check` exits 1 when the knowledge check has findings. `scripts/ideamap.py` is the shared map engine; keep it identical to the copy in the `idea-map` skill.
