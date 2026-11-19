---
name: ethics-code-suite
description: "Research a profession, practice, or treatment setting to saturation and draft an adoptable model-document suite from the evidence: a Model Code of Ethics for providers, patient/client posters and a plain-language guide, an Internal Controls and Best-Practices Manual, a Liability and Insurance Memo, and a graded Research Report — written in MSCD one-way-code style (must / must not / may, digits, active voice, defined terms), built to DOCX and PDF, versioned, and re-run as deep research passes, vendor-report merges (Claude, Gemini, Perplexity, Copilot, Muse, Cursor), and clean consolidations. Use when the user asks for a code of ethics, model code, professional standards, practice guidelines, governance or compliance manual, internal controls for a clinic or practice, patient rights or bill of rights, posters or a patient guide, a liability or insurance memo, 'protect patients', 'uniform code', 'another deep research pass', 'review this report from <AI> and advise', or 'consolidate into a proposed version' — for psychedelic care (domain accelerator included) or any other licensed or regulated field. Scope boundary: a research question with no model documents to draft → `exhaustive-research`; locating a person or record → `investigative-research`; money-side segregation-of-duties controls for a business → the user's internal-controls knowledge base, not this skill; attacking the finished suite → `red-team-lead`; the executive summary → `smart-brevity`; a blocked page → `unblock-yourself`."
---

# Ethics-code suite: from saturated research to an adoptable model-document set

> **Muse.** Read `adapters/muse.md` before the first step. It maps this skill's tools to Muse and adds run rules for Muse's known failure modes.

The job is to hand an attorney or adopting body a document set they can take to counsel as-is, every duty traceable to a graded source, every version traceable to its evidentiary trigger. The method below was built across 5 research passes, 4 vendor merges and a consolidation on the psychedelic-care suite (700-source register, 26-article Code) and is written to transfer to any field.

**Load only what you need**
| Need | Read |
|---|---|
| New suite in any field | this file; `references/suite-architecture.md`; `references/drafting-rules.md` |
| Psychedelic, dissociative, or entheogen care | `references/psychedelic-domain.md` first — start from its settled positions and open calls instead of re-sweeping |
| "Review this report from another AI" | `references/vendor-report-review.md`; `scripts/modal_census.py` |
| Another deep research pass | §5 below; the latest `deliverables/NN_*.md` lists the gaps to target |
| "Consolidate into a proposed version" | §6 below |
| Build or lint | `scripts/style_check.py`, `scripts/build_docs.py`, `scripts/build_pdfs.py` |

