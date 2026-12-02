#!/usr/bin/env python3
"""Interactively remove merged branches and/or their worktrees (Python 3.9+)."""
import argparse
from pathlib import Path
import subprocess
import sys


PROTECTED = {'master', 'develop', 'main'}


def git(*args, check=True):
    return subprocess.run(['git', *args], check=check, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def worktrees():
    result = {}
    path = None
    # -z preserves paths containing spaces, newlines, or quote characters.
    for field in git('worktree', 'list', '--porcelain', '-z').stdout.split('\0'):
        if field.startswith('worktree '):
            path = field[9:]
        elif field.startswith('branch refs/heads/'):
            result[field[18:]] = path
    return result


def snapshot(remote):
    prefix = f'refs/remotes/{remote}/'
    refs = {}
    for line in git('for-each-ref', '--format=%(refname) %(objectname)',
                    'refs/heads/', prefix).stdout.splitlines():
        ref, oid = line.split()
        if ref == prefix + 'HEAD':
            continue
        name = ref[len('refs/heads/'):] if ref.startswith('refs/heads/') else ref[len(prefix):]
        refs.setdefault(name, {})[ref] = oid
    # Prefer fetched remote bases; a local base might contain unpublished commits.
    bases = [refs[name].get(prefix + name, refs[name].get('refs/heads/' + name))
             for name in ('master', 'develop') if name in refs]
    if not bases:
        raise ValueError('Не найдены master или develop.')
    trees = worktrees()
    current = Path(git('rev-parse', '--show-toplevel').stdout.strip()).resolve()
    common = Path(git('rev-parse', '--path-format=absolute', '--git-common-dir').stdout.strip())
    primary = common.parent.resolve()
    rows = []
    for name, tips in sorted(refs.items()):
        path = trees.get(name)
        if name in PROTECTED or (path and Path(path).resolve() in (current, primary)):
            continue
        if all(any(git('merge-base', '--is-ancestor', oid, base, check=False).returncode == 0
                   for base in bases) for oid in tips.values()):
            rows.append({'name': name, 'refs': tips, 'worktree': path})
    return rows


def select(rows, only):
    selected = set(range(len(rows)))
    while True:
        print('\nРежим: ' + ('только worktree' if only else 'worktree + remote и локальные ветки'))
        for i, row in enumerate(rows):
            locations = ', '.join(row['refs'])
            print(f"{'[x]' if i in selected else '[ ]'} {i + 1}. {row['name']} ({locations})"
                  + (f"\n    worktree: {row['worktree']}" if row['worktree'] else ''))
        command = input('\nНомера через пробел — переключить; all/none; enter — продолжить; q — выход: ').strip()
        if command == 'q':
            return []
        if not command:
            return [row for i, row in enumerate(rows) if i in selected]
        if command in ('all', 'none'):
            selected = set(range(len(rows))) if command == 'all' else set()
            continue
        try:
            indexes = {int(n) - 1 for n in command.split()}
            if not indexes <= set(range(len(rows))):
                raise ValueError
            selected ^= indexes
        except ValueError:
            print('Введите существующие номера веток.')


def remove(row, remote, only):
    # Recheck after the interactive prompt before any mutation.
    fresh = {r['name']: r for r in snapshot(remote)}.get(row['name'])
    if fresh != row:
        raise ValueError(f"Состояние {row['name']} изменилось; запустите скрипт заново.")
    if row['worktree']:
        # No --force: Git refuses dirty/locked worktrees. Never delete their branch on failure.
        git('worktree', 'remove', '--', row['worktree'])
    if only:
        return
    remote_ref = f"refs/remotes/{remote}/{row['name']}"
    if remote_ref in row['refs']:
        oid = row['refs'][remote_ref]
        # Lease refuses deletion if the server branch changed since the fetch.
        git('push', f'--force-with-lease=refs/heads/{row["name"]}:{oid}',
            remote, f':refs/heads/{row["name"]}')
    local_ref = f"refs/heads/{row['name']}"
    if local_ref in row['refs']:
        # Recheck worktree occupancy; update-ref uses an expected OID atomically.
        if row['name'] in worktrees():
            raise ValueError(f"Ветка {row['name']} снова используется в worktree.")
        git('update-ref', '-d', local_ref, row['refs'][local_ref])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--remote', default='origin', help='remote для fetch и удаления (origin)')
    parser.add_argument('--worktrees-only', action='store_true', help='удалить только worktree, сохранить все ветки')
    args = parser.parse_args()
    if not sys.stdin.isatty():
        parser.error('Нужен интерактивный терминал для выбора и подтверждения.')
    try:
        git('rev-parse', '--git-dir')
        print(f'Обновление {args.remote}…')
        git('fetch', '--prune', '--', args.remote)
        rows = snapshot(args.remote)
        if args.worktrees_only:
            rows = [r for r in rows if r['worktree']]
        if not rows:
            print('Подходящих влитых веток нет.')
            return 0
        chosen = select(rows, args.worktrees_only)
        if not chosen:
            print('Ничего не выбрано.')
            return 0
        print('\nК удалению: ' + ', '.join(r['name'] for r in chosen))
        if input('Подтвердите удаление: введите DELETE: ') != 'DELETE':
            print('Отменено.')
            return 0
        failed = False
        for row in chosen:
            try:
                remove(row, args.remote, args.worktrees_only)
                print(f"Готово: {row['name']}")
            except (subprocess.CalledProcessError, ValueError) as exc:
                failed = True
                print(f"Ошибка {row['name']}: {getattr(exc, 'stderr', None) or exc}", file=sys.stderr)
        return int(failed)
    except (subprocess.CalledProcessError, ValueError) as exc:
        print(getattr(exc, 'stderr', None) or str(exc), file=sys.stderr)
        return 1
    except (KeyboardInterrupt, EOFError):
        print('\nОтменено.', file=sys.stderr)
        return 130


if __name__ == '__main__':
    sys.exit(main())
