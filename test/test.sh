#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if ! command -v aism >/dev/null 2>&1; then
    echo "aism executable not found in PATH. Install it:" >&2
    echo "  curl -fsSL https://raw.githubusercontent.com/InsonusK/go-ai-skill-manager/master/scripts/install.sh | sh" >&2
    exit 1
fi

bash ./mermaid/check.sh
python3 ./mermaid/test_validator.py
bash ./check-link-direction.sh
bash ../library/architecture/test/check-vp-attach.sh
bash ../library/architecture/test/check-vp-diagrams.sh
bash ../library/architecture/test/check-templates.sh
python3 ../library/architecture/test/dotnet-namespaces/migrate.py
bash ../library/architecture/test/check-conformance.sh
python3 ../library/architecture/test/check-architecture-tags.py
python3 ../library/architecture/test/check-architecture-backlog.py
python3 ../library/architecture/test/design-rethink/check.py
python3 ../library/architecture/test/design-rethink/wave-6/check.py
python3 ../library/architecture/test/diagram-conformance/check.py
python3 ../library/architecture/test/layout-placement/test_placement.py
python3 ./check-adr-conformance.py

aism --version
aism sync
