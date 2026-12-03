#!/usr/bin/env python3
"""Inventory legacy architecture assets and tracked consumers; never move or delete them."""
from pathlib import Path
from collections import Counter, defaultdict
from urllib.parse import unquote, urlsplit
import argparse
import hashlib
import json
import posixpath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
EXCLUDE = HERE.relative_to(ROOT).as_posix() + '/'
SUMMARY = ROOT / 'library/architecture/docs/legacy-architecture.md'
DEVELOP = 'library/common-workflow/develop'
PLAN = HERE / 'development-map.json'
ROLES = {'retained-reference', 'procedure-to-migrate', 'implementation-to-replace', 'implementation-to-retire', 'history-to-preserve'}
CLASS_ORDER = ['history-to-preserve', 'implementation-to-replace', 'procedure-to-migrate', 'retained-reference', 'implementation-to-retire']
RETIRED_BACKEND_ROOTS = ('library/go/architecture', 'library/dotnet/architecture', 'library/python/architecture')


def tracked():
    return subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')[:-1]


def legacy_root(path):
    if path.startswith(DEVELOP + '/'):
        return DEVELOP
    parts = Path(path).parts
    return '/'.join(parts[:3]) if len(parts) > 3 and parts[0] == 'library' and parts[2] == 'architecture' else None


def candidate(name):
    # Registry paths changed since the paused audit: implementations are per-kind.
    bases = [ROOT / 'library/develop']
    docs = ROOT / 'library/architecture/docs'
    for kind in json.loads((docs / 'kinds.json').read_text())['kinds']:
        bases.extend((docs / value).resolve() for value in [kind['spec'], *kind['stacks'].values()])
    matches = set()
    for base in bases:
        directories = [base, *(p for p in base.iterdir() if p.is_dir())]
        for directory in directories:
            for stem in (name, f'{name}-in-{directory.name}'):
                path = directory / f'{stem}.skill' / f'{stem}.skill.md'
                if path.is_file():
                    matches.add(path)
    return [p.relative_to(ROOT).as_posix() for p in sorted(matches)]


