#!/usr/bin/env python3
"""Validate declared VP placements against actual examples/templates and shared files."""
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
import argparse
import hashlib
import itertools
import json
import re
import subprocess

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
ARCH=ROOT/'library/architecture'
DOCS=ARCH/'docs/service'
MODEL=HERE/'placements.json'
REPORT=DOCS/'layout-placement.md'


class PlacementError(ValueError):
    pass


def require(condition,message):
    if not condition:raise PlacementError(message)


@lru_cache(None)
def pattern(glob):
    # Layout patterns are component-aware; allow-file globs keep bash's slash semantics.
    tokens=re.split(r'(\*\*|\*|\?)',glob)
    return re.compile('^'+''.join('.*' if t=='**' else '[^/]*' if t=='*' else '[^/]' if t=='?' else re.escape(t) for t in tokens)+'$')


def matches(path,globs):
    return any(pattern(g).fullmatch(path) for g in globs)


def allowed(path,globs):
    import fnmatch
    return any(fnmatch.fnmatchcase(path,g) for g in globs)


def safe(path):
    return bool(path) and not Path(path).is_absolute() and '..' not in Path(path).parts


def source_files():
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z','library/architecture'],cwd=ROOT).decode().split('\0')
    return {p for p in names if p and (ROOT/p).is_file()}


def tree(files,directory):
    prefix=directory.rstrip('/')+'/'
    return {p[len(prefix):] for p in files if p.startswith(prefix)}


