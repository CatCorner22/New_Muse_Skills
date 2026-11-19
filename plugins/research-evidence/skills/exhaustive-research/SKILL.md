---
name: exhaustive-research
description: "Run a long, saturation-driven research session on any question — technical, scientific, legal, market, product, historical, or about a codebase — and keep going until the coverage matrix is full and new sources stop changing the answer, not until the first good answer appears. Charter the question, enumerate every source class before reading any, collect breadth-then-depth with a logged query ladder, verify load-bearing claims against primary sources, and deliver a graded claims table, a coverage matrix and a research log. Use when the user asks for research, a deep dive, a literature review, a landscape or state-of-the-art survey, 'everything about X', 'find all the ways to…', 'leave no stone unturned', a comparison of options, or a long/exhaustive/thorough investigation, and whenever a research answer must survive an expert's scrutiny. Scope boundary: identifying or locating a specific person, family line, record, heir or document → `investigative-research`; formatting the bibliography → `citation-literacy`; writing the paper → `academic-writing`; probability and effect-size math → `statistical-literacy`; the executive summary → `smart-brevity`; getting past a single blocked page or tool → `unblock-yourself`."
---

# Exhaustive research

> **Muse.** Read `adapters/muse.md` before the first step. It maps this skill's tools to Muse and adds run rules for Muse's known failure modes.

The job is to find out what is true about a question and show the work, so the user never needs to re-research it. "Exhaustive" is measured, not felt: the session ends when the stopping rule in §6 is met, never because an answer looks good enough, the clock feels long, or context is getting full.

**Standing rules**
- Plan for hours, not minutes. Treat the session budget as the whole session. Do not ask "should I keep going?"; the answer is yes until §6 says stop.
- Everything lives on disk from the first minute (§7). Context will be summarized mid-session; the files are the memory.
- Never state as fact what one source said. Grade it (§4) and say *established*, *probable*, *contested*, *single-source* or *unknown*.
- When a route to a source is blocked, run `unblock-yourself` before marking the cell "unavailable".

## 1. Charter (write `charter.md` before searching)

1. **The question, verbatim**, then restated in one precise sentence. Resolve ambiguity by asking the user up front, in one batch, only where two readings produce different research; otherwise pick the broader reading and label it.
2. **Decompose** into sub-questions until each can be answered by a fact, a list, a number, or a judgment with stated criteria. Expect 5–20. Give each an ID (Q1, Q2…).
3. **Definition of done** per sub-question: what evidence would settle it, and what "unknowable" would look like.
4. **Known unknowns**: what you do not know yet that would change the plan (jargon, the right field name, who the authorities are, which versions matter).
5. **Deliverable**: who reads it, what decision it feeds, format (§8), and the depth they want. Default to the full report; offer a Smart Brevity front page.
6. **Constraints**: date range, jurisdictions, versions, languages, budget (paid sources need a go-ahead; everything free does not).

## 2. Enumerate the source universe (before reading anything)

List every class of source that could bear on any sub-question, then build the **coverage matrix**: rows = sub-questions, columns = source classes, cell ∈ {`—` not searched, `nil` searched/nothing, `✓` found, `✗` unavailable + reason}. Save as `coverage.md`. The matrix is the definition of exhaustive.

Source classes to consider for every question (strike the ones that cannot apply, and write why):

| Class | Examples |
|---|---|
| Primary / authoritative | specs, RFCs, standards (ISO, IETF, W3C, NIST), statutes, regulations, court opinions, filings (SEC EDGAR), patents, original datasets, the source code itself, official docs and changelogs |
| Peer-reviewed and preprint | journals, arXiv/bioRxiv/SSRN, conference proceedings, theses, systematic reviews; forward and backward citation chains |
| Grey literature | white papers, government and NGO reports, standards-body drafts, vendor benchmarks, consulting reports, procurement documents |
| Practitioner | engineering blogs, postmortems, conference talks and slides, podcasts with transcripts, newsletters, books |
| Community | GitHub issues/PRs/discussions, mailing lists, Stack Overflow, HN, Reddit, Discord/Slack archives, forums specific to the field |
| Data you can generate | run the code, reproduce the benchmark, query the API, measure it, build a tiny experiment, count things in a dataset |
| Market and commercial | pricing pages, terms of service, release notes, job postings, funding databases, app-store listings, product teardowns |
| Historical | Wayback Machine and archive.today captures, old versions of docs, release tags, deleted pages, newspaper archives |
| People | named experts, maintainers, authors; what they have said publicly (talks, threads, interviews). Contacting them is a confirm-first action |
| Adjacent fields | the same problem under a different name in another discipline; non-English sources; adjacent jurisdictions or ecosystems |

