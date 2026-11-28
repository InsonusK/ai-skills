#!/usr/bin/env bash
# Mechanical checks for the treeview migration. Exit 0 = clean. See STATUS.md.
cd "$(dirname "$0")"

rc=0
python3 check.py || rc=1

# C5 ground truth: mermaid.parse every changed .mmd and every inline mermaid block
# in changed files. Requires `npm ci` in validate/ once.
files=$(git -C ../.. diff --name-only --diff-filter=ACM origin/develop -- 'library/**/*.mmd' 'library/**/*.md')
if [ -n "$files" ]; then
  if [ ! -d validate/node_modules ]; then
    echo "validate/node_modules missing — run: (cd test/treeview-migration/validate && npm ci)" >&2
    exit 1
  fi
  (cd validate && node parse-all.mjs $(for f in $files; do echo "../../../$f"; done)) || rc=1
fi
exit $rc