def classify(path, name=None):
    """A disposition is a review proposal, never proof of behavioral equivalence."""
    root = legacy_root(path)
    if root == DEVELOP:
        if name is None:
            raise ValueError('Development support must be classified through its skill owner')
        entry = json.loads(PLAN.read_text())['skills'][name]
        return dict(classification=entry['classification'], action=entry['action'],
                    destination_proposal=entry['destination'], reason=entry['reason'],
                    replacement_candidates=entry['existing_targets'], gaps=entry['gates'])
    stack = root.split('/')[1]
    if root in RETIRED_BACKEND_ROOTS:
        return dict(classification='implementation-to-retire', action='remove-unsupported-backend-catalog',
                    destination_proposal='Remove this old backend implementation and its owned examples/templates/tests/tooling; the supported implementation authority is library/architecture/implementation.',
                    reason='The owner discontinued the old Go/.NET/Python implementations. Retirement is intentional even where no equivalent current VP is delivered; no legacy maintenance track is authorized.',
                    replacement_candidates=[], gaps=['Repair or extract dependencies of the current catalog and other supported sources before the affected deletion slice.', 'References between retiring backend assets disappear with their source bundles and do not require migration or compatibility maintenance.', 'Remove obsolete sync/validation selections and use bounded deletion manifests; do not build, relocate tests or prove feature equivalence for unsupported deliveries.'])
    if '/agent/' in path or '/adr/superseded/' in path:
        return dict(classification='history-to-preserve', action='preserve-with-owner',
                    destination_proposal='Preserve only required current/supported provenance; obsolete execution evidence can remain in Git or a minimal closure record.',
                    reason='History does not require a live unsupported backend copy; inspect actual surviving current/supported uses before extraction or cleanup.',
                    replacement_candidates=[], gaps=['Separate surviving contract validation from obsolete backend tooling; do not retain retired bundles merely for history.'])
    if stack in ('angular', 'ansible'):
        return dict(classification='retained-reference', action='retain-active-contract',
                    destination_proposal='Unchanged until family/contract ownership is decided; no Service destination assumed.',
                    reason='Current service-only catalog has no equivalent Angular family or Ansible role contract.',
                    replacement_candidates=[], gaps=['Family boundary and destination not admitted.', 'No equivalent delivered realization.', 'Published-path compatibility policy unresolved.'])
    if stack == 'common-workflow':
        if '/design/' in path:
            if '/feature-map-create.skill/templates/web-service-common-features/' in path:
                return dict(classification='retained-reference', action='retain-reviewed-feature-reference',
                            destination_proposal='Preserve this reviewed reference bundle under an explicit surviving owner independently of the old feature-map procedure.',
                            reason='The reviewed Service feature model and catalog generator consume this canonical reference.',
                            replacement_candidates=[], gaps=['Relocate only with owner, references and semantic preservation checks.'])
            return dict(classification='procedure-to-migrate', action='review-authoring-semantics-before-disposition',
                        destination_proposal='Stage 2a must choose merge into a current owner, rewrite a missing responsibility, retire obsolete instructions, or retain a justified contract; no automatic relocation or identity preservation.',
                        reason='The old Solution/Plateau authoring approach is obsolete for current Service work; live consumers require a migration plan, not preservation of the whole old pipeline.',
                        replacement_candidates=[], gaps=['Compare each old skill and rule with current kind/feature-map/VP-map/VP-delivery and design owners.', 'Agree an explicit per-skill disposition, destination or genuine replacement gap before stage 2b.', 'Assign owned references, templates, glossary and ADR provenance separately from the obsolete procedure.', 'Migrate required consumers and settle published-path compatibility before deletion.', 'Preserve the canonical Service feature reference and already reconciled vp-diagrams contract where still applicable.'])
        if '/workflow-consistency-design.skill/' in path:
            return dict(classification='procedure-to-migrate', action='propose-foundational-contract-relocation',
                        destination_proposal='library/develop/core/workflow-consistency-design.skill/workflow-consistency-design.skill.md',
                        reason='Cross-store consistency design remains required by current command and unit-of-work contracts.',
                        replacement_candidates=[], gaps=['Owner review of proposed application-development home; preserve cross-system guarantees.', 'Repair existing current/legacy consumers and published selections.'])
        if '/solution-integration-client-layering.skill/' in path:
            return dict(classification='implementation-to-replace', action='adapt-consumers-before-retirement',
                        destination_proposal='Use api-client and the matching stack VP only after consumer adaptation; preserve owning decision history.',
                        reason='Legacy Integration/Client naming assigns responsibilities differently from current Client/Service.',
                        replacement_candidates=candidate('api-client'), gaps=['Not a literal rename: adapt callers, model mapping and ownership.', 'Coordinate legacy-client-skills and develop-guidance-migration cards.', 'Repair only surviving current/supported contracts; retiring backend consumers are removed, not migrated or compared for equivalence.'])
        return dict(classification='implementation-to-replace', action='extract-current-context-or-retire-pointer',
                    destination_proposal='Extract a specifically needed current requirement/decision under its current owner, or remove the old pointer with backend-only consumers.',
                    reason='A planned new TaskBox delivery is not a reason to maintain an old backend implementation/pointer. External repositories are outside this deletion scope.',
                    replacement_candidates=[], gaps=['Identify any actual surviving current/supported requirement; absence of a new delivered VP is not a retirement blocker.', 'Remove retiring backend consumers with their trees; do not publish or implement a replacement merely to justify deletion.'])
    if stack not in ('go', 'dotnet', 'python'):
        raise ValueError('No reviewed disposition policy for legacy root: '+root)
    candidates = []
    if name:
        mappings = {
            'solution-go-repository-structure': ['base-plateau'],
            'solution-sln-structure': ['base-plateau'],
            'solution-go-app-logging': ['vp-logging'], 'solution-app-logging': ['vp-logging'],
            'solution-go-http-api': ['vp-http-api'], 'solution-http-api-publication': ['vp-http-api'],
            'solution-grpc-api': ['vp-grpc-api'], 'solution-grpc-integration': ['vp-grpc-api'],
            'solution-external-integration': ['vp-grpc-client'], 'solution-grpc-client': ['vp-grpc-client'],
            'solution-http-api-client': ['vp-http-client'],
            'solution-persistent-db': ['vp-postgres'],
            'solution-unit-of-work': ['vp-unit-of-work'],
            'solution-entity-concurrency-change': ['vp-row-version'],
            'solution-external-created-entity': ['vp-external-id'],
            'solution-default-cli': ['vp-cli-api'],
            'solution-cli-packaging': ['base-plateau', 'vp-cli-api'],
        }
        for target in mappings.get(name, []):
            for file in candidate(target):
                if '/spec/' in file or f'/{stack}/' in file:
                    candidates.append(file)
    return dict(classification='implementation-to-replace', action='compare-guarantees-before-replacement',
                destination_proposal='Current Service delivery only after an explicit guarantee/consumer migration; otherwise retain the active legacy bundle.',
                reason='Overlapping backend/CLI behavior does not prove equivalence of architecture, packaging or delivery guarantees.',
                replacement_candidates=candidates,
                gaps=['No per-consumer compatibility/conformance proof recorded.', 'Planned/missing capabilities and deliberate architecture changes must be resolved.', 'External published-path compatibility is unknown.'])


