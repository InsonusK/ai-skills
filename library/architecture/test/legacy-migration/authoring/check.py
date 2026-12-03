#!/usr/bin/env python3
"""Check the proposed stage-2a clause/asset decisions and reproduce consumer evidence."""
from collections import Counter, defaultdict
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parent))
import audit

SCOPE = 'library/common-workflow/architecture/design/'
ACTIONS = {'already-covered', 'merge', 'rewrite', 'retire', 'retain'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f'Duplicate JSON key: {key}')
            result[key] = value
        return result
    return json.loads(path.read_text(), object_pairs_hook=unique)


def load_assets():
    index=load(HERE/'assets.json')
    files=[]
    for name in index['shards']:
        if not re.fullmatch(r'assets-[0-9]{2}\.json',name):
            raise ValueError('Invalid asset shard')
        files.extend(load(HERE/name)['files'])
    return {**index,'files':files}


def clauses(path):
    content = path.read_text()
    block = re.search(r'^# Rule\n(.*?)(?=^# |\Z)', content, re.M | re.S)
    if not block:
        raise ValueError(f'No rule section: {path}')
    result = {}
    for match in re.finditer(r'^### ([^\n]+)\n(.*?)(?=^### |^## |\Z)', block[1], re.M | re.S):
        if match[1] in result:
            raise ValueError(f'Duplicate rule heading: {path}: {match[1]}')
        result[match[1]] = sha(match[2].strip().encode())
    return result


def validate(plan, assets):
    paths = {p for p in audit.tracked() if p.startswith(SCOPE)}
    mains = {p for p in paths if p.endswith('.skill.md')}
    units = plan['skills']
    if plan['status'] != 'proposed-for-owner-review':
        raise ValueError('This decision proposal does not assert owner acceptance')
    if {u['source'] for u in units.values()} != mains or len(units) != len(mains):
        raise ValueError('Old design skill coverage mismatch')
    for name, unit in units.items():
        path = ROOT / unit['source']
        if sha(path.read_bytes()) != unit['source_sha256']:
            raise ValueError(f'Stale source bytes: {name}')
        expected = clauses(path)
        if unit['rule_sha256'] != expected or set(unit['rules']) != set(expected):
            raise ValueError(f'Missing/stale clause decision: {name}')
        if unit['decision'] not in {'merge','rewrite','remove','retain'}:
            raise ValueError(f'Invalid skill decision: {name}')
        if unit['retirement_ready'] or not unit['removal_gate']:
            raise ValueError(f'Unproved retirement or missing current-consumer gate: {name}')
        sections = set(re.findall(r'^# ([^\n]+)$', path.read_text(), re.M)) - {'Rule'}
        if set(unit['non_rule_sections']) != sections:
            raise ValueError(f'Unclassified non-rule section: {name}')
        for policy in unit['rules'].values():
            if policy not in plan['policies']:
                raise ValueError(f'Missing clause policy: {policy}')
        for owner in unit['owners']:
            if owner not in plan['owners']:
                raise ValueError(f'Unresolved skill owner: {owner}')
    for policy in plan['policies'].values():
        if policy['action'] not in ACTIONS or not policy['reason'] or not policy['required_change']:
            raise ValueError('Incomplete clause policy')
        if policy['action'] != 'retire' and not policy['owners']:
            raise ValueError('A surviving clause has no owner')
        for owner in policy['owners']:
            if owner not in plan['owners']:
                raise ValueError(f'Unresolved rule owner: {owner}')
    for key, owner in plan['owners'].items():
        path = ROOT/owner['path']
        if owner['planned']:
            if key != 'base' or path.exists() or 'G1' not in plan['decisions']:
                raise ValueError('Invented or already-delivered planned owner')
        elif not path.is_file():
            raise ValueError(f'Missing current owner: {path}')
        elif owner['heading'] and f"## {owner['heading']}\n" not in path.read_text() and f"### {owner['heading']}\n" not in path.read_text():
            raise ValueError(f'Missing owner clause: {key}: {owner["heading"]}')
    rows = assets['files']
    if {row['path'] for row in rows} != paths or len(rows) != len(paths):
        raise ValueError('Owned-asset coverage mismatch')
    for row in rows:
        if row['owner'] not in units or sha((ROOT/row['path']).read_bytes()) != row['sha256']:
            raise ValueError(f'Missing owner/stale asset: {row["path"]}')
        if row['action'] not in {'retire-entry-after-gates','relocate-current-contract','remove-obsolete-support','extract-current-dependency','supported-family-dependency','retain-current-reference','closure-review'} or not row['reason'] or not row['destination'] or row['removal_ready']:
            raise ValueError('Incomplete/unproved asset disposition')
        if not row['destination'].startswith('library/'):
            raise ValueError('Non-catalog asset destination')
        if row['action']=='supported-family-dependency':
            witnesses=row.get('supported_consumers',[])
            if not witnesses or not row.get('support_basis'):
                raise ValueError('Missing supported-family asset evidence')
            if any(not source.startswith(('library/angular/architecture/','library/ansible/architecture/')) or not (ROOT/source).is_file() for source in witnesses):
                raise ValueError('Unsupported or retiring asset witness')
            if '/adr/' in row['path']:
                basis=row['support_basis']
                if basis['kind']=='direct-asset-reference':
                    if not basis.get('references') or any(r['target']!=row['path'] or r['source'] not in witnesses for r in basis['references']):
                        raise ValueError('Unbound direct ADR witness')
                elif basis['kind']!='applicable-shared-clause' or not basis.get('clause'):
                    raise ValueError('Creator mention alone does not retain an ADR')

    return plan, assets


