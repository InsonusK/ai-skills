#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if ! command -v aism >/dev/null 2>&1; then
    echo "aism executable not found in PATH. Install it:" >&2
    echo "  curl -fsSL https://raw.githubusercontent.com/InsonusK/go-ai-skill-manager/master/scripts/install.sh | sh" >&2
    exit 1
fi

bash ./check-link-direction.sh
bash ./check-vp-attach.sh
bash ./check-vp-diagrams.sh
bash ./check-templates.sh
python3 ../library/architecture/agent/dotnet-namespaces/migrate.py
bash ./check-conformance.sh
python3 ./check-architecture-tags.py
python3 ./check-architecture-backlog.py
python3 ../library/architecture/agent/design-rethink/wave-3/catalog.py
python3 ../library/architecture/agent/design-rethink/wave-4/check.py
python3 ../library/architecture/agent/layout-placement/check.py
python3 ../library/architecture/agent/layout-placement/test_placement.py
python3 ./check-adr-conformance.py

aism --version
aism sync
