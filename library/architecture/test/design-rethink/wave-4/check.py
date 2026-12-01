#!/usr/bin/env python3
"""Validate the authoring batch's coverage, skill structure and reachable contracts."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[5]
AUTHORING = ROOT / 'library/architecture/authoring'
NAMES = ('architecture-kind-create', 'architecture-feature-map-create',
         'architecture-vp-map-create', 'architecture-vp-create')
MANDATORY = {'Goal', 'Core Principle', 'Rule', 'Check list'}
ALLOWED = MANDATORY | {'Scope', 'Workflow', 'Example'}
errors = []


def fail(path, reason):
    errors.append(f'{path.relative_to(ROOT)}: {reason}')


def slug(title):
    return re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-')


def check_reference(path, ref):
    url = urlsplit(ref)
    if url.scheme or url.netloc:
        return
    name = unquote(url.path)
    target = ROOT / name if name.startswith(('library/', 'skills/')) else path.parent / name if name else path
    if not target.exists():
        fail(path, f'missing reference {ref}')
    elif url.fragment and target.suffix == '.md':
        headings = re.findall(r'^#+ (.+)$', target.read_text(), re.M)
        if unquote(url.fragment) not in {slug(h) for h in headings}:
            fail(path, f'missing anchor {ref}')


def main():
    index = (AUTHORING / 'README.md').read_text()
    for name in NAMES:
        folder = AUTHORING / (name + '.skill')
        skill = folder / (name + '.skill.md')
        if not skill.is_file():
            fail(folder, 'missing named skill entry point')
            continue
        if f']({name}.skill/{name}.skill.md)' not in index:
            fail(skill, 'not discoverable from authoring index')
        text = skill.read_text()
        header = text.split('---', 2)[1]
        for key in ('name', 'description', 'whenToUse', 'updated', 'tags', 'adr'):
            if not re.search(rf'^{key}:', header, re.M):
                fail(skill, f'missing {key}')
        if f'name: {name}\n' not in header or not re.search(r'^updated: \d{8}$', header, re.M):
            fail(skill, 'identity or update date')
        for tag in ('stack', 'concern/architecture', 'concern/documentation'):
            if f'  - {tag}\n' not in header:
                fail(skill, f'missing facet {tag}')
        titles = re.findall(r'^# (.+)$', text, re.M)
        if any(titles.count(t) != 1 for t in MANDATORY) or set(titles) - ALLOWED or len(titles) != len(set(titles)):
            fail(skill, 'unsupported or duplicated top-level sections')
        if '](../architecture-documentation.skill/architecture-documentation.skill.md)' not in text:
            fail(skill, 'shared documentation contract not applied')
        for heading, block in re.findall(r'^### ([^\n]+)\n(.*?)(?=^### |^## |^# |\Z)', text, re.M | re.S):
            if '- Risk:' not in block or '- Fix:' not in block:
                fail(skill, f'missing rule rationale: {heading}')
            statement = block.strip().split('\n- ', 1)[0]
            if len(statement.splitlines()) != 1:
                fail(skill, f'prose rule is artificially wrapped: {heading}')
        for entry in re.findall(r'^  - (adr/[^\n]+)', header, re.M):
            target = folder / entry
            if not target.is_file() or f'](./{entry})' not in text:
                fail(skill, f'ADR is missing or not linked: {entry}')
            elif 'status: accepted\n' not in target.read_text():
                fail(target, 'new active decision lacks accepted status')
        if not list((folder / 'examples').glob('*.md')):
            fail(skill, 'missing worked application')
        for path in folder.rglob('*.md'):
            body = path.read_text()
            if re.search(r'/workspaces/|\.ai-worktree/|PR #[0-9]+|rethink-architecture-design|agent/design-rethink', body):
                fail(path, 'source task/workspace details leak into an exported procedure')
            for ref in re.findall(r'\[[^\]\n]*\]\(([^\s)]+)\)', body):
                check_reference(path, ref)
            for anchor in re.findall(r'\[\[#([^|\]]+)(?:\|[^\]]*)?\]\]', body):
                if anchor not in re.findall(r'^#+ (.+)$', body, re.M):
                    fail(path, f'missing wiki anchor {anchor}')
    for ref in re.findall(r'\[[^\]\n]*\]\(([^\s)]+)\)', index):
        check_reference(AUTHORING / 'README.md', ref)
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'Authoring OK: {len(NAMES)} procedures, shared contract, owned ADRs/examples, links/anchors and portable references.')


if __name__ == '__main__':
    main()
