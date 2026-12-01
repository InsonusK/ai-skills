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
print(f'Baseline inventory OK: {len(planned)} planned VPs + external-ID; {len(artifacts)} artifacts; 4 implementation roots.')

# Validate final artifact dispositions independently of the original proposed targets.
import io
import re
import tarfile
from urllib.parse import unquote, urlsplit

after = json.loads((HERE / 'after-inventory.json').read_text())['artifacts']
assert len(after) == len({a['source'] for a in after}), 'Duplicate final disposition'
assert set(sources) <= {a['source'] for a in after}, 'Lost baseline verification artifact'
for artifact in after:
    source, target = ROOT / artifact['source'], ROOT / artifact['target']
    assert target.is_file(), f'Missing disposition target: {target}'
    assert artifact['disposition'], f'Missing purpose: {target}'
    if source != target:
        assert not source.exists(), f'Old verification artifact survives: {source}'
retained = {a['target'] for a in after if a['source'] == a['target']}
agent_files = {p.relative_to(ROOT).as_posix() for p in (ROOT / 'library/architecture/agent').rglob('*') if p.is_file() and '__pycache__' not in p.parts}
assert agent_files == retained | {'library/architecture/agent/README.md'}, 'Unclassified artifact under agent'

catalog_path = ROOT / 'library/architecture/docs/service/catalog.json'
current = json.loads(catalog_path.read_text())
for key in ('variation_points', 'features'):
    # Evidence paths move; architecture/readiness fields do not.
    def semantics(items):
        return [{k: v for k, v in row.items() if k not in ('evidence', 'status_evidence')} for row in items]
    assert semantics(current[key]) == semantics(catalog[key]), f'{key}: changed architecture/readiness'
registry = json.loads((ROOT / 'library/architecture/docs/kinds.json').read_text())['kinds']
assert [kind['id'] for kind in registry] == ['service'], 'Invented kind'
assert registry[0]['spec'] == '../implementation/service/spec'
for stack, path in registry[0]['stacks'].items():
    assert path == '../implementation/service/' + stack

# Compare all original implementation files in one archive. Only reference strings
# may change in runnable assets; declarations/steps/runtime code must survive.
roots = [item['source'] for item in inventory['implementation_roots']]
archive = subprocess.check_output(['git', 'archive', inventory['baseline'], *roots], cwd=ROOT)
preserved = 0
source_tar = tarfile.open(fileobj=io.BytesIO(archive))
for member in source_tar:
    if not member.isfile():
        continue
    old = member.name
    new = old.replace('architecture/', 'architecture/implementation/service/', 1)
    target = ROOT / new
    assert target.is_file(), f'Lost implementation artifact: {old}'
    if '/examples' not in old and '/templates/' not in old and '/conformance/' not in old:
        continue
    if target.suffix == '.md':
        continue
    before = source_tar.extractfile(member).read()
    expected = before
    for area in ('spec', 'go', 'dotnet', 'python'):
        expected = expected.replace(('library/architecture/' + area + '/').encode(), ('library/architecture/implementation/service/' + area + '/').encode())
    for name in ('check-conformance.sh', 'check-templates.sh', 'check-vp-attach.sh', 'check-vp-diagrams.sh', 'check-architecture-tags.py', 'check-architecture-backlog.py'):
        expected = expected.replace(('test/' + name).encode(), ('library/architecture/test/' + name).encode())
    assert target.read_bytes() == expected, f'Unexpected delivery change: {new}'
    preserved += 1
for item in inventory['implementation_roots']:
    assert not (ROOT / item['source']).exists(), 'Old Service root survives'

# Exclude fenced/inline code before reading Markdown links; Go indexing syntax
# and illustrative import examples are not navigation links.
checked = 0
for directory in ('docs', 'test', 'agent', 'authoring'):
    for page in (ROOT / 'library/architecture' / directory).rglob('*.md'):
        if 'examples' in page.parts or 'templates' in page.parts:
            continue
        text = re.sub(r'```.*?```', '', page.read_text(), flags=re.S)
        text = re.sub(r'`[^`\n]*`', '', text)
        for ref in re.findall(r'\[[^\]\n]*\]\(([^\s)]+)\)', text):
            url = urlsplit(ref)
            if url.scheme or url.netloc or not url.path:
                continue
            name = unquote(url.path)
            target = ROOT / name if name.startswith('library/') else page.parent / name
            assert target.exists(), f'{page.relative_to(ROOT)}: missing {ref}'
        checked += 1
assert not (ROOT / 'library/architecture/docs/service/layout-placement.md').exists()
assert not (ROOT / 'library/architecture/docs/service/current-architecture-review.md').exists()
assert not (ROOT / 'library/architecture/authoring/architecture-kind-create.skill/references/second-kind-transition.md').exists()
print(f'Migration OK: {len(after)} artifact dispositions; {preserved} delivered assets preserve content except source references; {checked} documentation/report pages; Service-only registry and readiness unchanged.')
