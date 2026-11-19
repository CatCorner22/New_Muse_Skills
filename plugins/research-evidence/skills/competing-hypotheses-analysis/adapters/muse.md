# competing-hypotheses-analysis on Muse

Read this file at the start of every run on Muse Code, Muse Spark, Muse Wonder, or the Meta Model API. It adds Muse run rules. It changes no rule in `SKILL.md`.

UNVERIFIED: nobody has run this skill on Muse yet. The failure modes (F1 to F15) and defects (section 4) come from the Muse research report in this repository, `plugins/muse-guardrails/references/research/report.md` (2026-11-10). That report uses public sources, and nobody reproduced its findings.

## Install

- Install the whole `competing-hypotheses-analysis` folder with `muse skills install ./competing-hypotheses-analysis --scope user`, or copy it to `<repo>/.agents/skills/competing-hypotheses-analysis/`. Check it first with `muse skills validate ./competing-hypotheses-analysis`. Keep every folder beside `SKILL.md` (references/).
- Or install its plugin, `research-evidence`, with `muse plugins install ./plugins/research-evidence --scope user`.
- Muse Code loads a skill when someone invokes it or when its skill-recall observer surfaces it. To load this skill every time, add 1 line to the project's `AGENTS.md` that names `<skill folder>/SKILL.md` and `<skill folder>/adapters/muse.md`.

## Tool mapping

| The skill says | On Muse |
|---|---|
| a script in `scripts/` | Muse Code: `python3 <skill folder>/scripts/<script>` with the arguments in `SKILL.md`. The Meta AI app and meta.ai have no shell: do the step by hand, and say it was by hand. |
| a sub-agent, reviewer or independent pass | Muse Code: a custom sub-agent passed with `muse --agents "$(cat agents.json)"`, with its own written scope. Where no sub-agent can start, run the pass yourself in a fresh context and label it self-review. |
| a web search or fetch | Muse Code's web tools. Record the URL and the date read for every source. |
| `references/your-environment.md` | Fill it in once per project. Keep private details in `your-environment.private.md` and keep that file out of git. |

## Run rules

1. **Rule; do not abstain.** Muse tends to decline or hedge when it could answer from the evidence (F1). Give the answer the evidence supports, state its confidence, and name what would change it.
2. **Stop at 2 passes.** Muse repeats review loops (F8). Run any check at most twice on unchanged input.
3. **Confirm every tool call ran.** On Muse Code, tool calls sometimes come out as plain text and never run (section 4, item 3). Read the output and exit status. If you did not see output, it did not run; do not report it as run.
4. **Re-read this skill after compaction.** Long sessions drift after compaction (F9). After a compaction, re-read `SKILL.md` and this file before the next step.
5. **Use high effort.** Muse Code's default effort is `high` (`--reasoning-effort` or `/effort`), and the Meta provider rejects `none` (https://dev.meta.ai/docs/muse-code/configuration, read 2026-11-18).