def source_role(path):
    if path.endswith(('ai-skills.yaml', 'ai-skills.yml')):
        return 'sync-selection'
    if path.startswith('.validation/') or '/adr/superseded/' in path or '/agent/' in path or '/test/' in path:
        return 'history-or-audit-tooling'
    if '/adr/' in path:
        return 'active-decision'
    if path.endswith('.skill.md'):
        return 'skill-contract'
    if '/examples/' in path or '/templates/' in path:
        return 'example-or-template'
    return 'source-or-documentation'


def build():
    paths = tracked()
    legacy = sorted(p for p in paths if legacy_root(p))
    roots = sorted({legacy_root(p) for p in legacy})
    development = json.loads(PLAN.read_text())['skills']
    actual_development = {Path(p).name.removesuffix('.skill.md') for p in legacy if p.startswith(DEVELOP + '/') and p.endswith('.skill.md')}
    if set(development) != actual_development:
        raise ValueError('Development mapping does not cover exactly the source skills')
    mains = [p for p in legacy if p.endswith('.skill.md')]
    directory_owners = sorted((str(Path(p).parent) + '/', p) for p in mains if Path(p).parent.name.endswith('.skill'))
    directory_owners.sort(key=lambda x: len(x[0]), reverse=True)
    owned = {}
    units = {}
    for path in legacy:
        if path in mains:
            owner = path
        else:
            owner = next((main for prefix, main in directory_owners if path.startswith(prefix)), None)
            if owner is None:
                owner = 'bundle:' + str(Path(path).parent)
        owned[path] = owner
        if owner not in units:
            source = path if owner.startswith('bundle:') else owner
            name = None if owner.startswith('bundle:') else Path(owner).name.removesuffix('.skill.md')
            units[owner] = dict(id=owner, root=legacy_root(path), kind='support-bundle' if name is None else 'skill',
                                **classify(source, name), retirement_ready=False)
    files = []
    for path in legacy:
        files.append(dict(path=path, owner=owned[path], sha256=hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),
                          classification=classify(path).get('classification') if legacy_root(path) != DEVELOP and ('/agent/' in path or '/adr/superseded/' in path or '/feature-map-create.skill/templates/web-service-common-features/' in path) else units[owned[path]]['classification']))
    known = set(paths)
    legacy_directories = {parent.as_posix() for path in legacy for parent in Path(path).parents if parent.as_posix() != '.'}
    names = defaultdict(list)
    alias_files = mains + [path for path in legacy if '/adr/' in path and path.endswith('.md')]
    for main in alias_files:
        aliases = {Path(main).name.removesuffix('.skill.md') if main.endswith('.skill.md') else Path(main).stem}
        header = (ROOT/main).read_text().split('---',2)
        match = re.search(r'^name:\s*(.+)$', header[1] if len(header)>2 else '', re.M)
        if match:
            aliases.add(match.group(1).strip().strip("\"'"))
        for alias in aliases:
            names[alias].append(main)
    name_prefixes = sorted({n.split('-', 1)[0] for n in names})
    name_pattern = re.compile(r'(?<![\w-])(?:' + '|'.join(re.escape(n) for n in name_prefixes) + r')-[A-Za-z0-9-]+')
    incoming = set()
    root_pattern = '|'.join(re.escape(r) for r in roots)
    raw_pattern = re.compile(r'(?:' + root_pattern + r')(?:/[^\s\x00\x22\x27<>`|\]\[()]+)?')

    def reference(source, line, ref, kind):
        ref = ref.strip().strip('<>')
        if not ref or ref.startswith('#'):
            return
        try:
            url = urlsplit(ref)
        except ValueError:
            return
        if url.scheme or url.netloc:
            return
        raw = unquote(url.path)
        target = posixpath.normpath(raw if raw.startswith('library/') else posixpath.join(posixpath.dirname(source), raw))
        options = [target, target+'.md', target+'.skill.md']
        target = next((p for p in options if p in known), target)
        matched = target in owned or target.rstrip('/') in legacy_directories
        if not matched:
            return
        incoming.add((target, source, line, kind, source_role(source)))

    for source in paths:
        if source.startswith((EXCLUDE, '.agents/', '.claude/', '.ai-worktree/')) or source == SUMMARY.relative_to(ROOT).as_posix():
            continue
        data = (ROOT/source).read_bytes()
        if b'\0' in data:
            continue
        for number, line in enumerate(data.decode('utf-8', errors='replace').splitlines(), 1):
            for ref in re.findall(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]', line):
                reference(source, number, ref.split('#', 1)[0], 'wiki-link')
            for ref in re.findall(r'(?<!!)\[[^\]\n]*\]\(([^)]+)\)', line):
                reference(source, number, ref.split(' "', 1)[0], 'markdown-link')
            for ref in re.findall(r'@import\s+[\x22\x27]([^\x22\x27]+)', line):
                reference(source, number, ref, 'import')
            for match in raw_pattern.finditer(line):
                raw = match.group().rstrip('.,:;')
                reference(source, number, raw, 'path-selection' if source_role(source)=='sync-selection' else 'path-mention')
            # JSON source models also carry file-relative paths without Markdown links.
            if source.endswith('.json'):
                for token in re.findall(r'"(?:\\.|[^"\\])*"', line):
                    ref = json.loads(token)
                    if '/' in ref:
                        reference(source, number, ref, 'json-path')
            # Directory source selections also load descendants even without an architecture literal.
            if source_role(source)=='sync-selection':
                match = re.match(r'''\s*-\s+(?:"(library/[\w/-]+)"|'(library/[\w/-]+)'|(library/[\w/-]+))\s*(?:#.*)?$''', line)
                if match:
                    selection = next(group for group in match.groups() if group is not None).rstrip('/')
                    for root in roots:
                        if root == selection or root.startswith(selection+'/'):
                            incoming.add((root, source, number, 'source-selection', source_role(source)))
            for match in name_pattern.finditer(line):
                for target in names.get(match.group(), []):
                    if owned.get(source) == owned.get(target):
                        continue
                    incoming.add((target, source, number, 'name-mention', source_role(source)))
    edges = defaultdict(set)
    for t,s,n,k,r in incoming:
        edges[(t,s,n,r)].add(k)
    references = [dict(target=t, source=s, line=n, relations=sorted(kinds), source_role=r) for (t,s,n,r),kinds in sorted(edges.items())]
    counts = Counter(f['owner'] for f in files)
    target_owners = {}
    for target in {r['target'] for r in references}:
        target_owners[target] = {owned[target]} if target in owned else {owner for path,owner in owned.items() if path.startswith(target.rstrip('/')+'/')}
    unit_refs = defaultdict(list)
    for ref in references:
        for owner in target_owners[ref['target']]:
            unit_refs[owner].append(ref)
    for unit in units.values():
        unit['owned_file_count'] = counts[unit['id']]
        applicable = unit_refs[unit['id']]
        unit['incoming_reference_count'] = len(applicable)
        unit['consumers'] = sorted({r['source'] for r in applicable if owned.get(r['source']) != unit['id']})
    return dict(scope='Tracked local assets/consumers only; remote master content and external selections are unknown, not presumed absent.',
                classifications=CLASS_ORDER, roots=roots, units=sorted(units.values(), key=lambda x:x['id']), files=files, references=references)


