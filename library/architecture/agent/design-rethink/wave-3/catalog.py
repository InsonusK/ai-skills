#!/usr/bin/env python3
"""Render/check catalog views from curated evidence plus current skill/ADR assets."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[5]
DOCS = ROOT / 'library/architecture/docs/service'
ARCH = DOCS.parent.parent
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


def kind_registry():
    return json.loads((DOCS.parent / 'kinds.json').read_text())['kinds']


def implementation_path(area, kind_id='service'):
    kind = next(kind for kind in kind_registry() if kind['id'] == kind_id)
    relative = kind['spec'] if area == 'spec' else kind['stacks'][area]
    return (DOCS.parent / relative).resolve()


def spec_path(identifier):
    return implementation_path('spec') / f'{identifier}.skill/{identifier}.skill.md'


def stack_path(identifier, stack):
    return implementation_path(stack) / f'{identifier}-in-{stack}.skill/{identifier}-in-{stack}.skill.md'


def realization(identifier, stack):
    path = stack_path(identifier, stack)
    if not path.exists():
        return '—'
    return link(rel(path), 'implemented' if (path.parent / 'examples').is_dir() else 'skill only')


def state(vp):
    statuses = [vp['stack_status'][stack] for stack in vp['applicable_stacks']]
    if statuses and all(value == 'implemented' for value in statuses):
        return 'implemented'
    if any(value == 'implemented' for value in statuses):
        return 'partial realization'
    return 'spec only' if vp['spec_status'] == 'implemented' else 'planned'


def vp_status_cell(vp, stack):
    status = vp['stack_status'].get(stack, 'not-applicable')
    labels = {'implemented': 'Implemented', 'planned': 'Planned', 'not-applicable': '—'}
    path = stack_path(vp['id'], stack)
    return link(rel(path), labels[status]) if status == 'implemented' else labels[status]


def feature_status(feature, vps, stack):
    policy = feature['coverage_policy']
    if policy == 'not-mapped':
        return 'Not mapped'
    statuses = [vps[v]['stack_status'].get(stack, 'not-applicable') for v in feature['realized_by']]
    statuses = [s for s in statuses if s != 'not-applicable']
    if not statuses:
        return '—'
    if all(s == 'implemented' for s in statuses) and policy == 'mapped':
        return 'Implemented'
    if any(s == 'implemented' for s in statuses):
        return 'Partial'
    return 'Planned'


def table(headers, rows):
    return '| ' + ' | '.join(headers) + ' |\n|' + '|'.join('---' for _ in headers) + '|\n' + ''.join('| ' + ' | '.join(map(cell, row)) + ' |\n' for row in rows)


def example_lineage():
    rows = []
    for stack in STACKS:
        for manifest in sorted(implementation_path(stack).glob('*.skill/attach*.allow')):
            for line in manifest.read_text().splitlines():
                if not line.startswith('base '):
                    continue
                target = ROOT / line.removeprefix('base ')
                owner = manifest.parent.name.removesuffix(f'-in-{stack}.skill')
                parent = target.parent.name.removesuffix(f'-in-{stack}.skill')
                rows.append((stack, owner, parent, manifest, target))
    return rows


def adr_owners():
    owners = [(p, 'Shared specifications') for p in sorted(implementation_path('spec').glob('*/*.skill.md'))]
    for stack in STACKS:
        owners += [(p, f'{stack} realizations') for p in sorted(implementation_path(stack).glob('*/*.skill.md'))]
    for name in ('api-client', 'app-layers', 'app-api-layer', 'app-command-layer'):
        owners.append((ROOT / f'library/develop/core/{name}.skill/{name}.skill.md', 'Shared layer/client contracts'))
    owners.append((ROOT / 'library/develop/dotnet/app-layers-in-dotnet.skill/app-layers-in-dotnet.skill.md', '.NET layer contract'))
    owners.append((ROOT / 'library/common-workflow/architecture/design/plateau-map/feature-map-create.skill/feature-map-create.skill.md', 'Feature-model authoring'))
    owners.extend((path, 'Architecture authoring contracts') for path in sorted((ARCH/'authoring').glob('*/*.skill.md')))
    return owners


def records():
    return [(owner, group, adr) for owner, group in adr_owners() for adr in sorted((owner.parent / 'adr').glob('*.md'))]


def feature_relation_label(relation):
    return relation['kind'] + (f" ({relation['group']})" if relation['group'] else '')


def validate_features(model):
    """Keep the approved reference taxonomy and typed relations, regardless of VP coverage."""
    errors = []
    reference = model['feature_reference']
    features = {f['id']: f for f in model['features']}
    root = reference['root']
    aliases = reference['aliases']
    diagram = (DOCS / reference['diagram']).read_text()
    if root in features:
        errors.append('Feature root must not be a feature row')
    nodes = set(re.findall(r'^\s*(?:subgraph\s+)?(\w+)\[', diagram, re.M))
    # Normalize source node aliases to stable feature names.
    required_edges = set()
    for line in diagram.splitlines():
        match = re.match(r'\s*(\w+)\s+-->\|([^|]+)\|\s*(\w+)', line)
        if not match:
            match = re.match(r'\s*(\w+)\s+-\. "([^"]+)" \.->\s*(\w+)', line)
        if match:
            source, label, target = match.groups()
            nodes.update((source, target))
            required_edges.add((aliases.get(source, source), label.strip('"'), aliases.get(target, target)))
    ignored = {'Common', 'CommonRow1', 'Svc'}
    expected_nodes = {aliases.get(n, n) for n in nodes - ignored}
    if not expected_nodes <= set(features):
        errors.append(f'Reference features missing: {expected_nodes-set(features)}')
    common_block = diagram.split('    style CommonRow1', 1)[0]
    common = {aliases.get(n, n) for n in re.findall(r'^\s*(?:subgraph\s+)?(\w+)\[', common_block, re.M) if n not in ignored}
    for identifier in common:
        if identifier not in features or not features[identifier]['is_common']:
            errors.append(f'Reference Common feature lost: {identifier}')
    actual = set()
    parents = defaultdict(list)
    groups = defaultdict(set)
    for relation in model['feature_relations']:
        if relation['source'] not in features and relation['source'] != root or relation['target'] not in features:
            errors.append(f'Unknown feature relation endpoint: {relation}')
        if relation['kind'] not in ('Mandatory','Optional','At least one','Alternative','Requires'):
            errors.append(f'Unknown feature relation type: {relation}')
        if relation['kind'] in ('At least one','Alternative') and not relation['group']:
            errors.append(f'Feature choice group is unnamed: {relation}')
        if relation['group']:
            groups[(relation['source'], relation['kind'], relation['group'])].add(relation['target'])
        actual.add((relation['source'], feature_relation_label(relation), relation['target']))
        if relation['kind'] != 'Requires':
            parents[relation['target']].append(relation['source'])
    if not required_edges <= actual:
        errors.append(f'Reference feature relations lost or regrouped: {required_edges-actual}')
    for group, members in groups.items():
        if len(members) < 2:
            errors.append(f'Feature choice/OR group lost a member: {group}')
    for feature in features.values():
        expected_parent = feature['parent'] or root
        if parents[feature['id']] != [expected_parent]:
            errors.append(f'Feature needs one consistent decomposition parent: {feature["id"]}')
    for child in ('DomainLogic','AppLogging','TestConformance'):
        matches = [e for e in model['feature_relations'] if e['source']==root and e['target']==child]
        if len(matches)!=1 or matches[0]['kind']!='Mandatory' or matches[0]['group']:
            errors.append(f'Common root bundle lost or contradictory: {child}')
    # Common's TestConformance is bundled, not an optional subset of test tools.
    for child in ('CucumberTest','CodeCoverageTest','MutationTest','TestReports'):
        if ('TestConformance','Mandatory',child) not in actual:
            errors.append(f'TestConformance bundle lost: {child}')
    for feature in features.values():
        if not feature.get('coverage'):
            errors.append(f'Missing independent coverage statement: {feature["id"]}')
    if errors:
        raise SystemExit('\n'.join(errors))


def validate_kinds(registry=None):
    registry = kind_registry() if registry is None else registry
    errors = []
    identifiers = [kind['id'] for kind in registry]
    if not registry or len(identifiers) != len(set(identifiers)):
        errors.append('Kind registry is empty or contains duplicate IDs')
    for kind in registry:
        if not re.fullmatch(r'[a-z][a-z0-9-]*',kind['id']):
            errors.append(f'Invalid kind identifier: {kind["id"]}')
        page = DOCS.parent / kind['docs']
        if not page.is_file() or page.parent.name != kind['id']:
            errors.append(f'{kind["id"]}: missing/misplaced kind documentation')
        if not (DOCS.parent / kind['spec']).is_dir():
            errors.append(f'{kind["id"]}: spec location does not exist')
        if len(registry) > 1:
            expected = ARCH / 'implementation' / kind['id']
            if (DOCS.parent / kind['spec']).resolve() != (expected / 'spec').resolve():
                errors.append(f'{kind["id"]}: second-kind transition requires implementation/{kind["id"]}/spec')
            for stack,path in kind['stacks'].items():
                if (DOCS.parent / path).resolve() != (expected / stack).resolve():
                    errors.append(f'{kind["id"]}: second-kind transition requires implementation/{kind["id"]}/{stack}')
        for stack,path in kind['stacks'].items():
            if not (DOCS.parent / path).is_dir():
                errors.append(f'{kind["id"]}: stack location does not exist: {stack}')
    if 'service' not in identifiers:
        errors.append('Existing Service kind is not registered')
    if errors:
        raise SystemExit('\n'.join(errors))


def validate(model):
    errors = []
    validate_features(model)
    validate_kinds()
    if model['kind'] != DOCS.name:
        raise SystemExit('Model kind does not match its documentation directory')
    vps = {v['id']: v for v in model['variation_points']}
    features = {f['id']: f for f in model['features']}
    contracts = {c['id']: c for c in model['contracts']}
    for kind, rows in (('VP', model['variation_points']), ('feature', model['features']), ('contract', model['contracts'])):
        if len(rows) != len({r['id'] for r in rows}):
            errors.append(f'Duplicate {kind} ID')
    if set(vps) & set(contracts):
        errors.append('VP and contract graph IDs overlap')
    actual = {p.name.removesuffix('.skill.md') for p in implementation_path('spec').glob('*/*.skill.md')}
    declared = {v['id'] for v in vps.values() if not v['planned']}
    if actual != declared:
        errors.append(f'Spec coverage differs: missing {actual-declared}; invented {declared-actual}')
    for stack in STACKS:
        for path in implementation_path(stack).glob('*/*.skill.md'):
            identifier = path.name.removesuffix(f'-in-{stack}.skill.md')
            if identifier not in declared:
                errors.append(f'Unmapped stack realization: {path}')
    for v in vps.values():
        if not v['evidence'] or not v['choices'] or not v['question'] or not v['constraint']:
            errors.append(f'{v["id"]}: incomplete choice/evidence')
        if v['spec_status'] not in ('planned', 'implemented') or not v['status_evidence']:
            errors.append(f'{v["id"]}: missing explicit spec status/evidence')
        if v['spec_status']=='implemented' and not spec_path(v['id']).is_file():
            errors.append(f'{v["id"]}: claimed spec implementation is absent')
        if set(v['applicable_stacks']) - set(STACKS):
            errors.append(f'{v["id"]}: unknown applicable stack')
        for stack in STACKS:
            status = v['stack_status'].get(stack)
            if status not in ('planned','implemented','not-applicable'):
                errors.append(f'{v["id"]}: invalid explicit stack status {stack}')
            if (stack in v['applicable_stacks']) == (status == 'not-applicable'):
                errors.append(f'{v["id"]}: applicability/status disagree for {stack}')
            if status == 'implemented' and not (stack_path(v['id'],stack).is_file() and (stack_path(v['id'],stack).parent/'examples').is_dir()):
                errors.append(f'{v["id"]}: claimed implementation assets absent for {stack}')
        if not v['planned']:
            types = re.findall(r'^  - app-type/(.+)$', spec_path(v['id']).read_text(), re.M)
            if types != v['application_types']:
                errors.append(f'{v["id"]}: applicability differs from actual spec tags')
        elif any(stack_path(v['id'], s).exists() for s in STACKS):
            errors.append(f'{v["id"]}: planned status hides a real stack skill')
    realized = set()
    for f in features.values():
        if f['coverage_policy'] not in ('mapped','partial','not-mapped'):
            errors.append(f'{f["id"]}: invalid coverage policy')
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
    refs = [r for group in ('features', 'feature_relations', 'variation_points', 'contracts', 'dependencies') for item in model[group] for r in item['evidence']]
    refs += [ref for v in model['variation_points'] for ref in v['status_evidence']]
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
    header = '> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](README.md#maintenance).\n\n'
    views = {}
    # Preserve the canonical Common bundle/layout; derive every extra edge from data.
    reference = (DOCS / model['feature_reference']['diagram']).read_text()
    diagram = reference.replace('{Service / Application}', model['feature_reference']['root_label']).rstrip() + '\n'
    aliases = model['feature_reference']['aliases']
    reverse = {value: key for key, value in aliases.items()}
    reverse.update(Service='Common', DomainLogic='DL', AppLogging='LOG', TestConformance='TC',
                   CucumberTest='CUC', CodeCoverageTest='COV', MutationTest='MUT', TestReports='REP',
                   Inbound='In', Outbound='Out')
    reference_edges = set()
    for line in reference.splitlines():
        match = re.match(r'\s*(\w+)\s+-->\|([^|]+)\|\s*(\w+)', line)
        if not match:
            match = re.match(r'\s*(\w+)\s+-\. "([^"]+)" \.->\s*(\w+)', line)
        if match:
            source, label, target = match.groups()
            reference_edges.add((aliases.get(source, source), label.strip('"'), aliases.get(target, target)))
    diagram += '\n    %% Catalog-specific capability extensions\n'
    for feature in model['features']:
        if feature['group'] == 'Catalog extension':
            diagram += f'    {feature["id"]}["{feature["title"]}"]\n'
    for relation in model['feature_relations']:
        source, target = relation['source'], relation['target']
        label = feature_relation_label(relation)
        if (source, label, target) in reference_edges:
            continue
        if relation['kind'] == 'Mandatory' and next(f for f in model['features'] if f['id']==target)['is_common']:
            continue  # The canonical nested Common/TestConformance bundle shows it.
        source, target = reverse.get(source, source), reverse.get(target, target)
        if relation['kind'] == 'Requires':
            diagram += f'    {source} -. "{label}" .-> {target}\n'
        else:
            diagram += f'    {source} -->|"{label}"| {target}\n'
    views['diagrams/features.mmd'] = diagram
    text = '# VP dependencies and example lineage\n\n' + header + '''Arrows point from the dependent capability to its prerequisite/contract. This is a graph, not a tree: a node can have several parents. `requires-any` is one grouped OR requirement. Conditional requirements apply only to the stated mode/table; they are not universal build-order edges. Requiring PostgreSQL for row-version and requiring row-version for mutable PostgreSQL tables are contextual selection rules, not a circular implementation order.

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

Isolated planned nodes have no confirmed prerequisite beyond the family model; no dependencies are invented to make the drawing connected.

@import "./diagrams/dependencies-planned.mmd" {as="mermaid"}

## Typed relations

'''
    text += table(['From', 'Relation', 'To / any-of group', 'Condition', 'State', 'Meaning / evidence'], [[vp_link(e['source']), e['relation'], ', '.join(vp_link(t) if t in vps else nodes[t] for t in e['targets']), e['condition'] or 'Always for this contract', e['state'], e['note'] + ' ' + evidence(e['evidence'])] for e in model['dependencies']])
    text += '\n## Example-built-on evidence\n\nThese rows are derived from every `attach*.allow` base declaration, including proto-mode examples. They do not add dependencies to the contract graph.\n\n'
    text += table(['Stack', 'Example owner', 'Relation', 'Base example', 'Evidence'], [[s, vp_link(owner), 'example-built-on', link(rel(target), parent + '/' + target.name), link(rel(manifest), manifest.name)] for s, owner, parent, manifest, target in example_lineage()])
    text += '\nIn particular, PostgreSQL examples use HTTP proto mode in Go/Python and CLI in .NET. Retry examples use an HTTP client although the contract also allows gRPC. Shared readiness does not require both DB and health to be selected. HTTP proto mode is explicitly co-hosted with gRPC by its current Scope; shared schema alone does not create that requirement for other HTTP modes.\n'
    views['vp-dependencies.md'] = text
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
    text = '# Architecture decision index\n\n' + header + '''This index discovers every active ADR in current spec/stack skill owners, plus the shared layer/client contracts, .NET layer contract and feature-reference owner. Decisions stay owned by their skills. Stack-specific choices remain stack-specific. An index entry means a recorded decision exists, not that an implementation was rerun.

Declared status is shown literally. `not declared` preserves older metadata; it is not a newly assigned accepted/rejected status. Superseded records are not active recommendations: reach their history through the replacing ADR.

'''
    groups = defaultdict(list)
    for owner, group, adr in records():
        groups[group].append([link(rel(adr), adr.stem.replace('-', ' ')), link(rel(owner), owner.name.removesuffix('.skill.md')), metadata(adr, 'status') or 'not declared'])
    for group, rows in groups.items():
        text += f'## {group}\n\n' + table(['Record', 'Owner', 'Declared status'], rows) + '\n'
    text += 'The Client/Service boundary is owned by the API DTO, protocol-neutral contract, entity-client/system-service and sibling-boundary ADRs above. API, command and domain implementation rules belong to their layer contracts; no app-service-layer is introduced. .NET external-system service/client project names are local realizations of those boundaries.\n\nOpen queue/cache choices are not accepted ADRs; see [roadmap](vp-map.md#planned-work) and [backlog](backlog/README.md#queue).\n'
    views['decisions.md'] = text
    feature = '# Service / Application feature map\n\n' + header + """This is the intended Service/Application capability model. Common includes DomainLogic, AppLogging and the bundled TestConformance contract. The hierarchy comes from the established Service reference, with CLI added as an input interface; it is not derived from the list of implemented VPs.