def references(model):
    return [r for r in model['references'] if r['target'].startswith(SCOPE) or SCOPE.startswith(r['target'].rstrip('/')+'/')]


def consumer_policy(source, relations):
    if any(source.startswith(root+'/') for root in audit.RETIRED_BACKEND_ROOTS):
        return 'retiring-backend-consumer', 'Remove with its unsupported backend bundle. This internal reference is not a reason to migrate, maintain, build or prove an equivalent replacement for the old implementation.'
    if source == 'library/architecture/docs/service/catalog.json':
        return 'canonical-catalog-input', 'Preserve the accepted feature reference path/diagram and model semantics; these JSON bindings are live generator inputs, not merely skill-name mentions. G2 governs any later cutover.'
    if source == 'test/mermaid/scope.txt' or source.startswith('.validation/') or source.endswith('.json') and '/test/' in source:
        return 'historical-evidence', 'Preserve baseline/provenance; do not mechanically rewrite historical snapshots as active dependency declarations.'
    if source.endswith(('ai-skills.yaml', 'ai-skills.yml', 'validation-config.yaml')):
        return 'selection-or-scope', 'Repair explicit selections/scopes at the agreed cutover, test local sync, and treat published master/external selections as a separate version context.'
    if source.endswith(('.py', '.sh', '.ps1')):
        return 'executable-consumer', 'Inspect the exact input/invocation; retain tested reference bytes and adapt path/code checks atomically. An agent/test directory is not proof of inactivity.'
    if '/adr/' in source:
        return 'decision-context', 'Inspect active input versus historical variant/context; retain selected meaning and provenance, repairing links only with the owning decision/history rules.'
    if source.startswith(('library/angular/architecture/', 'library/ansible/architecture/')):
        return 'supported-family', 'Outside backend retirement scope. Repair or retain its actual shared dependency without preserving rejected backend implementations or redirecting it blindly to Service VP authoring.'
    if source.startswith(SCOPE):
        return 'old-procedure-closure', 'Extract only still-valid current rules and explicit supported-family dependencies. Remove backend-only examples/templates and references with obsolete sources; internal retiring links do not create a maintenance hold.'
    if source.startswith(('library/architecture/test/', 'library/testing/agent/', 'test/treeview-migration/')):
        return 'evidence-or-tooling', 'Inspect executable uses separately; preserve historical context and repair only live links/check inputs required by retained evidence.'
    if source.startswith('library/architecture/docs/service/backlog/'):
        return 'task-context', 'Keep task context and record the eventual disposition/replacement; preserve historical links through reachable closure evidence.'
    if set(relations) <= {'name-mention', 'path-mention'}:
        return 'mention-review', 'Inspect whether this is an active instruction, example or historical mention before changing it; a name/path mention is not a runtime dependency.'
    return 'current-contract-or-document', 'Replace only active inputs with their accepted current owner after the destination exists; preserve reference guarantees, selected/rejected decision meaning and any explicit prohibition.'