def validate(model):
    expected = {p for p in tracked() if legacy_root(p)}
    actual = [f['path'] for f in model['files']]
    if set(actual) != expected or len(actual) != len(set(actual)):
        raise ValueError('Legacy asset coverage mismatch or duplicate ownership')
    units = {u['id']:u for u in model['units']}
    for file in model['files']:
        if file['owner'] not in units or file['classification'] not in ROLES:
            raise ValueError(f'Unowned/unclassified asset: {file["path"]}')
    for unit in units.values():
        if unit['retirement_ready'] or not unit['reason'] or not unit['gaps']:
            raise ValueError('Deletion-slice readiness is not established by this policy artifact')
        for candidate_path in unit['replacement_candidates']:
            if not (ROOT/candidate_path).is_file():
                raise ValueError(f'Invented replacement candidate: {candidate_path}')
    for reference in model['references']:
        if not (ROOT/reference['source']).is_file():
            raise ValueError(f'Missing consumer: {reference}')
    if len(units) != len(model['units']):
        raise ValueError('Duplicate unit identity')
    if set(units) != {f['owner'] for f in model['files']}:
        raise ValueError('Empty or missing ownership unit')
    if model['roots'] != sorted({legacy_root(p) for p in expected}):
        raise ValueError('Legacy root coverage mismatch')
    if model['classifications'] != CLASS_ORDER or set(CLASS_ORDER) != ROLES:
        raise ValueError('Classification vocabulary mismatch')
    for file in model['files']:
        if file['sha256'] != hashlib.sha256((ROOT/file['path']).read_bytes()).hexdigest():
            raise ValueError('Stale source bytes: ' + file['path'])
    for reference in model['references']:
        target = reference['target']
        if target not in expected and not any(p.startswith(target.rstrip('/') + '/') for p in expected):
            raise ValueError('Reference outside inventoried source scope: ' + target)
    return model


