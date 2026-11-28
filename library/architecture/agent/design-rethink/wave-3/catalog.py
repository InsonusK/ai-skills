#!/usr/bin/env python3
"""Render/check catalog views from curated evidence plus current skill/ADR assets."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[5]
DOCS = ROOT / 'library/architecture/docs'
ARCH = DOCS.parent
STACKS = ('go', 'dotnet', 'python')
MODEL = DOCS / 'catalog.json'


def slug(text):
    return re.sub(r'[^\w -]', '', text.lower()).replace(' ', '-')


def cell(text):
    return ' '.join(str(text).split()).replace('|', '\\|')


def link(path, label):
    return f'[{cell(label)}]({path})'


def rel(path):
    import os
    return Path(os.path.relpath(path, DOCS)).as_posix()


def evidence(refs):
    return ', '.join(link(p, 'source' if len(refs) == 1 else f'source {i+1}') for i, p in enumerate(refs))


def metadata(path, field):
    match = re.search(rf'^{field}: (.+)$', path.read_text().split('---', 2)[1], re.M)
    return match.group(1) if match else None


def spec_path(identifier):
    return ARCH / f'spec/{identifier}.skill/{identifier}.skill.md'


def stack_path(identifier, stack):
    return ARCH / f'{stack}/{identifier}-in-{stack}.skill/{identifier}-in-{stack}.skill.md'


def realization(identifier, stack):
    path = stack_path(identifier, stack)
    if not path.exists():
        return '—'
    return link(rel(path), 'implemented' if (path.parent / 'examples').is_dir() else 'skill only')


def state(vp):
    if vp['planned']:
        return 'planned'
    if all(stack_path(vp['id'], s).exists() and (stack_path(vp['id'], s).parent / 'examples').is_dir() for s in STACKS):
        return 'implemented'
    return 'partial realization' if any(stack_path(vp['id'], s).exists() for s in STACKS) else 'spec only'


def table(headers, rows):
    return '| ' + ' | '.join(headers) + ' |\n|' + '|'.join('---' for _ in headers) + '|\n' + ''.join('| ' + ' | '.join(map(cell, row)) + ' |\n' for row in rows)


def example_lineage():
    rows = []
    for stack in STACKS:
        for manifest in sorted((ARCH / stack).glob('*.skill/attach*.allow')):
            for line in manifest.read_text().splitlines():
                if not line.startswith('base '):
                    continue
                target = ROOT / line.removeprefix('base ')
                owner = manifest.parent.name.removesuffix(f'-in-{stack}.skill')
                parent = target.parent.name.removesuffix(f'-in-{stack}.skill')
                rows.append((stack, owner, parent, manifest, target))
    return rows


def adr_owners():
    owners = [(p, 'Shared specifications') for p in sorted((ARCH / 'spec').glob('*/*.skill.md'))]
    for stack in STACKS:
        owners += [(p, f'{stack} realizations') for p in sorted((ARCH / stack).glob('*/*.skill.md'))]
    for name in ('api-client', 'app-layers', 'app-api-layer', 'app-command-layer'):
        owners.append((ROOT / f'library/develop/core/{name}.skill/{name}.skill.md', 'Shared layer/client contracts'))
    owners.append((ROOT / 'library/develop/dotnet/app-layers-in-dotnet.skill/app-layers-in-dotnet.skill.md', '.NET layer contract'))
    return owners


def records():
    return [(owner, group, adr) for owner, group in adr_owners() for adr in sorted((owner.parent / 'adr').glob('*.md'))]


def validate(model):
    errors = []
    vps = {v['id']: v for v in model['variation_points']}
    features = {f['id']: f for f in model['features']}
    contracts = {c['id']: c for c in model['contracts']}
    for kind, rows in (('VP', model['variation_points']), ('feature', model['features']), ('contract', model['contracts'])):
        if len(rows) != len({r['id'] for r in rows}):
            errors.append(f'Duplicate {kind} ID')
    if set(vps) & set(contracts):
        errors.append('VP and contract graph IDs overlap')
    actual = {p.name.removesuffix('.skill.md') for p in (ARCH / 'spec').glob('*/*.skill.md')}
    declared = {v['id'] for v in vps.values() if not v['planned']}
    if actual != declared:
        errors.append(f'Spec coverage differs: missing {actual-declared}; invented {declared-actual}')
    for stack in STACKS:
        for path in (ARCH / stack).glob('*/*.skill.md'):
            identifier = path.name.removesuffix(f'-in-{stack}.skill.md')
            if identifier not in declared:
                errors.append(f'Unmapped stack realization: {path}')
    for v in vps.values():
        if not v['evidence'] or not v['choices'] or not v['question'] or not v['constraint']:
            errors.append(f'{v["id"]}: incomplete choice/evidence')
        if not v['planned']:
            types = re.findall(r'^  - app-type/(.+)$', spec_path(v['id']).read_text(), re.M)
            if types != v['application_types']:
                errors.append(f'{v["id"]}: applicability differs from actual spec tags')
        elif any(stack_path(v['id'], s).exists() for s in STACKS):
            errors.append(f'{v["id"]}: planned status hides a real stack skill')
    realized = set()
    for f in features.values():
        if not isinstance(f['is_common'], bool) or not f['evidence']:
            errors.append(f'{f["id"]}: classification/evidence missing')
        if f['parent'] and f['parent'] not in features:
            errors.append(f'{f["id"]}: unknown feature parent')
        for v in f['realized_by']:
            if v not in vps:
                errors.append(f'{f["id"]}: unknown realization {v}')
            realized.add(v)
    for identifier in features:
        seen = set()
        parent = identifier
        while parent:
            if parent in seen:
                errors.append(f'Feature-parent cycle: {identifier}')
                break
            seen.add(parent)
            parent = features.get(parent, {}).get('parent')
    if realized != set(vps):
        errors.append(f'Unmapped VPs: {set(vps)-realized}')
    graph = defaultdict(list)
    for e in model['dependencies']:
        endpoints = [e['source'], *e['targets']]
        if any(n not in vps and n not in contracts for n in endpoints):
            errors.append(f'Unknown graph endpoint: {e}')
        if e['relation'] not in ('requires', 'requires-any', 'shares-contract', 'unresolved') or not e['targets']:
            errors.append(f'Unknown/empty relation: {e}')
        if e['relation'] == 'requires-any' and len(e['targets']) < 2:
            errors.append(f'Lost OR group: {e}')
        if not e['evidence'] or e['state'] not in ('current', 'planned', 'unresolved'):
            errors.append(f'Missing relation evidence/state: {e}')
        if e['relation'] == 'requires' and e['state'] == 'current' and not e['condition']:
            graph[e['source']].extend(e['targets'])
    def walk(node, visiting, done):
        if node in visiting:
            errors.append(f'Unconditional hard-dependency cycle: {node}')
            return
        if node in done:
            return
        for target in graph[node]:
            walk(target, visiting | {node}, done)
        done.add(node)
    done = set()
    for node in list(graph):
        walk(node, set(), done)
    for stack, paths in model['baseline_paths'].items():
        base = stack_path('base-plateau', stack).parent / 'examples'
        for path in paths:
            if not (base / path).exists():
                errors.append(f'{stack}: baseline path does not exist: {path}')
    for stack, owner, parent, manifest, target in example_lineage():
        if owner not in vps or parent not in vps or not target.is_dir():
            errors.append(f'Invalid example-built-on lineage: {manifest}')
    for owner, _, adr in records():
        registered = 'adr/' + adr.name
        if registered not in owner.read_text():
            errors.append(f'Unregistered active ADR: {adr}')
        if metadata(adr, 'status') == 'superseded':
            errors.append(f'Superseded ADR still in active index: {adr}')
    # Evidence links, including the frozen roadmap snapshot, must have real anchors.
    refs = [r for group in ('features', 'variation_points', 'contracts', 'dependencies') for item in model[group] for r in item['evidence']]
    for ref in set(refs):
        path, _, anchor = ref.partition('#')
        source = DOCS / path
        if not source.is_file():
            errors.append(f'Missing evidence source: {ref}')
            continue
        text = source.read_text()
        if anchor and anchor not in {slug(h) for h in re.findall(r'^#+ (.+)$', text, re.M)}:
            errors.append(f'Missing evidence anchor: {ref}')
    if errors:
        raise SystemExit('\n'.join(errors))


def render(model):
    vps = {v['id']: v for v in model['variation_points']}
    nodes = {**{v['id']: v['title'] for v in vps.values()}, **{c['id']: c['title'] for c in model['contracts']}}
    def vp_link(identifier):
        v = vps[identifier]
        return link(rel(spec_path(identifier)), identifier) if not v['planned'] else f'`{identifier}` (planned)'
    header = '> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](catalog.md#maintenance).\n\n'
    views = {}
    feature_text = '# Feature map\n\n' + header + '''A feature is an application capability. A VP records an architectural choice
that realizes it; one VP may realize several features. Common means required by
the actual startup-only base, not by every deployed web-service shape. Optional
features may become mandatory in a context (for example probes for a long-running
service). This classification documents current contracts, not new product policy.

## Concrete baseline

Without optional VPs the application runs one startup command, reports its result
and exits. It has command/domain code, basic logging, error kinds, the entry runner
and the composition root; no external store, API client or listener is required.
The exact baseline example locations used to check that claim are:

'''
    for stack, paths in model['baseline_paths'].items():
        base = stack_path('base-plateau', stack).parent / 'examples'
        feature_text += f'- **{stack}**: ' + ', '.join(link(rel(base / p), p) for p in paths) + '.\n'
    feature_text += '''
## Capability tree

Every edge is mandatory or optional; selecting a child implies its parent.
The diagram groups areas visually without inventing additional selectable features.
The startup entry is replaced by a selected real entry. HTTP and gRPC can coexist;
the tree introduces no global exclusive choice between transports.

@import "./diagrams/features.mmd" {as="mermaid"}

## Features

'''
    rows = []
    for f in model['features']:
        states = sorted({state(vps[v]) for v in f['realized_by']})
        rows.append([f'`{f["id"]}` — {f["title"]}', f['description'], 'Yes' if f['is_common'] else 'No', ', '.join(f['application_types']), ', '.join(vp_link(v) for v in f['realized_by']), ', '.join(states), evidence(f['evidence'])])
    feature_text += table(['Feature', 'Meaning', 'IsCommon', 'Application types', 'Realizing choice', 'State', 'Evidence'], rows)
    feature_text += '\nStructural client/service foundations are documented in [base capabilities](base-capabilities.md); they are not extra selectable VPs. Gherkin files, sample access middleware and library candidates are not independent catalog features. The [dependency graph](dependencies.md) supplies cross-tree constraints; [roadmap](roadmap.md) is the single status/next-work view.\n'
    views['feature-map.md'] = feature_text
    lines = ['flowchart LR', '    family["Application family"]']
    grouped = defaultdict(list)
    for feature in model['features']:
        grouped[feature['group']].append(feature)
    for number, (group, features) in enumerate(grouped.items()):
        lines.append(f'    subgraph group_{number}["{group}"]')
        for feature in features:
            identifier = 'f_' + feature['id'].replace('-', '_')
            lines.append(f'        {identifier}["{feature["title"]}"]')
        lines.append('    end')
    for feature in model['features']:
        identifier = 'f_' + feature['id'].replace('-', '_')
        parent = 'f_' + feature['parent'].replace('-', '_') if feature['parent'] else 'family'
        relation = 'mandatory' if feature['is_common'] else 'optional'
        lines.append(f'    {parent} -->|"{relation}"| {identifier}')
    views['diagrams/features.mmd'] = '\n'.join(lines) + '\n'
    text = '# Variation-point map\n\n' + header + '''A foundation is mandatory structure, not an optional product choice. Current
specifications define the guarantees; stack links show available realizations.
`planned-*` keys identify proposals whose stable VP names are not selected.
No planned row implies that a skill or executable implementation exists.

'''
    for planned, title in ((False, 'Current contracts'), (True, 'Planned capabilities')):
        text += '## ' + title + '\n\n'
        rows = []
        for v in vps.values():
            if v['planned'] != planned:
                continue
            features = ', '.join(f['id'] for f in model['features'] if v['id'] in f['realized_by'])
            rows.append([vp_link(v['id']), v['kind'], features, v['question'], '; '.join(v['choices']), v['constraint'], ', '.join(v['application_types']), evidence(v['evidence'])])
        text += table(['Choice', 'Kind', 'Features', 'Question', 'Alternatives / presence', 'Constraint', 'Application types', 'Evidence'], rows) + '\n'
    text += 'Realization state and remaining work live in [roadmap](roadmap.md); typed prerequisites and example lineage live in [dependencies](dependencies.md). A skill link alone is not an application prerequisite.\n'
    views['vp-map.md'] = text
    text = '# Roadmap and realization status\n\n' + header + '''This is the current integration catalog, not a claim that all changes are already
published in master. Implemented means a stack skill and its runnable example
exist; it is not a fresh runtime test report or proof of every VP combination.
`—` means no current realization. Existing historical catalogs are not counted.
Execution numbers from the former README were development sequence labels, not
prerequisite edges or a promised schedule.

## Current realization matrix

'''
    rows = []
    for v in vps.values():
        if v['planned']:
            continue
        rows.append([vp_link(v['id']), state(v), *[realization(v['id'], s) for s in STACKS]])
    text += table(['Contract', 'Catalog state', 'Go', '.NET', 'Python'], rows)
    text += '\n## Planned work\n\n'
    text += table(['Choice', 'Scope / retained constraint', 'Next decision', 'Evidence'], [[f'`{v["id"]}` — {v["title"]}', v['constraint'], '; '.join(v['open_questions']), evidence(v['evidence'])] for v in vps.values() if v['planned']])
    text += '\n## Open questions\n\n' + ''.join('- ' + q + '\n' for q in model['questions'])
    for v in vps.values():
        if not v['planned']:
            text += ''.join('- ' + v['id'] + ': ' + q + '\n' for q in v['open_questions'])
    text += '\nImplementation/review tasks stay in the [backlog](../README.md#backlog). Architecture choices and their rejected variants stay in the [decision index](decisions.md).\n'
    views['roadmap.md'] = text
    text = '# Dependencies and example lineage\n\n' + header + '''Arrows point from the dependent capability to its prerequisite/contract. This is
a graph, not a tree: a node can have several parents. `requires-any` is one grouped
OR requirement. Conditional requirements apply only to the stated mode/table;
they are not universal build-order edges. Requiring PostgreSQL for row-version
and requiring row-version for mutable PostgreSQL tables are contextual selection
rules, not a circular implementation order.

| Relation | Meaning |
|---|---|
| requires | prerequisite when the stated condition applies |
| requires-any | at least one target from the same listed group |
| shares-contract | independent capabilities meet through a common interface/schema |
| unresolved | a relation or its composition is not approved yet |
| example-built-on | source lineage of one executable example; never a product prerequisite |

## Current contract graph

@import "./diagrams/dependencies-current.mmd" {as="mermaid"}

## Planned and unresolved graph

Isolated planned nodes have no confirmed prerequisite beyond the family model;
no dependencies are invented to make the drawing connected.

@import "./diagrams/dependencies-planned.mmd" {as="mermaid"}

## Typed relations

'''
    text += table(['From', 'Relation', 'To / any-of group', 'Condition', 'State', 'Meaning / evidence'], [[vp_link(e['source']), e['relation'], ', '.join(vp_link(t) if t in vps else nodes[t] for t in e['targets']), e['condition'] or 'Always for this contract', e['state'], e['note'] + ' ' + evidence(e['evidence'])] for e in model['dependencies']])
    text += '\n## Example-built-on evidence\n\nThese rows are derived from every `attach*.allow` base declaration, including proto-mode examples. They do not add dependencies to the contract graph.\n\n'
    text += table(['Stack', 'Example owner', 'Relation', 'Base example', 'Evidence'], [[s, vp_link(owner), 'example-built-on', link(rel(target), parent + '/' + target.name), link(rel(manifest), manifest.name)] for s, owner, parent, manifest, target in example_lineage()])
    text += '\nIn particular, PostgreSQL examples use HTTP proto mode in Go/Python and CLI in .NET. Retry examples use an HTTP client although the contract also allows gRPC. Shared readiness does not require both DB and health to be selected. HTTP proto mode is explicitly co-hosted with gRPC by its current Scope; shared schema alone does not create that requirement for other HTTP modes.\n'
    views['dependencies.md'] = text
    for planned in (False, True):
        subset = [e for e in model['dependencies'] if (e['state'] != 'current') == planned]
        ids = {n for e in subset for n in [e['source'], *e['targets']]}
        if planned:
            ids |= {v['id'] for v in vps.values() if v['planned']}
        diagram = ['flowchart LR']
        for n in sorted(ids):
            label = n if n in vps else nodes[n]
            diagram.append(f'    {n.replace("-", "_")}["{label}"]')
        for e in subset:
            label = e['relation'] + (' (one group)' if e['relation'] == 'requires-any' else '')
            if e['condition']:
                label += ': ' + e['condition']
            arrow = '-.->' if e['relation'] in ('shares-contract', 'unresolved') else '-->'
            for target in e['targets']:
                diagram.append(f'    {e["source"].replace("-", "_")} {arrow}|"{label}"| {target.replace("-", "_")}')
        views[f'diagrams/dependencies-{"planned" if planned else "current"}.mmd'] = '\n'.join(diagram) + '\n'
    text = '# Architecture decision index\n\n' + header + '''This index discovers every active ADR in current spec/stack skill owners, plus
the shared layer/client contracts and the .NET layer contract. Decisions stay
owned by their skills. Stack-specific choices remain stack-specific. An index
entry means a recorded decision exists, not that an implementation was rerun.

Declared status is shown literally. `not declared` preserves older metadata; it
is not a newly assigned accepted/rejected status. Superseded records are not
active recommendations: reach their history through the replacing ADR.

'''
    groups = defaultdict(list)
    for owner, group, adr in records():
        groups[group].append([link(rel(adr), adr.stem.replace('-', ' ')), link(rel(owner), owner.name.removesuffix('.skill.md')), metadata(adr, 'status') or 'not declared'])
    for group, rows in groups.items():
        text += f'## {group}\n\n' + table(['Record', 'Owner', 'Declared status'], rows) + '\n'
    text += 'The Client/Service boundary is owned by the API DTO, protocol-neutral contract, entity-client/system-service and sibling-boundary ADRs above. API, command and domain implementation rules belong to their layer contracts; no app-service-layer is introduced. .NET external-system service/client project names are local realizations of those boundaries.\n\nOpen queue/cache choices are not accepted ADRs; see [roadmap](roadmap.md#planned-work) and [backlog](../README.md#backlog).\n'
    views['decisions.md'] = text
    return views


def check_links(paths):
    errors = []
    for path in paths:
        text = path.read_text()
        for ref in re.findall(r'\[[^\]]*\]\(([^)]+)\)', text):
            if '://' in ref:
                continue
            name, _, anchor = ref.partition('#')
            target = ROOT / name if name.startswith('library/') else path.parent / name if name else path
            if not target.exists():
                errors.append(f'{path.relative_to(ROOT)}: missing {ref}')
            elif anchor and target.suffix == '.md' and anchor not in {slug(h) for h in re.findall(r'^#+ (.+)$', target.read_text(), re.M)}:
                errors.append(f'{path.relative_to(ROOT)}: missing anchor {ref}')
        for name in re.findall(r'@import "([^"]+)"', text):
            if not (path.parent / name).is_file():
                errors.append(f'{path.relative_to(ROOT)}: missing diagram {name}')
    if errors:
        raise SystemExit('\n'.join(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate views after validating sources')
    args = parser.parse_args()
    model = json.loads(MODEL.read_text())
    validate(model)
    views = render(model)
    for name, content in views.items():
        path = DOCS / name
        if args.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        elif not path.is_file() or path.read_text() != content:
            raise SystemExit(f'Stale view: {path.relative_to(ROOT)}; run {Path(__file__).relative_to(ROOT)} --write')
    check_links([DOCS / name for name in views if name.endswith('.md')] + [DOCS / 'catalog.md', ARCH / 'README.md', *sorted((DOCS / 'layouts').glob('*.md'))])
    print(f'Catalog OK: {len(model["features"])} features, {len(model["variation_points"])} choices, {len(model["dependencies"])} typed relations, {len(example_lineage())} example bases, {len(records())} active ADRs; views fresh and references resolve.')


if __name__ == '__main__':
    main()