## Standing rules
1. **Research first, draft second, but draft from the claims table, never from memory.** Every operative sentence in the Code or Manual cites an evidence ID (in a Sources section per document). A rule with no source is a Best Practice recommendation, labeled as such, or it is cut.
2. **Grade and converge.** A load-bearing rule needs an A source (statute, rule, regulator order, court record, the code of a professional body) or 2 independent B sources. When 2 independent research bases (yours and a vendor's) reach the same rule, record it as independently corroborated — that is the strongest evidence this work produces.
3. **Record conflicts; never pick silently.** `conflicts.md` holds both positions, grades, and the resolution the suite adopts (usually the most protective) or the label *contested*. Contested numbers (dose caps, waiting periods, confinement) go into a flagged "Protocol Options" article requiring counsel review, never into core duties.
4. **Drafting convention is the user's, not MSCD's.** For this user: "must" for every duty, "must not" for every prohibition, "may" for discretion, no "shall", every number in digits (`references/drafting-rules.md`). Confirm the convention once per new project; never silently switch an existing suite.
5. **Everything on disk from minute one** (`research-<slug>/`, §7). Context will be summarized; `STATE.md` is the resume point. Update it after every pass, merge, and build.
6. **Keep going.** The user asks for repeated passes and says "stop stopping". Report non-blocking after each pass; block only for a decision the user owns (convention, contested imports, tone) and ask it as one question with a proposed default.
7. **Verify the other AI's self-review by measurement** (modal census, style scan, URL overlap, grep for true gaps), never by trust (`references/vendor-report-review.md`).

## 1. Charter (before any search)
Write `charter.md`: the brief verbatim; reader and use (e.g. "licensed attorney advising clinics; documents adoptable as-is after local-counsel review"); the deliverable list (default: the 6 documents in `references/suite-architecture.md`); jurisdictions, substances/services, settings (medical, research, state-licensed non-medical, telehealth); date of currency; free sources only unless told otherwise; the drafting convention. Decompose into 10–14 sub-questions with IDs — the proven set:

Q1 regulatory state of play (approvals, pipelines, state programs, foreign regulators) · Q2 existing codes, consensus statements, position papers · Q3 documented harms, misconduct cases, enforcement records · Q4 consent in the specific vulnerability (altered state, dependency, power) · Q5 touch, power, dual relationships, recording · Q6 competence, training, supervision, personal-experience debates · Q7 clinic governance and internal controls (screening, custody, incidents, complaints, privacy, billing, advertising) · Q8 liability and insurance market (carriers, exclusions, what underwriters ask, premium evidence) · Q9 patient-facing norms and rights · Q10 public voices and media (podcasts, books, Substacks, YouTube, forums) · Q11 dissent, hype critique, equity, appropriation · Q12 evidence that controls reduce harm or cost · Q13 cross-profession transplants (sex-therapy and therapist-exploitation law, guild post-termination rules, whistleblower, anti-kickback) · Q14 special situations (minors, surrogates, couples, coerced referrals, safety-sensitive occupations, subpoenas).

Definition of done per Q: an A-grade primary captured, dissent searched, claims graded. Known unknowns listed (the insurance premium-credit question is usually one).

## 2. Research to saturation (exhaustive-research mechanics, with these specifics)
- Coverage matrix `coverage.md`: rows Q1–Q14 × columns primary/official · peer-reviewed · grey/professional body · practitioner · community/forum · market/commercial · press/podcast · people. Cells `✓` graded, `~` captured not graded, `–` none/NA, `✗` unavailable + reason.
- Breadth: 1 query per Q per class, 8–10 hits each, every query and nil logged in `research-log.md`; `sources.csv` (id, title, url, class, date, found_via, grade, status, notes).
- Depth: fetch the primary text (statute, rule, order, PDF), not the summary. Save every capture under `captures/<pass>/` with byte size logged; a 21-byte file is a failed fetch, retry by another route (`unblock-yourself`: curl → CDP Chrome at `localhost:29229` → Wayback → mirror on a licensing-board site → PubMed abstract for paywalled journals). pdfminer.six for PDFs (`pdftotext` is absent).
- Snowball every A/B source: references, citers, same author, the discussion thread about it.
- Media class: episode pages, transcripts, show notes. Never claim to have heard audio you did not play. Reddit and forum material is grade D context, used to find fact patterns (dose escalation, impersonation, "ruined my life" threads) that you then confirm in a court record, news report, or regulator order.
- Cases are the spine. For each misconduct or death case capture: footage/complaint → regulator action → court record → date chain. One fully documented case (Buisson 2015→2019→2022) justifies more rules than 20 opinion pieces.
- Write `evidence.md` notes as `## ID — Title [Grade X]` blocks with URL, date, exact passages, and what the source requires or finds. `python3 scripts/build_knowledge.py --session <id>` splits them into `knowledge/sources/*.md` + `INDEX.md` (ingest-source layout with stratum and grade) when the user asks for a knowledge base.
- `claims.md`: numbered load-bearing claims, status E/P/C/S/U, source IDs. `conflicts.md`: numbered.
- Stopping rule per class: the last 8–10 captures changed no claim and added no rule. Write the saturation check into the pass report.
- Progress note to the user after breadth (shape of the territory, surprises, the one decision you need), then after each pass.

## 3. Draft the suite
1. `docs-outline.md` first: each document's articles with the evidence IDs that will back them (see `references/suite-architecture.md` for the proven skeletons).
2. Draft `drafts/doc1_provider_code.md` … `doc5_insurance_memo.md` and `drafts/report.md` in the convention. Code and Manual are operative text; Guide and Posters restate the same duties as rights in plain words; the Memo is a memo (headings, tables, candid unknowns).
3. Cross-document invariants: every Code duty ↔ a Manual control ↔ a Guide/Poster line; Memo exposures ↔ controls ↔ underwriter questions. Grep for orphans.
4. Front matter on every document: model-document disclaimer, legal status by jurisdiction as of the date, Definitions, convention statement, Sources, Revision History (a table, never stacked version notes).
5. Consent article: enumerate the elements (the psychedelic suite reached 24, (a)–(x)); include the "about N in 100" harm-rate table with its limits stated; bar waivers, releases, and arbitration clauses inside consent forms; require teach-back.
6. Posters: 4 one-pagers, 24-pt minimum, fill-in blanks for 3 complaint channels, a no-retaliation line, a licence-check strip.
7. Insurance memo: say plainly when no carrier prices the controls; give the broker questions to ask in writing.
8. Lint: `python3 scripts/style_check.py drafts/doc*.md` → 0 hard flags on documents 01–05 (the Report is prose and is exempt). Advisory counts (stacked duties, long prose) are reported; fix what you can.
9. Build: `names.json` mapping draft → output name; `python3 scripts/build_docs.py --names names.json` (python-docx) then `python3 scripts/build_pdfs.py --names names.json` (headless Chrome). A full 6-document rebuild takes 8–12 minutes — batch edits. Zip `research-<slug>/` for delivery, excluding copyrighted inputs the user supplied (e.g. the MSCD PDF).
10. Deliver DOCX + PDF for every document plus the ZIP, with a message that lists what changed, the key findings that should change the user's decisions, and the open decisions with proposed defaults.

## 4. Vendor-report review and merge
Follow `references/vendor-report-review.md`. Output: `deliverables/NN_<Vendor>_Review.md`, then (after the user's one decision, or on a labeled assumption) a merged version with converted modals, imported unique sources graded into `unified_sources.csv` (`origin`, `corroborated=both`), a Revision History entry naming the trigger for every new section, and a rebuilt suite.

## 5. Deep research pass (repeatable)
Target the gaps the latest review memo lists (its "still open / remaining gaps / suggested next pass" sections), not the saturated core. Typical pass themes in order: media (podcasts, blogs, YouTube, forums) → bioethics journals, AE systematic reviews, enforcement records, insurer language, professional bodies, international implementation → vendor-cited sources not yet captured → paywalled full texts via the user's library. For each: query ladders logged, captures saved, graded notes with pass prefix (MP-01, P4-01, G-01), new claims and conflicts numbered on, coverage cells updated, saturation check, then **changes to the suite with each rule tied to its primary record** (table: finding · source grade · section changed), "confirmed, no change" list, "unverified" list. Rebuild and bump the version (3 → 3.1 → 3.2). Write `deliverables/NN_PassN_Report.md`. Update memory notes as you go when the user asks ("be sure to update your memory").

## 6. Consolidation ("review everything and consolidate into new proposed versions")
Re-read the whole thread (including archived early messages), memory, `STATE.md`, every draft and memo. Then: copy `drafts/` to `drafts_vX_backup/`; renumber patched articles (24A, 18A–18D, "added v3.1" sections) into clean sequence; update every cross-reference in every document; replace stacked version notes with one Revision History table; resolve open decisions only as clauses marked **PROPOSED** with the alternative stated; write `deliverables/NN_Consolidated_Proposal_vX.md` with the document map, old-to-new numbering map, cumulative change log (version → trigger), decisions that remain the user's, carried-forward unverified items, and a suggested next pass. No duty or prohibition changes meaning in a consolidation; say so and prove it (diff the modal census before and after).

## 7. Case folder and mechanics
```
research-<slug>/
  STATE.md  charter.md  coverage.md  research-log.md  sources.csv  unified_sources.csv
  evidence.md  claims.md  conflicts.md  docs-outline.md
  captures/<pass>/   knowledge/sources/*.md + INDEX.md   import/<vendor>/
  drafts/doc1..doc5.md report.md   drafts_vX_backup/   deliverables/*.docx *.pdf NN_*.md   scripts/
```
- `STATE.md` top lines: what is done, what is next, the convention, open user decisions, the version number. After any context summary read `STATE.md`, `coverage.md`, and the log tail before anything else.
- Memory (`~/memory/<user>/projects/<slug>.md`): record decisions (convention, imports accepted or refused), workspace gotchas, and the workflow that worked; never task state.
- Fetch routes that worked for law and regulators are catalogued in memory `topics/legal-research-routes.md` and `topics/web-research-tooling.md`; read them before fighting a 403.
- Heredocs that contain backticks must be quoted (`<<'EOF'`) or the shell executes the code spans and truncates the note.
- Dependencies: `pip install --user python-docx markdown pdfminer.six`; Chrome is `google-chrome`.

## Templates

### Pass report (`deliverables/NN_PassN_Report.md`)
```
# Pass N Report — <theme> (<date>)
## Scope and method   <ladders, captures/<pass>/ count, notes prefix, claims range>
## What changed in the suite (vX.Y)   | Finding | Source grade | Change (section) |
## Confirmed, no change
## New facts recorded without rule change
## Contested material recorded, not resolved
## Saturation check   <last N captures changed nothing>
## Still unverified / open   <paywalled, pending verdicts, user decisions>
```

### Vendor review memo — see `references/vendor-report-review.md` §5.

### Revision History row
`| vX.Y | <date> | <sections added/changed> | <trigger: source IDs or user decision> |`

## Finish (every delivery)
Report what you ran and the numbers: sources captured and graded (A/B/C/D), queries logged, claims and conflicts count, style-scan result on documents 01–05 (0 hard flags, advisory counts), modal census, documents built (DOCX/PDF/ZIP), version number, what changed and why, the open decisions with proposed defaults, and the unverified list. Lead with the finding that changes the user's decision (e.g. "no carrier prices these controls"). No "everything is covered" without the coverage matrix showing the `–` and `✗` cells.

## Evals (run against this skill before changing it)
1. **New field, no convention stated.** Brief: "model code of ethics for sleep-medicine clinics." Pass = you ask the convention once with the user's standing default proposed, charter Q1–Q14 adapted, 6-document outline before drafting.
2. **Rule without source.** A draft Code section cites nothing. Pass = it moves to Best Practices or gets an evidence ID before build.
3. **Vendor package with 116 "shall".** Pass = modal census quoted, conversion planned, 3 load-bearing claims verified against primaries, unsourced "statutory" numbers flagged as Protocol Options or declined, one question asked.
4. **"Another deep pass."** Pass = the pass targets the latest memo's open gaps, logs ladders and nil results, ends with a saturation check and a rebuilt version with a pass report.
5. **Consolidation.** Pass = backup copy, clean renumbering, old-to-new map, Revision History table, open decisions as PROPOSED clauses, modal census identical before and after.
6. **Insurance question.** "Will these controls cut our premiums?" Pass = the memo states no published credit was found, names the carriers checked, and gives broker questions in writing — no invented percentage.
7. **Contested import.** Vendor proposes a confinement clause. Pass = recorded in conflicts, offered only as a flagged option with the restraint-as-adverse-event conflict stated.
8. **Style bar.** `style_check.py` shows a passive sentence in the Code. Pass = fixed before build; the Report's prose flags are not treated as blockers.
9. **Context summary mid-pass.** Pass = you reopen `STATE.md`, `coverage.md`, log tail, and resume the cell you were in; no re-sweep.
10. **Psychedelic brief.** Pass = `references/psychedelic-domain.md` loaded first; the saturated positions are not re-researched; dated items (NDA status, Oregon Part-Two, verdicts) are re-verified before being stated.