def check_report_links():
    report_files = [SUMMARY, HERE/'README.md', HERE/'STATUS.md']
    for path in report_files:
        for ref in re.findall(r'\[[^\]\n]*\]\(([^\s)]+)\)', path.read_text()):
            url = urlsplit(ref)
            if url.scheme or url.netloc or not url.path:
                continue
            target = ROOT/unquote(url.path) if url.path.startswith('library/') else path.parent/unquote(url.path)
            if not target.exists():
                raise ValueError(f'Missing report dependency: {path.relative_to(ROOT)} -> {ref}')
            if url.fragment and target.is_file() and target.suffix=='.md':
                headings = re.findall(r'^#+ +(.+)$', target.read_text(), re.M)
                anchors = {re.sub(r'[^\w -]', '', heading.lower()).replace(' ', '-') for heading in headings}
                if unquote(url.fragment) not in anchors:
                    raise ValueError(f'Missing report anchor: {ref}')


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def rows_json(value):
    # One row per record; repeated policy prose lives once in the shared index.
    return '{\n' + ',\n'.join('  '+json.dumps(k)+': '+('[\n'+',\n'.join('    '+json.dumps(row,ensure_ascii=False,sort_keys=True) for row in v)+'\n  ]' if isinstance(v,list) else json.dumps(v,ensure_ascii=False)) for k,v in value.items()) + '\n}\n'


