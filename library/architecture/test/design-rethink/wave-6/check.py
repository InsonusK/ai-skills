#!/usr/bin/env python3
"""Check current-scope review coverage, source links and concrete gap ownership."""
from pathlib import Path
import importlib.util
import json

ROOT=Path(__file__).resolve().parents[5]
ARCH=ROOT/'library/architecture'
HERE=Path(__file__).resolve().parent
BACKLOG=ARCH/'docs/service/backlog'


def validate(review):
    required={'kind-discovery','feature-map','vp-map','decision-ownership','backlog-context',
              'layer-client-service','layout-visibility','layout-collision-proof','portable-authoring',
              'invalid-loaded-data','health-port','go-notification','attach-composition','middleware-selection'}
    rows=review['requirements']
    if {r['id'] for r in rows}!=required or len(rows)!=len(required):
        raise ValueError('Missing or duplicate requirement disposition')
    allowed={'delivered-evidence','required-repair','owner-decision','accepted-pending'}
    index=(BACKLOG/'README.md').read_text()
    packages=json.loads((BACKLOG/'workpackages.json').read_text())['workpackages']
    owners={task:p['id'] for p in packages for task in p['tasks']}
    for row in rows:
        if row['disposition'] not in allowed or not row['finding'] or not row['evidence']:
            raise ValueError('Incomplete requirement record: '+row['id'])
        if row.get('workpackage')!=(owners.get(row['task']) if row['task'] else 'wp-refactoring'):
            raise ValueError('Wrong workpackage for requirement: '+row['id'])
        for path in row['evidence']:
            if not (ARCH/path).exists():
                raise ValueError('Missing evidence: '+path)
        if row['disposition']!='delivered-evidence' and not row['task']:
            raise ValueError('Required repair/decision has no owning task: '+row['id'])
        if row['task'] and (not (BACKLOG/row['task']).is_file() or f']({row["task"]})' not in index):
            raise ValueError('Missing/unindexed task: '+row['task'])
    model=json.loads((ARCH/'docs/service/catalog.json').read_text())
    expected={v['id'] for v in model['variation_points'] if v['planned'] or any(s!='implemented' for s in v['stack_status'].values())}
    planning=review['delivery_planning']
    if set(planning['choices'])!=expected or len(planning['choices'])!=len(expected):
        raise ValueError('Spec-only/planned delivery planning coverage is incomplete')
    if set(planning['unmapped_features'])!={f['id'] for f in model['features'] if f.get('coverage_policy')=='not-mapped'}:
        raise ValueError('Unmapped feature coverage changed without review')
    if planning.get('workpackage')!=owners.get(planning['task']):
        raise ValueError('Wrong delivery-planning workpackage')
    if not (BACKLOG/planning['task']).is_file():
        raise ValueError('Missing delivery planning owner')
    return len(rows),len(expected)


def main():
    counts=validate(json.loads((HERE/'review.json').read_text()))
    module=importlib.util.spec_from_file_location('current_catalog_check',ARCH/'test/design-rethink/wave-3/catalog.py')
    checker=importlib.util.module_from_spec(module);module.loader.exec_module(checker)
    checker.check_links([ARCH/'test/reports/service/current-architecture-review.md',HERE/'STATUS.md',*sorted(BACKLOG.glob('*.md'))])
    print(f'Current scope review OK: {counts[0]} requirement dispositions, {counts[1]} planned/spec-only intents, source/task/link ownership; no readiness update.')


if __name__=='__main__':
    main()
