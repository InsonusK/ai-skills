#!/usr/bin/env python3
"""Interactively remove merged branches and/or their worktrees (Python 3.9+)."""
import argparse
import curses
import math
import os
import shlex
import signal
from pathlib import Path
import subprocess
import sys
from time import sleep


PROTECTED = {'master', 'develop', 'main'}


GIT_TIMEOUT = 60.0
TIMEOUT_RETRIES = 3
RETRY_DELAY = 5


class GitTimeout(RuntimeError):
    pass


def stop_process_group(process):
    # Git can leave SSH, hooks or credential helpers holding the output pipes.
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    process.communicate()


def git_once(*args, check=True):
    command = ['git', *args]
    if args[0] in ('fetch', 'push', 'update-ref') or args[:2] == ('worktree', 'remove'):
        print(f'  → {shlex.join(command)} (timeout {GIT_TIMEOUT:g}s)', flush=True)
    process = subprocess.Popen(command, text=True, stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'},
                               start_new_session=True)
    try:
        stdout, stderr = process.communicate(timeout=GIT_TIMEOUT)
    except subprocess.TimeoutExpired:
        stop_process_group(process)
        raise GitTimeout(f'Таймаут {GIT_TIMEOUT:g} с: {shlex.join(command)}. '
                         'Результат прерванной операции может быть частичным.') from None
    except BaseException:
        stop_process_group(process)
        raise
    result = subprocess.CompletedProcess(command, process.returncode, stdout, stderr)
    if check:
        result.check_returncode()
    return result


def git(*args, check=True, retry_complete=None):
    for attempt in range(TIMEOUT_RETRIES + 1):
        try:
            return git_once(*args, check=check)
        except GitTimeout as exc:
            if attempt == TIMEOUT_RETRIES:
                raise GitTimeout(f'{exc} Исчерпаны {TIMEOUT_RETRIES} повторные попытки. '
                                 'Пакет остановлен; обновите состояние через новый запуск скрипта.') from None
            print(f'{exc} Повтор {attempt + 1}/{TIMEOUT_RETRIES} через {RETRY_DELAY} с.',
                  file=sys.stderr, flush=True)
            sleep(RETRY_DELAY)
            # A deletion may have completed before its reply was lost.
            if retry_complete is not None and retry_complete():
                print('  Удаление уже выполнено; повтор не требуется.', flush=True)
                return subprocess.CompletedProcess(['git', *args], 0, '', '')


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


BUTTONS = ('select all', 'prune all', 'prune worktree', 'quit')


def draw_text(screen, y, x, text, attr=0):
    height, width = screen.getmaxyx()
    if 0 <= y < height and x < width - 1:
        try:
            screen.addnstr(y, x, text, max(0, width - x - 1), attr)
        except curses.error:
            pass  # A resize or a wide character can hit the screen edge.