def json_rows(value):
    return '{\n' + ',\n'.join('  '+json.dumps(k)+': '+('[\n'+',\n'.join('    '+json.dumps(row,ensure_ascii=False,sort_keys=True) for row in v)+'\n  ]' if isinstance(v,list) else json.dumps(v,ensure_ascii=False)) for k,v in value.items()) + '\n}\n'


def evidence(plan, assets, model):
    refs = references(model)
    by_source = defaultdict(list)
    for ref in refs:
        by_source[ref['source']].append(ref)
    consumers = []
    for source, rows in sorted(by_source.items()):
        relations = sorted({kind for row in rows for kind in row['relations']})
        category, treatment = consumer_policy(source, relations)
        consumers.append(dict(source=source, source_sha256=sha((ROOT/source).read_bytes()), reference_count=len(rows),
                              roles=sorted({row['source_role'] for row in rows}), relations=relations,
                              category=category, treatment=treatment,
                              targets=sorted({row['target'] for row in rows})))
        if source == 'library/architecture/docs/service/catalog.json':
            config = json.loads((ROOT/source).read_text())['feature_reference']
            consumers[-1]['bindings'] = {f'feature_reference.{key}': (ROOT/source).parent.joinpath(config[key]).resolve().relative_to(ROOT).as_posix() for key in ('path','diagram')}

    output = {}
    ref_shards = []
    consumer_shards = []
    for label, rows, limit, names in [('references', refs, 100, ref_shards), ('consumers', consumers, 45, consumer_shards)]:
        for start in range(0,len(rows),limit):
            name=f'{label}-{start//limit+1:02d}.json'
            names.append(name)
            output[name] = json_rows(dict(rows=rows[start:start+limit]))
    output['evidence.json'] = json_rows(dict(schema='authoring-evidence-v1', skills=len(plan['skills']),
        named_clauses=sum(len(u['rules']) for u in plan['skills'].values()), assets=len(assets['files']),
        references=len(refs), consumers=len(consumers), reference_sha256=audit.digest(refs),
        reference_shards=ref_shards, consumer_shards=consumer_shards,
        consumer_categories=dict(Counter(row['category'] for row in consumers)),
        asset_actions=dict(Counter(row['action'] for row in assets['files']))))
    return output


def report_links():
    for path in [HERE/'REVIEW.md', HERE/'STATUS.md']:
        for ref in re.findall(r'\[[^\]\n]*\]\(([^\s)]+)\)', path.read_text()):
            from urllib.parse import urlsplit, unquote
            url=urlsplit(ref)
            if url.scheme or url.netloc or not url.path:
                continue
            target=ROOT/unquote(url.path) if url.path.startswith('library/') else path.parent/unquote(url.path)
            if not target.exists():
                raise ValueError(f'Missing stage-2a report input: {ref}')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--skill',help='Print one skill with expanded clause dispositions')
    args=parser.parse_args()
    plan,assets=validate(load(HERE/'decisions.json'), load_assets())
    if args.skill:
        unit=plan['skills'][args.skill]
        print(json.dumps({**unit, 'rules':{h:plan['policies'][p] for h,p in unit['rules'].items()}},indent=2,ensure_ascii=False))
        return
    model=audit.validate(audit.build())
    outputs=evidence(plan,assets,model)
    for name,content in outputs.items():
        if len(content.encode())>100_000:
            raise ValueError('Review shard too large: '+name)
        path=HERE/name
        if args.write:
            path.write_text(content)
        elif not path.exists() or path.read_text()!=content:
            raise ValueError('Stale authoring evidence; run check.py --write: '+name)
    report_links()
    print(f'Authoring decisions OK: {len(plan["skills"])} skills, {sum(len(u["rules"]) for u in plan["skills"].values())} named clauses, {len(assets["files"])} assets; source/owner/consumer evidence fresh. Backend retirement scope is settled; no deletion slice is implemented by this proposal.')


if __name__=='__main__':
    main()
