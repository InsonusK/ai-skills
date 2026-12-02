#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SOURCE="$ROOT/library/design/mermaid-diagram.skill/scripts"
CACHE="$ROOT/test/tmp/mermaid"
mkdir -p "$CACHE"
cp "$SOURCE/package.json" "$SOURCE/package-lock.json" "$CACHE/"
npm ci --ignore-scripts --prefix "$CACHE"