## 3. Collect: breadth first, then depth

**Breadth pass (fast):** one query per sub-question per source class to find the vocabulary, the authorities, and the shape of the debate. Capture every candidate source in `sources.csv` (id, title, url, class, date, found-via, status). Do not read deeply yet.

**Query ladder** — run every rung for each sub-question before marking a class `nil`:
1. The user's words.
2. The field's jargon and formal names (learned in the breadth pass).
3. Synonyms, acronyms spelled out and in, product/version names, old names.
4. Negations and failures: "X doesn't work", "X vs Y", "why not X", "X postmortem", "X deprecated".
5. Site-scoped: `site:` the authority you expect to have it; `site:github.com`, `site:news.ycombinator.com`, `site:arxiv.org`, the regulator, the standards body.
6. Time-scoped: last year; the year the thing launched; before a known change.
7. Other languages when the field has a non-English center of gravity (翻訳, Übersetzung, traducción — search the native term).
8. Pages 2–5 of results, not page 1. Repeat with a second engine or index (DuckDuckGo, Bing, Google Scholar, Semantic Scholar, Crossref, OpenAlex, GitHub code search, package registries).

**Snowball:** for every source that matters, follow (a) its references backward, (b) who cites it forward, (c) the same author's other work, (d) the links on the page, (e) the discussion about it (HN/Reddit/issue threads). Snowballing routinely doubles the source list and finds the dissenting view.

**Depth pass:** read the load-bearing sources in full, not the abstract or the summary. Pull the exact passage, number, table or line of code into `evidence.md` with the source id, page/section/line, and date accessed. Save a raw capture (HTML, PDF, or a `curl -sL` dump) to `captures/`.

**Log every query** in `research-log.md`: timestamp, sub-question, tool/engine, exact query, hits worth keeping, nil results. A nil result is a finding; it goes in the matrix.

**Fan out when the tree is wide.** If five or more sub-questions are independent, run them in parallel with subagents or child sessions (or a dynamic workflow for a staged pipeline), each writing to its own `q<N>/` folder in the same shape, then merge. Give each worker the charter, its sub-question's definition of done, and the ladder; collect their logs.

## 4. Verify and grade

Grade every source you rely on, in `sources.csv`:

| Grade | Meaning |
|---|---|
| **A** | Primary and authoritative for this claim: the spec, the statute, the code, the original dataset, the author's own statement about their own work |
| **B** | Secondary but expert and checkable: peer-reviewed paper, official docs restating the spec, a maintainer's blog with reproducible detail |
| **C** | Informed but unverified: practitioner posts, talks, reputable journalism, community answers with evidence |
| **D** | Hearsay or marketing: forum assertions without evidence, vendor claims, SEO content, AI-generated summaries |

Rules:
- Every **load-bearing claim** (one that, if wrong, changes the answer) needs an A source, or two independent B/C sources that do not share an origin. Trace secondary sources to their origin; many "independent" sources are one press release.
- **Reproduce what you can.** If the claim is a number, a behavior, or a benchmark, and the inputs are available, run it. Your own measurement is an A source for this question and its conditions.
- **Check the date and the version.** Note what version, jurisdiction, or period a claim applies to. A true-in-2021 claim about a library is a different claim today.
- **Look for the dissent.** For every consensus claim, search explicitly for the counter-view ("X is wrong", "X criticism", "X retraction", issue threads). Record it even when you reject it.
- **Record conflicts** in `conflicts.md`: the two claims, their sources and grades, the resolution, and the reasoning. An unresolved conflict is reported as *contested*, never silently picked.

## 5. Synthesize

Build the **claims table** (`claims.md`): claim · sub-question · confidence · sources (ids and grades) · version/date scope · notes. Confidence words, defined:

- *Established* — A source, or ≥2 independent B sources, no credible dissent found after searching for it.
- *Probable* — good evidence, a named gap remains (one source, or an unresolved minor conflict).
- *Contested* — credible sources disagree; both sides shown.
- *Single-source* — only one origin found after the full ladder; stated as such.
- *Unknown* — searched (list where), not found.

Then write the narrative: the map of the territory (what the camps, options, or mechanisms are), the answer to each sub-question, and what the evidence does **not** support. Answer the user's actual question first, in one paragraph, confidence word first.

