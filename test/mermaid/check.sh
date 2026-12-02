#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
VALIDATOR="$ROOT/library/design/mermaid-diagram.skill/scripts/validate.mjs"
CACHE="$ROOT/test/tmp/mermaid"
if [ ! -d "$CACHE/node_modules" ] || ! cmp -s "$(dirname "$VALIDATOR")/package-lock.json" "$CACHE/package-lock.json"; then
  echo "Mermaid dependencies missing/stale: bash test/mermaid/setup.sh" >&2
  exit 1
fi
# Run an exact copy beside dependencies outside the published skill tree, so
# skill sync never scans/copies installed npm packages as skill-owned assets.
cp "$VALIDATOR" "$CACHE/validate.mjs"
# Explicit maintained scope. Frozen stack architecture catalogs and generated copies
# are excluded; nothing here depends on git, a remote ref or migration history.
node "$CACHE/validate.mjs" --root "$ROOT" library/architecture library/develop library/devops library/common-workflow library/ansible library/design skills
