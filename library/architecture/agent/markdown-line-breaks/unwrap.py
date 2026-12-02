#!/usr/bin/env python3
"""Unwrap artificially hard-wrapped Markdown prose under library/architecture.

One physical line per prose paragraph or list item; a line break is kept only
where it carries structure. Frontmatter, fenced code blocks, tables, headings,
list markers and nesting, blockquotes, @import lines, thematic breaks and
deliberate hard breaks stay byte-identical.

Usage:
    unwrap.py            rewrite every Markdown file under library/architecture
    unwrap.py --check    verify changed files against git HEAD invariants
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SCOPE = ROOT / 'library/architecture'

FENCE = re.compile(r'^(\s{0,3})(`{3,}|~{3,})')
LIST_MARKER = re.compile(r'^(\s*)([-*+]|\d+[.)])(\s+)')
HEADING = re.compile(r'^\s{0,3}#{1,6}\s')
THEMATIC = re.compile(r'^\s{0,3}(---+|\*\*\*+|___+)\s*$')
HARD_BREAK = re.compile(r'( {2,}|\\)$')


def split_frontmatter(lines):
    if lines and lines[0].strip() == '---':
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                return lines[:i + 1], lines[i + 1:]
    return [], lines


def special(line):
    stripped = line.strip()
    return (HEADING.match(line) or THEMATIC.match(line)
            or stripped.startswith('|') or stripped.startswith('>')
            or stripped.startswith('@import') or stripped.startswith('<!--'))


def indent_of(line):
    return len(line) - len(line.lstrip(' '))


def unwrap(text):
    lines = text.split('\n')
    trailing = lines.pop() if lines and lines[-1] == '' else None
    frontmatter, body = split_frontmatter(lines)
    out = list(frontmatter)
    fence = None
    buffer = None       # logical line being accumulated
    join_indent = None  # max indent a continuation may have to join the buffer

    def flush():
        nonlocal buffer, join_indent
        if buffer is not None:
            out.append(buffer[0].rstrip() + ''.join(' ' + part.strip() for part in buffer[1:]))
            buffer = None
            join_indent = None

    for line in body:
        marker = FENCE.match(line)
        if fence is not None:
            flush()
            out.append(line)
            if marker and marker.group(2).startswith(fence[0] * len(fence)):
                fence = None
            continue
        if marker:
            flush()
            out.append(line)
            fence = marker.group(2)
            continue
        if line.strip() == '' or special(line) or HARD_BREAK.search(line):
            flush()
            out.append(line)
            continue
        item = LIST_MARKER.match(line)
        if item:
            flush()
            buffer = [line]
            join_indent = len(item.group(1)) + len(item.group(2)) + len(item.group(3))
            continue
        if buffer is None:
            if indent_of(line) >= 4:
                # Possible indented code block; leave it verbatim.
                out.append(line)
                continue
            buffer = [line]
            join_indent = None
            continue
        if join_indent is None or indent_of(line) <= join_indent:
            buffer.append(line)
        else:
            flush()
            out.append(line)
    flush()
    return '\n'.join(out) + ('\n' if trailing is not None else '')


def blocks(text, pattern):
    return [line for line in text.split('\n') if pattern.match(line)]


def markers(text):
    return [(match.group(1), match.group(2)) for line in text.split('\n')
            if (match := LIST_MARKER.match(line))]


def fenced_chunks(text):
    chunks, current, fence = [], None, None
    for line in split_frontmatter(text.split('\n'))[1]:
        marker = FENCE.match(line)
        if fence is not None:
            current.append(line)
            if marker and marker.group(2).startswith(fence[0] * len(fence)):
                chunks.append('\n'.join(current))
                current, fence = None, None
        elif marker:
            current, fence = [line], marker.group(2)
    return chunks


def invariants(before, after, path):
    errors = []
    if re.sub(r'\s+', ' ', before) != re.sub(r'\s+', ' ', after):
        errors.append('non-whitespace content changed')
    if split_frontmatter(before.split('\n'))[0] != split_frontmatter(after.split('\n'))[0]:
        errors.append('frontmatter changed')
    if fenced_chunks(before) != fenced_chunks(after):
        errors.append('fenced code content changed')
    for label, pattern in (('table rows', re.compile(r'^\s*\|')),
                           ('headings', HEADING),
                           ('imports', re.compile(r'^\s*@import')),
                           ('hard breaks', HARD_BREAK)):
        if blocks(before, pattern) != blocks(after, pattern):
            errors.append(f'{label} changed')
    if markers(before) != markers(after):
        errors.append('list marker sequence changed')
    if sum(1 for line in before.split('\n') if not line.strip()) != \
       sum(1 for line in after.split('\n') if not line.strip()):
        errors.append('blank line count changed')
    return [f'{path}: {error}' for error in errors]


def main():
    check = '--check' in sys.argv
    paths = sorted(SCOPE.rglob('*.md'))
    if not check:
        changed = 0
        for path in paths:
            original = path.read_text()
            unwrapped = unwrap(original)
            if unwrapped != original:
                path.write_text(unwrapped)
                changed += 1
        print(f'Unwrapped {changed} of {len(paths)} Markdown files under {SCOPE.relative_to(ROOT)}.')
        return
    errors = []
    diff = subprocess.run(['git', 'diff', '--name-only', 'HEAD', '--', 'library/architecture'],
                          cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    for name in diff:
        path = ROOT / name
        before = subprocess.run(['git', 'show', f'HEAD:{name}'], cwd=ROOT,
                                capture_output=True, text=True, check=True).stdout
        after = path.read_text()
        if re.sub(r'\s+', ' ', before) != re.sub(r'\s+', ' ', after):
            errors.append(f'{name}: non-whitespace content changed')
            continue
        if not name.endswith('.md'):
            continue  # Generator sources hold no Markdown structure to compare.
        errors += invariants(before, after, name)
        if unwrap(after) != after:
            errors.append(f'{name}: unwrap is not idempotent')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'Invariants OK: {len(diff)} changed files are whitespace-only and structurally identical.')


if __name__ == '__main__':
    main()
