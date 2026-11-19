# Reviewing and merging another AI's package (Claude, Gemini, Perplexity, Copilot, Muse, Cursor)

The user runs parallel drafts in several tools and asks for a verdict and a merge. The tool's own inventory or self-review is a claim, not evidence. This procedure produced 4 merges that the user accepted without rework.

## Procedure
1. **Capture.** Copy every file to `captures/<vendor>/` unchanged. Unzip into `~/<vendor>_review/`. Record file count, word counts, and formats in the memo header.
2. **Verify the inventory's claims by measurement, not reading.**
   - Modal census: `scripts/modal_census.py <files>` → counts of must / must not / shall / shall not / will / should / may not / and-or. Quote the numbers.
   - Style scan: `scripts/style_check.py <files>` → passive, archaisms, doublets, long sentences.
   - Source overlap: extract URLs from both registers; report exact-URL overlap, domain overlap, and each side's unique domains. (Claude vs Devin: 492 vs 100 URLs, 13 exact overlaps, 32 of 62 domains — which showed where each base was unique.)
   - Grep the current drafts for the vendor's topic terms to find **true gaps** (0 hits = gap) versus restatements of rules you already have (most of a vendor's "new" concepts map to existing articles: Cursor 22 of 24).
3. **Verify only the load-bearing legal and clinical claims** against primary sources — the ones that would change a rule if wrong (a statute's effective date, a cap, a court holding, a standard's text). Three per package is typical. Record each in `evidence.md` with grade, and log the ones you could not verify.
4. **Classify every candidate import:** (a) verified and new → import; (b) new but unsourced or contested (dose caps, confinement clauses) → import only as a flagged "Clinic Protocol Option" requiring counsel review, or decline; (c) restatement → cite as independent corroboration in the claims table; (d) out of scope (a fine-tuning pipeline inside an ethics package) → say so and skip; (e) wrong → record in `conflicts.md` with the correct source.
5. **Write `deliverables/NN_<Vendor>_Review.md`:** what they produced · verification you ran (numbers) · where the suites agree (independent convergence = high confidence) · material differences as a decision table (issue / vendor / ours / note) · weaknesses found · recommended imports in order · effort estimate.
6. **Ask exactly one question if a merge decision is the user's** (obligation convention; whether to include contested options; tone changes). Otherwise state the assumption and proceed.
7. **Import, convert, rebuild.** Convert modals (see `drafting-rules.md`), split stacked duties, add the vendor's unique sources to the unified register with grades (`origin=<vendor>`, `corroborated=both` when both bases found it), run the style scan, rebuild DOCX/PDF/ZIP, append the version's trigger list to the Revision History.

## Patterns by vendor (observed Nov 2026; re-check each time)
- **Claude**: broad (548 sources, 44 passes), long tabulated sentences (172 > 35 words), FK-scored patient twins, templates and reviewer packets worth importing; no source grades; "must" throughout; FAERS/CT.gov harm pulls that became the "N in 100" table.
- **Gemini ("Argon")**: shall/shall not throughout; rich edge-case inventories (50 scenarios) that fill real gaps; asserts unsourced "statutory" numbers (dose ceilings, intervals, vitals thresholds) — never import as fact; packs out-of-scope material (LLM fine-tuning) into the ethics manual.
- **Muse**: close-reading verification pass; its corrections against rule text tend to hold (Oregon touch-rule versioning; no family-history question in OAR 5050). Changes notes, rarely rules.
- **Cursor**: concept lists that mostly restate existing articles; 1–2 genuinely new rules; cites sources worth queuing.
- **Perplexity / Copilot**: compare by URL overlap and claim verification; expect shallow sourcing and marketing-grade "will".

## Red flags in any package
"Statutory" numbers with no citation · a "verified" label with no method · 100% agreement with your own draft (mirror-imaging) · ethics text that argues (MSCD principle 9) · a confinement, waiver, or arbitration clause presented as protective · sources that are one press release under 5 names.