## 6. Stopping rule (the only way the session ends)

Stop when **all** of the following are true, and write the check into the log:

1. Every cell of the coverage matrix is `✓`, `nil`, or `✗` with a reason. No `—` remains.
2. The full query ladder ran for every sub-question that is still *probable*, *single-source* or *unknown*.
3. Snowballing was done from every A and B source.
4. The last five new sources read changed no claim's confidence and added no new claim. (Reset the count whenever one does.)
5. Every load-bearing claim is *established*, or is labeled with its exact gap.
6. Every known-unknown from the charter is answered or marked unanswerable with what was tried.
7. Every conflict in `conflicts.md` has a resolution or is reported as *contested*.

Not stopping conditions: a convincing answer appeared early; the session has run a long time; context is nearly full (checkpoint and continue, see §7); the user has not replied to a progress note (they are not blocking you).

If the user asks for an answer before the rule is met, deliver the report as it stands, with the coverage matrix showing what remains, and keep going unless they say stop.

## 7. Long-session mechanics on this machine

- **Case folder** `research-<slug>/`: `charter.md`, `coverage.md`, `research-log.md`, `sources.csv`, `evidence.md`, `conflicts.md`, `claims.md`, `report.md`, `captures/`, `q<N>/` for fan-out workers. Create it before the first search and update it after every source, not at the end.
- **Checkpoint before context runs out.** Keep `STATE.md` at the top of the folder: what is done, what is next, which cell you are in. After any context summary, read `STATE.md`, `coverage.md` and the tail of the log first, then resume. Use `extend_context` only when a summary would land mid-source.
- **Fetching:** `curl -sL -A "research-bot (contact: user)"` for static pages; the Chrome instance (CDP at `localhost:29229`, Playwright) for JavaScript pages; Wayback CDX (`web.archive.org/cdx/search/cdx?url=…&output=json`) for history. Keyless APIs: arXiv (`export.arxiv.org/api/query`), Semantic Scholar, Crossref, OpenAlex, GitHub (`gh api`), PyPI/npm registry JSON, SEC EDGAR full-text, CourtListener, Chronicling America. Respect `robots.txt` and rate limits; never script a login or evade a paywall; paywalled material goes through the user's own account in their browser, with a note of what to open.
- **Reading code is research.** `pip download` / `npm pack` the package and read it; `git log -S`, `git blame`, and the test suite answer "why" questions that docs never will.
- **Progress notes to the user:** one non-blocking message at the end of the breadth pass (shape of the territory, surprises, any genuine decision), then at major confidence changes. Never a blocking message mid-research unless a confirm-first action or a paid source is needed.
- **Parallelism:** independent sub-questions → subagents or child sessions, each with its own `q<N>/` folder; merge their `sources.csv` and matrix rows; de-duplicate by URL and DOI.

## 8. Report format (`report.md`)

```
# [Question]
**Prepared:** date · **For:** · **Scope and constraints:** · **Sources read:** N (A: a, B: b, C: c, D: d) · **Queries run:** M

## Answer
One paragraph. Confidence word first. The caveat lives here, not in an appendix.

## What is established
Numbered claims, each with confidence and source ids.

## The map
How the territory is organized: options, camps, mechanisms, timeline — tables where they beat prose.

## Answers by sub-question
Q1… each with evidence, grade, and version/date scope.

## Conflicts and how they were resolved

## What was not found
Coverage matrix with nil/unavailable cells and why they matter.

## Open questions and what would settle them
Ranked by how much each would move the answer; where to get it; cost.

## Sources
Full references with access dates; grade on each.

## Appendix
Research log · query ladder per sub-question · evidence excerpts · captures index.
```

Attach the report and the case folder (zipped) to the final message. Offer a Smart Brevity front page for a reader who will not open the report.

## 9. Pitfalls

- Stopping at the first coherent answer. Coherence is not coverage.
- Reading summaries of sources instead of the sources. Abstracts and AI overviews are D-grade until checked.
- Counting ten blog posts that cite one press release as ten sources.
- Searching only page 1, only in English, only with the user's words.
- Letting the user's framing become the hypothesis. Give every framing a competitor and search for it.
- Not logging nil results, then re-running the same dead queries after a context summary.
- Asking the user for things a search would find (the field's name for X, who the authority is, what version they run — read the lockfile).
- Writing the report from memory at the end instead of from `claims.md`, and losing citations.
- Treating a `✗` cell as final without having run `unblock-yourself`.
