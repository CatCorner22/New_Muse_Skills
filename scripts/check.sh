#!/usr/bin/env bash
# Validate every skill and plugin in this repository.
set -uo pipefail
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/.."
fail=0
for s in plugins/*/skills/*/; do
  n=$(basename "$s")
  grep -qE "^name: *['\"]?$n['\"]? *$" "$s/SKILL.md" || { echo "FAIL name != folder: $s"; fail=1; }
  if command -v muse >/dev/null; then muse skills validate "$s" >/dev/null 2>&1 || { echo "FAIL muse validate: $s"; muse skills validate "$s" 2>&1 | tail -3; fail=1; }; fi
done
for p in plugins/*/; do python3 -c "import json;m=json.load(open('$p/plugin.json'));assert m['name'] and m['description'] and m['version']" || { echo "FAIL manifest: $p"; fail=1; }; done
dupes=$(ls -d plugins/*/skills/*/ | xargs -n1 basename | sort | uniq -d); [ -z "$dupes" ] || { echo "FAIL duplicate skills: $dupes"; fail=1; }
junk=$(find . -path ./.git -prune -o \( -name __pycache__ -o -name .pytest_cache -o -name '*.pyc' -o -name .DS_Store \) -print); [ -z "$junk" ] || { echo "FAIL cache files: $junk"; fail=1; }
grep -rn "disable-model-invocation" plugins --include=SKILL.md && { echo "FAIL: Muse hides skills with disable-model-invocation"; fail=1; }
if python3 -c "import pytest" 2>/dev/null; then
  for t in $(find plugins -type d -name tests -not -path '*/node_modules/*'); do
    (cd "$(dirname "$t")" && python3 -m pytest -q -p no:cacheprovider tests >/tmp/check-pytest.log 2>&1) || { echo "FAIL tests: $t"; tail -5 /tmp/check-pytest.log; fail=1; }
  done
fi
[ $fail = 0 ] && echo "OK: $(ls -d plugins/*/skills/*/ | wc -l) skills in $(ls plugins | wc -l) plugins"
exit $fail
