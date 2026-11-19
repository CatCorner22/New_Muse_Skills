# AGENTS.md

This repository is a skill library for Muse Code. It holds no application code.

- Layout: `plugins/<plugin>/plugin.json` and `plugins/<plugin>/skills/<skill>/SKILL.md`. A skill's `name` must equal its folder name, and every skill name must be unique across plugins.
- Before you edit a skill, read `plugins/agent-workflow/skills/writing-agent-skills/SKILL.md`.
- A skill ported from another host gets `adapters/muse.md` and a one-line Muse pointer under its title.
- Never add `disable-model-invocation`: Muse hides skills that carry it.
- After any change, run `bash scripts/check.sh` and fix every FAIL before you commit. Regenerate the plugin table in `README.md` when you add or remove a skill.
- Commit no cache files (`__pycache__`, `.pytest_cache`, `*.pyc`) and no secrets. Keep private tailoring in `*.private.md`.
- Write in plain English: active voice, digits, short sentences; use `must`, `must not`, and `may` for duties and permissions.