def select(screen, rows, only=False):
    """Return (selected rows, worktrees_only) after confirmation, or None."""
    screen.keypad(True)
    selected = set(range(len(rows)))
    cursor = offset = button = 0
    focus = 'list'
    message = ''
    confirming = None
    while True:
        height, width = screen.getmaxyx()
        screen.erase()
        if height < 12 or width < 72:
            draw_text(screen, 0, 0, 'Resize terminal to at least 72x12; q: quit')
            screen.refresh()
            if screen.getch() in (ord('q'), 27):
                return None
            continue
        visible = height - 8
        offset = max(0, min(offset, cursor))
        if cursor >= offset + visible:
            offset = cursor - visible + 1
        draw_text(screen, 0, 0, 'Merged branches — master / develop', curses.A_BOLD)
        draw_text(screen, 1, 0, f'Selected: {len(selected)}/{len(rows)}  |  '
                  'Arrows: move  Space: toggle  Tab: buttons  Enter: activate')
        for index in range(offset, min(len(rows), offset + visible)):
            row = rows[index]
            marker = '[x]' if index in selected else '[ ]'
            tree = f"  worktree: {row['worktree']}" if row['worktree'] else ''
            attr = curses.A_REVERSE if focus == 'list' and index == cursor else 0
            draw_text(screen, 3 + index - offset, 0,
                      f"{marker} {row['name']}{tree}", attr)
        y = height - 4
        hits = []
        x = 0
        for i, label in enumerate(BUTTONS):
            disabled = only and i == 1
            attr = curses.A_DIM if disabled else curses.A_NORMAL
            if focus == 'buttons' and button == i:
                attr |= curses.A_REVERSE
            text = f'[ {label} ]'
            draw_text(screen, y, x, text, attr)
            hits.append((x, x + len(text), i))
            x += len(text) + 2
        draw_text(screen, height - 3, 0,
                  'prune all: branches + worktrees | prune worktree: worktrees only')
        draw_text(screen, height - 2, 0, message)
        if confirming is not None:
            count = sum(1 for i in selected if not confirming or rows[i]['worktree'])
            action = 'WORKTREES ONLY' if confirming else 'REMOTE + LOCAL BRANCHES + WORKTREES'
            draw_text(screen, height - 1, 0,
                      f'Delete {count}: {action}? y: confirm / n or Esc: cancel', curses.A_BOLD)
        screen.refresh()
        key = screen.getch()
        if confirming is not None:
            if key in (ord('y'), ord('Y')):
                return ([row for i, row in enumerate(rows)
                         if i in selected and (not confirming or row['worktree'])], confirming)
            if key in (ord('n'), ord('N'), 27):
                confirming = None
            continue
        if key in (ord('q'), 27):
            return None
        if key == curses.KEY_RESIZE:
            continue
        if key in (9, curses.KEY_BTAB):
            focus = 'buttons' if focus == 'list' else 'list'
            continue
        activate = False
        if key == curses.KEY_MOUSE:
            try:
                _, mx, my, _, state = curses.getmouse()
            except curses.error:
                continue
            if not state & (curses.BUTTON1_CLICKED | curses.BUTTON1_PRESSED):
                continue
            if 3 <= my < 3 + min(visible, len(rows) - offset):
                cursor = offset + my - 3
                focus = 'list'
                selected.symmetric_difference_update({cursor})
            elif my == y:
                for left, right, i in hits:
                    if left <= mx < right:
                        focus, button, activate = 'buttons', i, True
                        break
        elif focus == 'list':
            if key in (curses.KEY_UP, curses.KEY_DOWN, curses.KEY_PPAGE, curses.KEY_NPAGE,
                       curses.KEY_HOME, curses.KEY_END):
                if key == curses.KEY_HOME:
                    cursor = 0
                elif key == curses.KEY_END:
                    cursor = len(rows) - 1
                else:
                    step = {curses.KEY_UP: -1, curses.KEY_DOWN: 1,
                            curses.KEY_PPAGE: -visible, curses.KEY_NPAGE: visible}[key]
                    cursor = max(0, min(len(rows) - 1, cursor + step))
            elif key in (ord(' '), 10, 13, curses.KEY_ENTER):
                selected.symmetric_difference_update({cursor})
        else:
            if key in (curses.KEY_LEFT, curses.KEY_RIGHT):
                button = (button + (1 if key == curses.KEY_RIGHT else -1)) % len(BUTTONS)
            elif key == curses.KEY_UP:
                focus = 'list'
            elif key in (ord(' '), 10, 13, curses.KEY_ENTER):
                activate = True
        if activate:
            if button == 3:
                return None
            if button == 0:
                selected = set() if len(selected) == len(rows) else set(range(len(rows)))
            elif button == 1 and only:
                message = 'prune all disabled by --worktrees-only.'
            elif not any(i in selected and (button == 1 or row['worktree'])
                         for i, row in enumerate(rows)):
                message = 'Nothing selected for this action.'
            else:
                confirming = button == 2
                message = ''


