#!/usr/bin/env python3
"""Check meaningful cache extraction, reviewed deletions and repaired consumers."""
import hashlib
import json
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent


def verify():
    record = json.loads((HERE / 'transfers/cache.json').read_text())
    old = record['removed_root']
    assert not (ROOT / old).exists(), 'Processed source still exists'
    assert not (ROOT / 'library/architecture/docs/service/reference/cache').exists(), 'Raw archive remains'
    texts = [(ROOT / p).read_text() for p in record['drafts']]
    sections = {m for text in texts for m in re.findall(r'^## ([SD]\d+) ', text, re.M)}
    assert sections == {f'S{i}' for i in range(1, 9)} | {f'D{i}' for i in range(1, 8)}
    covered = set(record['derived_sections'])
    removed = [a for a in record['assets'] if a['action'].startswith('delete')]
    assert len(removed) == 17 and len(record['deleted_descriptions']) == 9
    assert len({a['source'] for a in record['assets']}) == len(record['assets'])
    originals = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', record['baseline'], '--', old], cwd=ROOT).decode().splitlines()
    assert set(originals) == {a['source'] for a in removed if a['source'].startswith(old + '/')}
    for asset in record['assets']:
        before = subprocess.check_output(['git', 'show', record['baseline'] + ':' + asset['source']], cwd=ROOT)
        assert hashlib.sha256(before).hexdigest() == asset['sha256'], 'Wrong source provenance'
        assert asset['draft_sections'] and set(asset['draft_sections']) <= sections
        covered.update(asset['draft_sections'])
        if asset['action'].startswith('delete'):
            assert not (ROOT / asset['source']).exists(), 'Old description kept instead of removed'
        else:
            assert (ROOT / asset['source']).read_bytes() == before, 'Unreviewed example/plan changed'
    assert covered == sections, 'Unaccounted draft section'
    # Compare identities with the accepted baseline, not just receipt totals.
    def baseline_json(name):
        data = subprocess.check_output(['git', 'show', record['baseline'] + ':library/architecture/test/legacy-migration/' + name], cwd=ROOT)
        return json.loads(data)
    index = baseline_json('inventory.json')
    paths = [p for name in index['path_tables'] for p in baseline_json(name)['paths']]
    baseline_units = [u for name in index['shards'] for u in baseline_json(name)['units']]
    original_unit = next(u for u in baseline_units if paths[u[1]] == old + '/solution-cached-db.skill.md')
    expected_consumers = {paths[i] for i in original_unit[6]}
    for asset in removed:
        if not asset['source'].startswith(old + '/'):
            continue
        text = subprocess.check_output(['git', 'show', record['baseline'] + ':' + asset['source']], cwd=ROOT).decode()
        for target in re.findall(r'\[\[([^\]|\n]+)', text) + re.findall(r'\]\(([^\s)]+)\)', text):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            resolved = url.path if url.path.startswith('library/') else posixpath.join(posixpath.dirname(asset['source']), url.path)
            if posixpath.normpath(resolved).startswith(old + '/'):
                expected_consumers.add(asset['source'])
    assert {c['path'] for c in record['consumers']} == expected_consumers
    assert len(expected_consumers) == record['baseline_consumer_files'] == 52
    assert original_unit[5] == record['baseline_reference_records'] == sum(c['references'] for c in record['consumers']) == 255
    deleted = {a['source'] for a in removed}
    for c in record['consumers']:
        if c['path'] not in deleted:
            assert (ROOT / c['path']).exists(), 'Unreviewed consumer removed'
    for p in record['mixed_remaining']:
        assert (ROOT / p).exists(), 'Mixed material silently discarded'
    current_index = json.loads((HERE / 'inventory.json').read_text())
    current_paths = [p for name in current_index['path_tables'] for p in json.loads((HERE / name).read_text())['paths']]
    assert current_paths[:len(paths)] == paths, 'Baseline path IDs changed'
    removed_owners = {a['owner'] for a in removed}
    current_units = {current_paths[u[1]]: u[0] for name in current_index['shards'] for u in json.loads((HERE / name).read_text())['units']}
    assert current_units == {paths[u[1]]: u[0] for u in baseline_units if paths[u[1]] not in removed_owners}
    for name in subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')[:-1]:
        path = ROOT / name
        if not path.is_file() or path.suffix != '.md':
            continue
        text = path.read_text()
        if name.startswith('library/go/architecture/'):
            assert 'Retired cache contribution' not in text, 'A label substitutes for removal'
            assert all(Path(p).name.removesuffix('.md') not in text for p in record['deleted_descriptions']), 'Pointer to a deleted construction skill'
        if name.endswith('.skill.md'):
            header = text.split('---', 2)[1] if text.startswith('---') else ''
            assert '/draft/' not in header and '/reference/cache/' not in header, 'Draft recorded as a skill dependency'
        for target in re.findall(r'\[\[([^\]|\n]+)', text) + re.findall(r'\]\(([^\s)]+)\)', text):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            raw = unquote(url.path)
            resolved = raw if raw.startswith('library/') else posixpath.join(posixpath.dirname(name), raw)
            normalized = posixpath.normpath(resolved)
            assert not (normalized == old or normalized.startswith(old + '/')), 'Live link to removed source: ' + name
            assert normalized.removesuffix('.md') not in {p.removesuffix('.md') for p in record['deleted_descriptions']}, 'Live link to removed cache-only description: ' + name
    changed = subprocess.check_output(['git', 'diff', '--no-renames', '--name-only', record['baseline']], cwd=ROOT).decode().splitlines()
    assert not any(p.startswith('library/architecture/implementation/') or '/examples/' in p for p in changed), 'Unreviewed runtime edit'
    assert len(changed) <= record['scope_limit'], 'Stage exceeds path budget'
    print('Cache extraction OK: 2 substantive drafts, 17 old files removed, 52 source consumers accounted for; no raw archive or mass labels.')


if __name__ == '__main__':
    verify()
