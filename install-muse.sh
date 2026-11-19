#!/usr/bin/env bash
# Install plugins from this repository into Muse Code (user scope).
set -euo pipefail
cd "$(dirname "$0")"
command -v muse >/dev/null || { echo "muse not found: curl -fsSL https://dev.meta.ai/install.sh | bash" >&2; exit 1; }
plugins=("$@"); [ ${#plugins[@]} -gt 0 ] || plugins=($(ls plugins))
for p in "${plugins[@]}"; do
  [ -f "plugins/$p/plugin.json" ] || { echo "no plugin: $p" >&2; exit 1; }
  echo "== $p"; muse plugins install "plugins/$p" --scope "${MUSE_SCOPE:-user}"
done