@lru_cache(None)
def digest(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def directives(path):
    result=defaultdict(list)
    for line in (ROOT/path).read_text().splitlines():
        if not line.strip() or line.lstrip().startswith('#'):continue
        parts=line.split(maxsplit=1)
        require(len(parts)==2,f'{path}: malformed directive')
        key,value=parts
        require(key in ('base','examples','change','delete','sample'),f'{path}: unknown directive {key}')
        result[key].append(value)
    require(len(result['base'])==1 and len(result['examples'])<=1,f'{path}: invalid base/example')
    return result


def contexts(files,stack,definition):
    root=definition['source_root']
    base=f'{root}/base-plateau-in-{stack}.skill/examples'
    require(tree(files,base),f'{stack}: missing base example {base}')
    result={base:dict(owner='base-plateau',stack=stack,example=base,base=None,allow=None,rules={})}
    for name in sorted(files):
        if not name.startswith(root+'/') or not name.endswith('.allow'):continue
        rel=Path(name).relative_to(root)
        if len(rel.parts)!=2 or not rel.parts[0].endswith('.skill'):continue
        owner=rel.parts[0].removesuffix(f'-in-{stack}.skill')
        require(owner in definition['owners'],f'{name}: unknown owner {owner}')
        rule=directives(name)
        example=str(Path(name).parent/(rule.get('examples') or ['examples'])[0])
        require(safe(example) and safe(rule['base'][0]),f'{name}: unsafe example/base')
        require(example not in result,f'{name}: duplicate example ownership')
        require(tree(files,example),f'{name}: missing delivered example {example}')
        result[example]=dict(owner=owner,stack=stack,example=example,base=rule['base'][0],allow=name,rules=rule)
    for example,c in result.items():
        seen={example};base=c['base']
        while base:
            require(base in result,f'{example}: base outside declared {stack} contexts: {base}')
            require(base not in seen,f'{example}: cyclic example ancestry')
            seen.add(base);base=result[base]['base']
    return result


def origin(path,context,all_contexts,files):
    while context['base'] and path in tree(files,context['base']):
        context=all_contexts[context['base']]
    return context['owner'],context['example']


def placement_rows(page):
    found={}
    for line in page.read_text().splitlines():
        if not line.startswith('| ') or '](' not in line:continue
        cells=line.strip('|').split('|')
        if len(cells)!=3:continue
        owners=re.findall(r'\[([^\]]+)\]\([^)]*/spec/[^)]+\)',cells[2])
        if owners:
            require(len(owners)==1 and owners[0] not in found,f'{page}: ambiguous placement row')
            found[owners[0]]=cells[1].strip().replace('`','')
    return found


def documented_paths(cell,definition):
    """Resolve compact display labels through explicit sample-root aliases."""
    paths=[]
    for label in re.split(r',\s*(?![^{}]*})',cell):
        label=label.strip()
        expanded=label
        for key,value in definition['sample_bindings'].items():
            expanded=expanded.replace('{'+key+'}',value)
        require('{' not in expanded and '}' not in expanded,f'Unresolved documented placement: {label}')
        first,_,tail=expanded.partition('/')
        if first in definition['path_aliases']:
            physical=definition['path_aliases'][first]+('/'+tail if tail else '')
        else:physical=definition['documentation_root']+'/'+expanded
        paths.append((label,physical))
    return paths


def validate_claim(claim,definition):
    owner=claim['owner']
    require(owner in definition['owners'],f'Unknown owner: {owner}')
    path=claim['path']
    require(safe(path),f'Unsafe placement: {path}')
    require(matches(path,definition['owners'][owner]['allowed_additions']),f'{owner}: undeclared placement {path}')


def collision(a,b,shared,alternatives=()):
    """Classify physical additions only; ancestry changes are handled separately."""
    require(a['path']==b['path'],'Collision classifier needs one physical path')
    if a['owner']==b['owner']:
        require(frozenset((a['example'],b['example'])) in alternatives,f'{a["path"]}: undeclared alternative contexts')
        return 'alternative-example-mode'
    if a['application'] or b['application']:
        require(a['application'] and b['application'],f'{a["path"]}: fixed/application ownership collision')
        return 'application-contributors'
    declaration=shared.get(a['path'])
    require(declaration is not None,f'{a["path"]}: undeclared shared fixed ownership: {a["owner"]}, {b["owner"]}')
    require({a['owner'],b['owner']}<=set(declaration['owners']),f'{a["path"]}: undeclared fixed provider')
    require(a['digest']==b['digest'],f'{a["path"]}: incompatible fixed-file ownership')
    return 'identical-fixed-alias'


def validate(model,files=None):
    files=source_files() if files is None else files
    catalog=json.loads((DOCS/'catalog.json').read_text())
    choices={v['id']:v for v in catalog['variation_points']}
    spec_ids={p.name.removesuffix('.skill.md') for p in (ARCH/'implementation/service/spec').glob('*/*.skill.md')}
    require(set(model['stacks'])=={'go','dotnet','python'},'Stack coverage mismatch')
    totals=defaultdict(int);intersections=[];contributions=[];summaries=[]
    for stack,definition in model['stacks'].items():
        require(set(definition['owners'])==spec_ids,f'{stack}: owner/spec coverage mismatch')
        actual_rows=placement_rows(ROOT/definition['layout'])
        require(set(actual_rows)==spec_ids,f'{stack}: layout ownership row coverage mismatch')
        all_contexts=contexts(files,stack,definition)
        by_owner=defaultdict(list)
        for c in all_contexts.values():by_owner[c['owner']].append(c)
        application=definition['application_slots']
        require(application and all(s.get('reason') and s.get('evidence') for s in application),f'{stack}: application slots need rationale/evidence')
        for slot in application:
            require(all((ROOT/p).is_file() for p in slot['evidence']),f'{stack}: missing application-slot evidence')
        alternatives={frozenset(pair) for pair in definition['alternative_contexts']}
        for pair in alternatives:
            require(len(pair)==2 and all(ex in all_contexts for ex in pair),f'{stack}: invalid alternative contexts')
            require(len({all_contexts[ex]['owner'] for ex in pair})==1,f'{stack}: alternative fixtures cannot exclude different VP owners')
        shared={s['path']:s for s in definition['shared_fixed_files']}
        require(len(shared)==len(definition['shared_fixed_files']),f'{stack}: duplicate shared-file declaration')
        for d in shared.values():
            require(set(d['owners'])<=spec_ids and len(d['owners'])>=2,f'{stack}: invalid fixed shared owner')
            require(d.get('evidence') and all((ROOT/p).is_file() for p in d['evidence']),f'{stack}: missing sharing evidence')
        fixed_targets=defaultdict(set)
        for owner,rule in definition['owners'].items():
            require(actual_rows[owner]==rule['documented_placement'],f'{stack}/{owner}: layout placement drift')
            recorded_state=choices[owner]['stack_status'].get(stack)
            delivered=recorded_state=='implemented'
            require(rule['state']==('delivered' if delivered else recorded_state),f'{stack}/{owner}: readiness/placement state disagreement')
            require(not delivered or bool(by_owner[owner]),f'{stack}/{owner}: missing delivered example')
            examples=[c['example'] for c in by_owner[owner]]
            if delivered:
                available=set().union(*(tree(files,ex) for ex in examples))
                for label,physical in documented_paths(rule['documented_placement'],definition):
                    options=[physical,physical+'.py'] if stack=='python' else [physical]
                    require(any(f==target or f.startswith(target.rstrip('/')+'/') for f in available for target in options),f'{stack}/{owner}: documented placement {label} resolves to missing {physical}')
            for required_path in rule['required_paths']:
                require(any(required_path in tree(files,ex) for ex in examples),f'{stack}/{owner}: missing delivered path {required_path}')
            require(not delivered or (rule['allowed_additions'] and rule['required_paths']),f'{stack}/{owner}: empty delivered placement declaration')
            require(rule['state']!='planned' or not rule['required_paths'],f'{stack}/{owner}: planned path cannot claim delivery')
            templates=f'{definition["source_root"]}/{owner}-in-{stack}.skill/templates'
            for template in sorted(tree(files,templates)):
                at=template
                for key,value in model['template_bindings'].items():at=at.replace('{'+key+'}',value)
                fixed_targets[owner].add(at)
                validate_claim(dict(owner=owner,path=at),definition)
                require(any(at in tree(files,ex) for ex in examples),f'{stack}/{owner}: template has no own example placement {template}')
                totals['templates']+=1
            summaries.append((stack,owner,rule['state'],len(examples),len(rule['required_paths'])))
        additions=defaultdict(list)
        for c in all_contexts.values():
            after=tree(files,c['example']);before=tree(files,c['base']) if c['base'] else set()
            totals['contexts']+=1
            for path in sorted(after-before):
                claim=dict(owner=c['owner'],example=c['example'],path=path,digest=digest(c['example']+'/'+path),application=path not in fixed_targets[c['owner']] and matches(path,[s['pattern'] for s in application]))
                validate_claim(claim,definition)
                for slot in application:
                    if matches(path,[slot['pattern']]):
                        require(c['owner'] in slot['owners'],f'{path}: undeclared application contributor {c["owner"]}')
                if allowed(path,c['rules'].get('sample',[])):
                    require(claim['application'],f'{path}: manifest sample lacks application-slot declaration')
                additions[path].append(claim);totals['additions']+=1
            for path in sorted(after&before):
                if digest(c['example']+'/'+path)==digest(c['base']+'/'+path):continue
                require(allowed(path,c['rules']['change']),f'{c["allow"]}: unapproved base edit {path}')
                original,source=origin(path,all_contexts[c['base']],all_contexts,files)
                contributions.append((stack,path,original,c['owner'],'change'))
                totals['base_edits']+=1
            for path in sorted(before-after):
                require(allowed(path,c['rules']['delete']),f'{c["allow"]}: unapproved base deletion {path}')
                original,_=origin(path,all_contexts[c['base']],all_contexts,files)
                contributions.append((stack,path,original,c['owner'],'delete'));totals['base_edits']+=1
        observed=set()
        for path,claims in additions.items():
            for a,b in itertools.combinations(claims,2):
                disposition=collision(a,b,shared,alternatives)
                if disposition=='identical-fixed-alias':observed.add(path)
                intersections.append((stack,path,disposition,a['owner'],b['owner']))
        require(observed==set(shared),f'{stack}: stale or unused shared-file declarations: {observed^set(shared)}')
    return dict(totals=dict(totals),summaries=summaries,intersections=intersections,contributions=contributions)


def render(result):
    t=result['totals']
    out='''# Layout placement and ownership evidence

This view is derived from [placements.json](../../agent/layout-placement/placements.json), the existing allow manifests, actual example/template files and the three language ownership tables. It checks physical placement and definition ownership; it does not prove runtime ordering or synthesize one executable application containing all VPs. Patterns describe this catalog's concrete sample roots; they are not application naming instructions. Directory diagrams are maintained separately.

## Coverage

'''
    out+=f"{t['contexts']} example contexts (including three bases), {t['additions']} introduced-file claims, {t['templates']} template placements and {t['base_edits']} permitted base change/deletion contributions were checked.\n\n"
    out+='| Stack | Contract owner | State | Contexts | Required concrete paths |\n|---|---|---|---:|---:|\n'
    for stack,owner,state,examples,paths in result['summaries']:
        out+=f'| {stack} | {owner} | {state} | {examples} | {paths} |\n'
    out+='''
## Shared physical files

A fixed alias must be explicitly declared with its providers/evidence and remain byte-identical. Application-owned illustrations have one application owner and multiple contributions; differing examples are not overwrite-ready or automatically mergeable code. Alternative modes of one realization are compared as alternatives, not simultaneously selected definitions. No example ancestry edge becomes a mandatory product prerequisite.

| Stack | Relative path | Disposition | Contributing contracts |
|---|---|---|---|
'''
    groups=defaultdict(set)
    for stack,path,kind,a,b in result['intersections']:
        if kind!='alternative-example-mode':groups[(stack,path,kind)].update((a,b))
    for (stack,path,kind),owners in sorted(groups.items()):
        out+=f'| {stack} | `{path}` | {kind} | {", ".join(sorted(owners))} |\n'
    out+='''
## Existing elements and contributions

Allowed changes/deletions retain the element's original example-definition owner and add the current contributor. The allow list authorizes an edit, not its commutativity or dispatch order. The full contribution inventory is available with `python3 library/architecture/agent/layout-placement/check.py --inventory`; unresolved behavioral composition remains with its own workpackage.

## Maintenance and checks

Edit the maintained placement model when a delivered element moves, a path/owner is introduced or a shared unit's providers change. Each owner lists allowed introduction areas and required concrete evidence paths; every introduced example file and every template target is checked. Application-slot declarations need evidence; actual template targets are fixed contributions even inside an application area, and neither an application mask nor a template can silently override the other side of a collision. A planned path has no fabricated example or required concrete file.

Run `python3 library/architecture/agent/layout-placement/check.py --write` to refresh this derived view after validating a deliberate model/source change, then run without `--write` and execute its behavioral tests. The command never infers readiness from folders and never auto-generates ownership permissions. Keep template content parity, conformance, attach and runtime checks as separate obligations; this is a placement/ownership gate, not a replacement for them.
'''
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--inventory',action='store_true')
    args=parser.parse_args()
    result=validate(json.loads(MODEL.read_text()))
    if args.inventory:print(json.dumps(result,indent=2));return
    content=render(result)
    if args.write:REPORT.write_text(content)
    else:require(REPORT.is_file() and REPORT.read_text()==content,'Stale layout placement view; run check.py --write')
    t=result['totals'];print(f'Layout placement OK: {t["contexts"]} contexts, {t["additions"]} introduced claims, {t["templates"]} template paths; shared aliases and original edit ownership checked.')


if __name__=='__main__':
    main()
