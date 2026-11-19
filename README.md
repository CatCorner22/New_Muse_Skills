# New_Muse_Skills

A curated library of 113 agent skills in 12 plugins, packaged for Muse Code. Each plugin has a root `plugin.json` (Agent Plugins schema 1.0.0). Each skill folder holds `SKILL.md` plus its scripts, references, and `adapters/muse.md` where it has one.

Ken Adams drafting (`ken-adams-drafting`) and source ingestion and living references (`knowledge-studio`) are the core. `hinshitsu` (品質, quality) is the Japanese-themed quality plugin, version 3.1.0, Muse build.

## Install on Muse Code

```bash
git clone https://github.com/CatCorner22/New_Muse_Skills.git && cd New_Muse_Skills
bash install-muse.sh            # every plugin, user scope
bash install-muse.sh ken-adams-drafting knowledge-studio   # chosen plugins
```

Or install one skill: `muse skills install plugins/<plugin>/skills/<skill> --scope user`, or copy its folder to `<repo>/.agents/skills/`.

## Check

```bash
bash scripts/check.sh   # muse skills validate on every skill, name/folder match, no cache files, plugin tests
```

## Plugins

| Plugin | Skills | Skill names |
|---|---|---|
| `agent-discipline` | 16 | ask-or-assume, autonomy-ledger, claim-evidence-pairing, completion-evidence-gate, context-budget-governor, inventory-before-fetch, model-sanity-regression, narrow-read-discipline, negative-constraint-compiler, premise-check, read-manifest, retrieval-verification-gate, rules-hygiene, scope-and-blast-radius-check, test-impact-selector, tool-call-validator |
| `agent-workflow` | 17 | agent-secret-hygiene, improve-system, ooda-lean-loop, pii-minimization-before-send, pipeline-preflight, proactive-agency, skill-format-porter, skill-library-audit, sterile-cockpit-context, task-contract, tool-inventory-control, tool-loop-breaker, tool-schema-sanitizer, unblock-yourself, untrusted-content-quarantine, workspace-mise-en-place, writing-agent-skills |
| `build-engineering` | 19 | clean-minimal-code, compound-engineering, deliverable-first, duckdb-local-analytics, evidence-based-ui-design, explanation-design, pdf-data-extraction, real-time-testing, review-and-ship, software-archaeology, stable-architecture, structured-output-contract, supabase-postgres-best-practices, technical-documentation, test-tamper-audit, ui-engineering, ux-engineering, verified-retry, visual-build-loop |
| `chicken-little-overwatch-plugin` | 1 | chicken-little-overwatch |
| `hinshitsu` | 7 | hinshitsu, hinshitsu-audit, hinshitsu-baby-bird-plan, hinshitsu-challenge, hinshitsu-delivery, hinshitsu-gauge, hinshitsu-record |
| `ken-adams-drafting` | 9 | adams-plain-grade, adams-policy-drafting, adams-smart-brevity, ethics-code-suite, legal-citation-research, mscd-contracts, one-way-optimal-language, style-guide-lock, unambiguous-language |
| `knowledge-studio` | 3 | idea-map, ingest-source, living-reference |
| `model-ops` | 8 | cost-per-task-meter, long-context-placement, model-handoff-at-boundary, model-router, output-language-lock, prompt-cache-prefix-design, provider-migration-checklist, rate-limit-budgeter |
| `muse-guardrails` | 8 | muse-abstention-recovery, muse-agent-action-gate, muse-api-integration-check, muse-benchmark-skepticism, muse-injection-hygiene, muse-long-session-hygiene, muse-privacy-minimization, muse-verification-pass |
| `research-evidence` | 13 | bayesian-updating, causal-inference, citation-liveness-check, competing-hypotheses-analysis, compute-not-recall, exhaustive-research, investigative-research, reference-class-forecasting, retrieval-first-gate, source-freshness-check, statistical-literacy, survey-triangulation, temporal-grounding |
| `review-red-team` | 11 | after-action-review, fmea, internal-focus-group, pre-mortem, progressive-resistance-critique, proofreading-marks, red-team-lead, restraint-pass, root-cause-analysis, stress-test-robustness, the-challenger |
| `rumsfelds-binoculars` | 1 | rumsfelds-binoculars |

## Sources

Selected from CatCorner22/agent-skills-export (Muse builds), CatCorner22/devin (hinshitsu), CatCorner22/ChatGPT_Skills (knowledge-studio), CatCorner22/Claude_Skills_2, CatCorner22/lovable-skills, and the first-party plugin set. Where 2 skills overlapped, the stronger one stayed. Skills ported from other hosts carry `adapters/muse.md`; their Muse notes are UNVERIFIED until run on Muse.
