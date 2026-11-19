# Drafting rules: MSCD 5th ed. adapted for one-way codes

Source: Adams, *A Manual of Style for Contract Drafting* (5th ed.). A code of ethics or controls manual is one-way (it binds a class of actors, not counterparties), so the modal scheme is adapted. **This user's standing convention (high confidence): "must" for every duty, "must not" for every prohibition, "may" for discretion, no "shall", every number in digits.** Apply every other MSCD rule as written.

## Modal verbs
| Category | Word | Test | Forbidden substitutes |
|---|---|---|---|
| Duty | must | "has a duty to" | shall, will, is required to, is obligated to, agrees to, undertakes to, should (in operative text) |
| Prohibition | must not | "has a duty not to" | shall not, may not (ambiguous: also "might not"), is not permitted to (allowed only as a plain-language gloss in patient documents) |
| Discretion | may | "is permitted to" | can, is entitled to, has the right to (patient documents may say "you have the right to") |
| Policy / statement of fact | present tense | — | will (reserve for contingent future events) |
| Possibility | might | — | may (never for possibility) |
| Condition | if / when + present tense | — | "in the event that", "provided that" |

One category of language per sentence. One obligation per sentence. The actor is the grammatical subject and the verb is active: "The Provider must document…", never "Documentation must be completed".

## Ambiguity and lexicon
- No "and/or": write "X or Y or both" or restructure.
- No doublets or strings: "any and all" → "all"; "null and void" → "void"; "terms and conditions" → "terms"; "including but not limited to" → "including".
- No archaisms: herein, hereof, thereof, hereby, whereas, aforesaid, said/such as a determiner, witnesseth.
- "such" only in "such as". "Material", "reasonable efforts": define once or avoid.
- Distributive scope: write "each Provider", not "Providers"; state whether a duty runs to the Clinic, the Provider, or both.
- Modifiers sit next to what they modify; when a list is modified, tabulate it.

## Structure
- Articles → numbered sections (7.3) → tabulated enumerations (a), (b) … (i), (ii). Every enumeration ends its penultimate item with "; and" or "; or" — never mix.
- Defined terms: capitalized, defined once in Article 1, used exactly, never defined if used once. Definitions describe, they do not impose duties.
- Soft limit 25 words per sentence; hard flag at 35 unless the sentence is a tabulated list.
- No persuasion, rationale, or redundancy in operative text; reasons go in a Drafting Note or the Report.
- Numbers in digits throughout ("2 monitors", "1st Dosing Session", "48 hours", "about 4 in 100"). Avoid starting a sentence with a digit; recast.
- Dates as "7 Apr 2026" or "April 7, 2026" consistently within a suite; cite rules with their effective version ("OAR 333-333-5120 (2024 text)").

## Patient-facing documents (Posters, Guide)
Same conventions, lower reading level: target Flesch-Kincaid grade ≤ 6 for posters and ≤ 8 for the Guide; "you" and "staff"; "Staff must…" and "No staff member may…" are acceptable because they read as rights to a lay reader; 24-pt minimum body type on posters; fill-in blanks for the 3 complaint numbers; one idea per line.

## Converting vendor text
Vendor packages arrive in shall/shall not (Gemini), should (consultants), or "will" (marketing). Convert mechanically, then re-read: "shall" → "must"; "shall not"/"may not" → "must not"; "should" → decide: duty ("must") or Best Practice (move to the Manual's recommendations list); "will" → present tense unless it states a contingent future. Split any sentence that stacks 2+ duties. Run `scripts/style_check.py` after conversion; 0 flags except tabulated long clauses is the release bar.