## Features and dependencies

@import "./diagrams/features.mmd" {as="mermaid"}

Persistent/Cache are selectable storage kinds; engine choices are alternatives. Criticality is per task type. Inbox requires TaskBox; Outbox requires TaskBox and an outbound protocol adapter. NonCritical may use Cache or Persistent; Critical requires Persistent. CLI normally executes an action and exits; it may enqueue work for a separately running worker. Interface choice does not prescribe one process for every capability. Health and ExternalDataCache are catalog extensions; Cache storage and caching external API results remain distinct concepts.

## Reading implementation status

Implemented/Partial/Planned describe coverage of the intended capability across this catalog's variants and policies, not whether one valid application can run. Not mapped means a capability has no established catalog VP delivery; it remains in the family. Common TestConformance is still required even where coverage, mutation and report delivery have not been established. Optional refinements may map to the same feature as a foundation. See [VP-map](vp-map.md) for the exact spec/language states and source contracts.

"""
    feature += 'Source hierarchy: '+link(model['feature_reference']['path'],'Service feature reference')+'.\n\n'
    for common,title in ((True,'Common'),(False,'Variable capabilities')):
        feature += '## '+title+'\n\n'
        feature += table(['Feature','Provides','VP / refinement','Go','.NET','Python'], [[
            f'`{f["id"]}`',f['description'],', '.join(vp_link(v) for v in f['realized_by']) or 'Not mapped',
            *[feature_status(f,vps,stack) for stack in STACKS]] for f in model['features'] if f['is_common']==common])+'\n'
    feature += """## Coverage boundaries