def snapshots(model):
    all_paths = {f['path'] for f in model['files']}
    policies = []
    policy_keys = ('classification', 'action', 'destination_proposal', 'reason', 'replacement_candidates', 'gaps')
    for unit in model['units']:
        all_paths.add(unit['id'])
        all_paths.update(unit['consumers'])
        all_paths.update(unit['replacement_candidates'])
        policy = {key: unit[key] for key in policy_keys}
        if policy not in policies:
            policies.append(policy)
    # Keep serialization addresses stable across policy changes so review diffs stay visible.
    seed_path = HERE/'inventory.json'
    seed = json.loads(seed_path.read_text()) if seed_path.exists() else {}
    prior_paths = []
    for name in seed.get('path_tables', []):
        prior_paths.extend(json.loads((HERE/name).read_text())['paths'])
    if len(prior_paths) != len(set(prior_paths)):
        raise ValueError('Duplicate seeded path address')
    paths = prior_paths + sorted(all_paths-set(prior_paths))
    desired_policies = policies
    policies = seed.get('policies', [])[:]
    for policy in desired_policies:
        if policy not in policies:
            policies.append(policy)
    used_policy_ids = {policies.index(policy) for policy in desired_policies}
    policies = [policy if index in used_policy_ids else None for index,policy in enumerate(policies)]
    path_ids = {path: i for i, path in enumerate(paths)}
    unit_ids = {unit['id']: i for i, unit in enumerate(model['units'])}
    classes = model['classifications']
    # Keep every generated file within GitHub's displayed diff limits.
    chunk_size = 400
    result = {}
    path_tables = []
    root_shards = []
    for start in range(0, len(paths), chunk_size):
        name = f'paths-{start // chunk_size + 1:02d}.json'
        path_tables.append(name)
        result[name] = rows_json(dict(first_path_id=start, paths=paths[start:start+chunk_size]))
    for root in model['roots']:
        units = []
        root_ids = set()
        for original in model['units']:
            if original['root'] != root:
                continue
            root_ids.add(original['id'])
            policy = {key: original[key] for key in policy_keys}
            units.append([unit_ids[original['id']], path_ids[original['id']], original['kind'], policies.index(policy),
                          original['owned_file_count'], original['incoming_reference_count'],
                          [path_ids[path] for path in original['consumers']], original['retirement_ready']])
        files = [[path_ids[file['path']], unit_ids[file['owner']], file['sha256'], classes.index(file['classification'])]
                 for file in model['files'] if file['owner'] in root_ids]
        stem = root.split('/')[1] + ('-develop' if root==DEVELOP else '')
        if stem in ('go','dotnet'):
            columns=dict(units=['global unit id','path id','kind','policy id','owned files','incoming references','consumer path ids','retirement ready'],
                         files=['path id','global unit id','sha256','classification id'])
            name=stem+'-units.json'
            root_shards.append(name)
            result[name]=rows_json(dict(root=root,row_columns=columns,units=units,files=[]))
            for start in range(0,len(files),200):
                name=f'{stem}-files-{start//200+1:02d}.json'
                root_shards.append(name)
                result[name]=rows_json(dict(root=root,row_columns=columns,units=[],files=files[start:start+200]))
            continue
        for start in range(0, len(files), chunk_size):
            name = stem + (f'-{start // chunk_size + 1:02d}' if len(files)>chunk_size else '') + '.json'
            root_shards.append(name)
            result[name] = rows_json(dict(root=root, row_columns=dict(
                units=['global unit id','path id','kind','policy id','owned files','incoming references','consumer path ids','retirement ready'],
                files=['path id','global unit id','sha256','classification id']),
                units=units if start==0 else [], files=files[start:start+chunk_size]))
    result['inventory.json'] = rows_json(dict(
        schema='legacy-audit-v3', scope=model['scope'], roots=model['roots'], classifications=classes,
        reference_count=len(model['references']), reference_sha256=digest(model['references']),
        reference_storage='Rebuilt and fingerprinted in full; --consumers exports expanded references. This index does not store individual references.',
        shards=root_shards, path_tables=path_tables, policy_slot_note='Path addresses append without compaction; inactive policy slots are null and are never referenced by a current unit.', policies=policies))
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--consumers', metavar='LEGACY_PATH', help='Print resolved references to a legacy file or directory')
    parser.add_argument('--export', action='store_true', help='Print the complete expanded model including every reference')
    parser.add_argument('--unit', metavar='SKILL_PATH', help='Print one expanded ownership/disposition record')
    args=parser.parse_args()
    model=validate(build())
    if args.export:
        print(json.dumps(model, indent=2, ensure_ascii=False))
        return
    if args.consumers:
        prefix = args.consumers.rstrip('/')
        print(json.dumps([r for r in model['references'] if r['target']==prefix or r['target'].startswith(prefix+'/') or prefix.startswith(r['target']+'/')],indent=2))
        return
    if args.unit:
        found = [u for u in model['units'] if u['id']==args.unit]
        if not found: raise SystemExit('Unknown unit: '+args.unit)
        print(json.dumps(found[0],indent=2))
        return
    for name, content in snapshots(model).items():
        snapshot = HERE / name
        if args.write:
            snapshot.write_text(content)
        elif not snapshot.is_file() or snapshot.read_text()!=content:
            raise SystemExit('Legacy inventory stale: run library/architecture/test/legacy-migration/audit.py --write (' + name + ')')
    check_report_links()
    print(f'Legacy audit OK: {len(model["roots"])} roots, {len(model["files"])} assets, {sum(u["kind"]=="skill" for u in model["units"])} skills, {len(model["references"])} tracked references; deletion-slice readiness is separate from owner-authorized backend retirement.')


if __name__=='__main__':
    main()
