#!/usr/bin/env python3
"""Verify the bounded cache-source retirement and its preserved provenance."""
import hashlib
import json
import posixpath
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[4]
REF = ROOT / 'library/architecture/docs/service/reference/cache'


def verify():
    manifest = json.loads((REF / 'manifest.json').read_text())
    old = manifest['removed_root']
    assert not (ROOT / old).exists(), 'Retired source container still exists'
    assets = manifest['assets']
    moved = [a for a in assets if a['action'] == 'move']
    assert len(assets) == 16 and len(moved) == 8
    assert len({a['archive'] for a in assets}) == len(assets), 'Duplicate archive destination'
    originals = subprocess.check_output(
        ['git', 'ls-tree', '-r', '--name-only', manifest['baseline'], '--', old], cwd=ROOT
    ).decode().splitlines()
    assert set(originals) == {a['source'] for a in moved}, 'Incomplete source ownership coverage'
    for asset in assets:
        saved = ROOT / asset['archive']
        assert saved.resolve().is_relative_to(REF.resolve()) and saved.suffix == '.txt'
        assert hashlib.sha256(saved.read_bytes()).hexdigest() == asset['sha256'], saved
        before = subprocess.check_output(['git', 'show', manifest['baseline'] + ':' + asset['source']], cwd=ROOT)
        assert hashlib.sha256(before).hexdigest() == asset['sha256'], 'Invented provenance'
        if asset['action'] == 'move':
            assert not (ROOT / asset['source']).exists(), 'Original skill still published'
        else:
            assert (ROOT / asset['source']).read_bytes() == saved.read_bytes(), 'Example was changed'
    consumers = manifest['consumers']
    assert len(consumers) == manifest['baseline_consumer_files'] == 52
    assert len({c['path'] for c in consumers}) == len(consumers)
    assert sum(c['references'] for c in consumers) == manifest['baseline_reference_records'] == 255
    # Compare identities with the accepted baseline, not just manifest totals.
    snapshot_root = 'library/architecture/test/legacy-migration/'
    def baseline_json(name):
        data = subprocess.check_output(['git', 'show', manifest['baseline'] + ':' + snapshot_root + name], cwd=ROOT)
        return json.loads(data)
    index = baseline_json('inventory.json')
    paths = []
    for name in index['path_tables']:
        table = baseline_json(name)
        assert table['first_path_id'] == len(paths)
        paths.extend(table['paths'])
    baseline_units = [u for name in index['shards'] for u in baseline_json(name)['units']]
    units = [u for u in baseline_units if paths[u[1]] == old + '/solution-cached-db.skill.md']
    current_dir = ROOT / snapshot_root
    current_index = json.loads((current_dir / 'inventory.json').read_text())
    current_paths = [p for name in current_index['path_tables']
                     for p in json.loads((current_dir / name).read_text())['paths']]
    assert current_paths[:len(paths)] == paths, 'Baseline path IDs changed'
    current_units = {current_paths[u[1]]: u[0] for name in current_index['shards']
                     for u in json.loads((current_dir / name).read_text())['units']}
    expected_units = {paths[u[1]]: u[0] for u in baseline_units
                      if paths[u[1]] != old + '/solution-cached-db.skill.md'}
    assert current_units == expected_units, 'Surviving owner IDs changed or unrelated owner removed'
    assert len(units) == 1
    unit = units[0]
    assert unit[4] == len(moved) and unit[5] == manifest['baseline_reference_records']
    expected_consumers = {paths[i] for i in unit[6]}
    # The snapshot unit excludes self-consumers; recover them from preserved links.
    for asset in moved:
        text = (ROOT / asset['archive']).read_text()
        targets = re.findall(r'\[\[([^\]|\n]+)', text) + re.findall(r'\]\(([^\s)]+)\)', text)
        for target in targets:
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            resolved = url.path if url.path.startswith('library/') else posixpath.join(posixpath.dirname(asset['source']), url.path)
            if posixpath.normpath(resolved).startswith(old + '/'):
                expected_consumers.add(asset['source'])
    assert {c['path'] for c in consumers} == expected_consumers, 'Baseline consumer set differs'
    for repair in manifest['repaired_consumers']:
        if 'before_sha256' in repair:
            before = subprocess.check_output(['git', 'show', manifest['baseline'] + ':' + repair['path']], cwd=ROOT)
            assert hashlib.sha256(before).hexdigest() == repair['before_sha256'], 'Wrong consumer provenance'
    for consumer in consumers:
        path = ROOT / consumer['path']
        if consumer['treatment'].startswith('removed-original'):
            assert not path.exists()
        else:
            assert path.exists(), 'Consumer disappeared: ' + consumer['path']
    for consumer in manifest['repaired_consumers']:
        path = ROOT / consumer['path']
        if path.suffix != '.md':
            continue
        text = path.read_text()
        if text.startswith('---\n'):
            header = text.split('---', 2)[1]
            assert 'Retired cache contribution' not in header, 'Notice inside YAML: ' + consumer['path']
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')[:-1]
    for name in tracked:
        path = ROOT / name
        if not path.is_file() or path.suffix != '.md':
            continue
        text = path.read_text()
        if name.endswith('.skill.md'):
            assert not re.search(r'^name:\s*solution-cached-db\s*$', text, re.M), 'Retired skill identity'
            header = text.split('---', 2)[1] if text.startswith('---') else ''
            assert 'reference/cache/' not in header, 'Archive recorded as a skill dependency'
        targets = re.findall(r'\[\[([^\]|\n]+)', text) + re.findall(r'\]\(([^\s)]+)\)', text)
        for target in targets:
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            resolved = Path(url.path) if url.path.startswith('library/') else Path(name).parent / unquote(url.path)
            normalized = posixpath.normpath(str(resolved))
            assert not (normalized == old or normalized.startswith(old + '/')), 'Live link to retired source: ' + name
    # Changing this retirement never changes the current runtime catalog.
    changed = subprocess.check_output(['git', 'diff', '--no-renames', '--name-only', manifest['baseline']], cwd=ROOT).decode().splitlines()
    assert not any(p.startswith('library/architecture/implementation/') or '/examples/' in p for p in changed), 'Unreviewed runtime edit'
    assert len(changed) <= manifest['scope_limit'], 'Stage exceeds path budget'
    print('Cache retirement OK: 8 old files retired, 16 exact snapshots, 52 consumers accounted for; no live source links.')


if __name__ == '__main__':
    verify()