- The full TestConformance pipeline is an explicit delivery gap; sample BDD files alone do not prove coverage, mutation or report delivery.
- Storage currently has PostgreSQL plus planned SQLite; Redis/InMemory cache-store VP mappings are not established. An in-memory test fake is not a cache contract.
- PostgreSQL policies for transactions, row versions, identity and timestamps are refinements, not alternative engines; SQLite compatibility is not assumed.
- Broker adapters, TaskBox, Inbox, Outbox and metrics remain planned. The Outbox guarantee depends on sharing the guarded write's store.
- ExternalDataCache composition remains unresolved under the prohibition on service-to-service calls.

The [source model](catalog.json) retains detailed evidence and coverage notes. The [backlog queue](backlog/README.md#queue) records remaining work and its order.
"""
    views['feature-map.md'] = feature
    vp_text = '# Service / Application VP map\n\n' + header + """A VP records an architectural choice and its guarantees. Foundations describe mandatory composition structure. Planned keys are not fabricated implementation links. Applicability is declared separately from readiness: a planned language realization is still applicable. Spec and per-stack status are explicit reviewed records inherited from the catalog baseline; file existence only validates their references and never marks a new implementation complete automatically.

## Status

"""
    vp_text += table(['VP','Features / refinements','Applicable stacks','Spec','Go','.NET','Python'], [[
        vp_link(v['id']),', '.join(f['id'] for f in model['features'] if v['id'] in f['realized_by']),
        ', '.join(v['applicable_stacks']),link(rel(spec_path(v['id'])),'Implemented') if v['spec_status']=='implemented' else 'Planned',
        *[vp_status_cell(v,stack) for stack in STACKS]] for v in vps.values()])
    vp_text += '\n## Choice contracts\n\n'
    vp_text += table(['VP','Question / choices','Constraint'], [[vp_link(v['id']),v['question']+' '+ '; '.join(v['choices']),v['constraint']] for v in vps.values()])
    vp_text += '\n## Planned work\n\n'
    owners = json.loads((DOCS / 'backlog/planned-deliveries.json').read_text())['delivery_intents']
    vp_text += ''.join('- '+link('backlog/'+owners[v['id']], v['id'])+': '+ '; '.join(v['open_questions'])+'\n' for v in vps.values() if v['planned'])
    vp_text += '\n'+link('backlog/'+owners['vp-external-id'], 'External-ID stack delivery')+' owns the spec-only realization gap. '+link('backlog/planned-deliveries.json', 'Delivery ownership and gap dispositions')+' preserves Common/test/cache task context without duplicating readiness.\n'
    vp_text += '\n## Open questions\n\n'+''.join('- '+q+'\n' for q in model['questions'])
    vp_text += ''.join('- '+v['id']+': '+q+'\n' for v in vps.values() if not v['planned'] for q in v['open_questions'])
    vp_text += '\nRead [feature-map](feature-map.md) for capability meaning/dependencies, [dependency detail](vp-dependencies.md) for typed VP constraints/example lineage, and [backlog](backlog/README.md#queue) for execution order and task context.\n'
    views['vp-map.md'] = vp_text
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
    check_links([DOCS / name for name in views if name.endswith('.md')] + [DOCS / 'README.md', DOCS.parent / 'README.md', ARCH / 'README.md', *sorted((DOCS / 'layouts').glob('*.md'))])
    print(f'Catalog OK: {len(model["features"])} features, {len(model["variation_points"])} choices, {len(model["dependencies"])} typed relations, {len(example_lineage())} example bases, {len(records())} active ADRs; views fresh and references resolve.')


if __name__ == '__main__':
    main()
