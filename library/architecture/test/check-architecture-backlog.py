#!/usr/bin/env python3
"""Validate each declared kind's ordered task queue, cards, context and links."""
from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
CATALOG = ROOT / 'library/architecture'
DOCS = CATALOG / 'docs'
REQUIRED = ('Context','Sources and scope','Dependencies and start condition','Expected result','Validation','Open decisions')
STATUSES = {'Ready','Needs decision','Deferred','Completed'}
EFFORTS = {'low','medium','high'}
errors = []
count = 0


def check_links(path):
    for target in re.findall(r'\[[^\]\n]*\]\(([^\s)]+)\)',path.read_text(encoding='utf-8')):
        url=urlsplit(target)
        if url.scheme or url.netloc or not url.path:
            continue
        candidate=ROOT/unquote(url.path) if url.path.startswith('library/') else path.parent/unquote(url.path)
        if not candidate.exists():
            errors.append(f'{path.relative_to(ROOT)}: missing link {target}')


registry=json.loads((DOCS/'kinds.json').read_text(encoding='utf-8'))
for kind in registry['kinds']:
    backlog=(DOCS/kind['docs']).parent/'backlog'
    index=backlog/'README.md'
    if not index.exists():
        errors.append(f'{kind["id"]}: no backlog index')
        continue
    packages_path=backlog/'workpackages.json'
    if not packages_path.is_file():
        errors.append(f'{kind["id"]}: no workpackage registry')
        continue
    packages=json.loads(packages_path.read_text(encoding='utf-8')).get('workpackages',[])
    package_ids=[p['id'] for p in packages]
    if not packages or len(package_ids)!=len(set(package_ids)):
        errors.append(f'{kind["id"]}: missing or duplicate workpackage identity')
    package_by_id={p['id']:p for p in packages}
    ownership={}
    for package in packages:
        for field in ('title','goal','start_condition','completion'):
            if not package.get(field,'').strip():
                errors.append(f'{package["id"]}: missing {field}')
        if package.get('merge_target')!='develop':
            errors.append(f'{package["id"]}: completed package must target develop')
        for dependency in package.get('depends_on',[]):
            if dependency not in package_by_id:
                errors.append(f'{package["id"]}: unknown dependency {dependency}')
        for task in package.get('tasks',[]):
            if task in ownership:
                errors.append(f'{task}: multiple workpackage owners')
            ownership[task]=package['id']
        if not package.get('tasks'):
            errors.append(f'{package["id"]}: empty workpackage')
    visiting=set();visited=set()
    def visit(package_id):
        if package_id in visiting:
            errors.append(f'{package_id}: cyclic workpackage dependencies')
            return
        if package_id in visited or package_id not in package_by_id:return
        visiting.add(package_id)
        for dependency in package_by_id[package_id].get('depends_on',[]):visit(dependency)
        visiting.remove(package_id);visited.add(package_id)
    for package_id in package_by_id:visit(package_id)
    rows=[]
    orders=[]
    current_package=None
    for line in index.read_text(encoding='utf-8').splitlines():
        heading=re.fullmatch(r'### (wp-[a-z0-9-]+)',line)
        if heading:
            current_package=heading.group(1)
            if current_package not in package_by_id:
                errors.append(f'{kind["id"]}: unknown workpackage table {current_package}')
        elif line.startswith('## '):current_package=None
        match=re.fullmatch(r'\| (?:(\d+) \| )?\[[^\]]+\]\(([^/)]+\.md)\) \| ([^|]*) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|',line)
        if match:
            order,name,goal,status,effort,trigger=match.groups()
            rows.append((name,goal.strip(),status.strip(),effort.strip(),trigger.strip(),current_package))
            if order:
                orders.append(int(order))
                if current_package!=ownership.get(name):
                    errors.append(f'{name}: queue table disagrees with workpackage owner')
                if status.strip()=='Completed':
                    errors.append(f'{kind["id"]}: completed task is still queued: {name}')
            elif status.strip()!='Completed':
                errors.append(f'{kind["id"]}: active task lacks an order: {name}')
    cards={p.name for p in backlog.glob('*.md') if p.name!='README.md'}
    linked=[name for name,_,_,_,_,_ in rows]
    if set(linked)!=cards or len(linked)!=len(set(linked)):
        errors.append(f'{kind["id"]}: task/index mismatch or duplicate: {set(linked)^cards}')
    if set(ownership)!=cards:
        errors.append(f'{kind["id"]}: task/workpackage coverage mismatch: {set(ownership)^cards}')
    for package_id in package_ids:
        section=re.search(rf'^### {re.escape(package_id)}\n(.*?)(?=^### |^## |\Z)',index.read_text(encoding='utf-8'),re.M|re.S)
        if not section:
            errors.append(f'{package_id}: no discoverable queue section')
        else:
            for field in ('goal','start_condition','completion'):
                if package_by_id[package_id].get(field) not in section.group(1):
                    errors.append(f'{package_id}: stale documented {field}')
    if not rows or orders!=list(range(1,len(orders)+1)):
        errors.append(f'{kind["id"]}: queue order is missing, duplicated or not contiguous')
    for name,goal,status,effort,trigger,_ in rows:
        path=backlog/name
        if not path.exists():continue
        text=path.read_text(encoding='utf-8')
        if f'Workpackage: [{ownership.get(name)}](README.md#{ownership.get(name)})' not in text:
            errors.append(f'{path}: missing/inconsistent workpackage link')
        if not goal:
            errors.append(f'{path}: missing task goal in index')
        if effort not in EFFORTS:
            errors.append(f'{path}: invalid effort {effort!r}; expected low, medium or high')
        if status not in STATUSES or f'Status: {status}\n' not in text or not trigger:
            errors.append(f'{path}: missing/inconsistent task state or start condition')
        for section in REQUIRED:
            match=re.search(rf'^## {re.escape(section)}\n(.*?)(?=^## |\Z)',text,re.M|re.S)
            if not match or not match.group(1).strip():errors.append(f'{path}: missing {section}')
        if '[Backlog index](README.md#queue)' not in text or '[Shared execution guidance](README.md' not in text:
            errors.append(f'{path}: missing canonical queue/shared guidance')
    for path in [index,*sorted(backlog.glob('*.md'))]:check_links(path)
    intents_path=backlog/'planned-deliveries.json'
    if kind['id']=='service':
        model=json.loads((backlog.parent/'catalog.json').read_text(encoding='utf-8'))
        contexts=json.loads(intents_path.read_text(encoding='utf-8'))
        expected={v['id'] for v in model['variation_points'] if v['planned'] or v['spec_status']=='implemented' and any(s=='planned' for s in v['stack_status'].values())}
        if set(contexts['delivery_intents'])!=expected:
            errors.append('planned delivery ownership differs from planned/spec-only intents')
        for intent,task in contexts['delivery_intents'].items():
            if task not in ownership or intent not in (backlog/task).read_text(encoding='utf-8'):
                errors.append(f'{intent}: missing contextual task owner')
        gaps={f['id'] for f in model['features'] if f['coverage_policy'] in ('not-mapped','partial')}
        if set(contexts['feature_dispositions'])!=gaps:
            errors.append('feature gap disposition coverage differs from model')
        for feature,disposition in contexts['feature_dispositions'].items():
            if disposition['task'] not in ownership or not disposition['disposition']:
                errors.append(f'{feature}: missing gap task/disposition')
        if not contexts.get('common_disposition'):
            errors.append('Common has no explicit disposition')
    count+=len(cards)
for path in [CATALOG/'README.md',DOCS/'README.md',CATALOG/'test/backlog-cards/PLAN.md']:
    check_links(path)
if errors:
    print('\n'.join(errors),file=sys.stderr);sys.exit(1)
print(f'architecture backlog ok: {count} cards across {len(registry["kinds"])} kind(s), workpackage coverage/dependencies/merge criteria, queue order, goals, effort, states, context and links')
