#!/usr/bin/env python3
"""Check the preparation inventory; delivery stages add their own acceptance gates."""
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
inventory = json.loads((HERE / 'before-inventory.json').read_text())
files = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', inventory['baseline']], cwd=ROOT, text=True).splitlines()
catalog = json.loads(subprocess.check_output(['git', 'show', inventory['baseline'] + ':library/architecture/docs/service/catalog.json'], cwd=ROOT, text=True))
planned = [v['id'] for v in catalog['variation_points'] if v['planned']]
assert len(planned) == 12, 'Expected exactly 12 baseline planned VP records'
assert set(inventory['delivery_intents']) == set(planned) | {'vp-external-id'}, 'Missing or invented delivery intent'
artifacts = inventory['artifacts']
sources = [a['source'] for a in artifacts]
assert len(sources) == len(set(sources)), 'Duplicate artifact disposition'
assert {f for f in files if f.startswith('library/architecture/agent/')} == {s for s in sources if s.startswith('library/architecture/agent/')}, 'Incomplete agent inventory'
for artifact in artifacts:
    assert artifact['source'] in files, artifact['source']
    assert artifact['classification'] and artifact['target'] and artifact['disposition']
for item in inventory['implementation_roots']:
    assert item['tracked_files'] == sum(f.startswith(item['source'] + '/') for f in files), item['source']
    assert item['target'] == item['source'].replace('architecture/', 'architecture/implementation/service/', 1)
print(f'Preparation inventory OK: {len(planned)} planned VPs + external-ID; {len(artifacts)} artifacts; 4 implementation roots. Delivery checks pending.')