def tui(screen, rows, only):
    try:
        curses.curs_set(0)
        curses.mousemask(curses.BUTTON1_CLICKED | curses.BUTTON1_PRESSED)
    except curses.error:
        pass
    return select(screen, rows, only)


def remove(row, remote, only):
    # Recheck after the interactive prompt before any mutation.
    fresh = {r['name']: r for r in snapshot(remote)}.get(row['name'])
    if fresh != row:
        raise ValueError(f"Состояние {row['name']} изменилось; запустите скрипт заново.")
    if row['worktree']:
        # No --force: Git refuses dirty/locked worktrees. Never delete their branch on failure.
        git('worktree', 'remove', '--', row['worktree'],
            retry_complete=lambda: row['name'] not in worktrees()
            and not os.path.lexists(row['worktree']))
    if only:
        return
    remote_ref = f"refs/remotes/{remote}/{row['name']}"
    if remote_ref in row['refs']:
        oid = row['refs'][remote_ref]
        # Lease refuses deletion if the server branch changed since the fetch.
        git('push', f'--force-with-lease=refs/heads/{row["name"]}:{oid}',
            remote, f':refs/heads/{row["name"]}',
            retry_complete=lambda: not git('ls-remote', '--refs', remote,
                                           f'refs/heads/{row["name"]}').stdout.strip())
    local_ref = f"refs/heads/{row['name']}"
    if local_ref in row['refs']:
        # Recheck worktree occupancy; update-ref uses an expected OID atomically.
        if row['name'] in worktrees():
            raise ValueError(f"Ветка {row['name']} снова используется в worktree.")
        git('update-ref', '-d', local_ref, row['refs'][local_ref],
            retry_complete=lambda: not git('for-each-ref', '--format=%(refname)',
                                           local_ref).stdout.strip())


def prune(rows, remote, only):
    failed = False
    for index, row in enumerate(rows, 1):
        print(f"[{index}/{len(rows)}] Проверка и очистка: {row['name']}", flush=True)
        try:
            remove(row, remote, only)
            print(f"Готово: {row['name']}", flush=True)
        except GitTimeout as exc:
            print(f"Ошибка {row['name']}: {exc}", file=sys.stderr, flush=True)
            return 1
        except (subprocess.CalledProcessError, ValueError, OSError) as exc:
            failed = True
            print(f"Ошибка {row['name']}: {getattr(exc, 'stderr', None) or exc}",
                  file=sys.stderr, flush=True)
    return int(failed)


def positive_timeout(value):
    seconds = float(value)
    if not math.isfinite(seconds) or seconds <= 0:
        raise argparse.ArgumentTypeError('Таймаут должен быть конечным положительным числом секунд.')
    return seconds


def main():
    global GIT_TIMEOUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--remote', default='origin', help='remote для fetch и удаления (origin)')
    parser.add_argument('--worktrees-only', action='store_true', help='удалить только worktree, сохранить все ветки')
    parser.add_argument('--timeout', type=positive_timeout, default=60.0,
                        metavar='SECONDS', help='таймаут каждой попытки Git-команды в секундах (60)')
    args = parser.parse_args()
    GIT_TIMEOUT = args.timeout
    if not sys.stdin.isatty() or not sys.stdout.isatty():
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
        selection = curses.wrapper(tui, rows, args.worktrees_only)
        if selection is None:
            print('Отменено.')
            return 0
        chosen, only = selection
        return prune(chosen, args.remote, only)
    except (subprocess.CalledProcessError, ValueError, curses.error, GitTimeout, OSError) as exc:
        print(getattr(exc, 'stderr', None) or str(exc), file=sys.stderr)
        return 1
    except (KeyboardInterrupt, EOFError):
        print('\nОтменено.', file=sys.stderr)
        return 130


if __name__ == '__main__':
    sys.exit(main())
