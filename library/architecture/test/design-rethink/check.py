#!/usr/bin/env python3
"""Run the shared-contract, stack-realization and complete catalog checks."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
for script in (HERE / 'check-wave-1.py', HERE / 'wave-2/check.py', HERE / 'wave-3/catalog.py', HERE / 'wave-4/check.py', HERE.parent / 'layout-placement/check.py'):
    subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)
print('Design gates OK: shared contracts, stack boundaries and complete feature/VP maps and authoring procedures, plus physical layout ownership.')
