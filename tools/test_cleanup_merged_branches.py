"""Integration checks use disposable repositories, including a local bare remote."""
import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import time
import unittest
from unittest.mock import call, patch

spec = importlib.util.spec_from_file_location('cleanup', Path(__file__).with_name('cleanup-merged-branches.py'))
cleanup = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cleanup)


class CleanupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.previous = Path.cwd()
        root = Path(self.tmp.name)
        self.remote = root / 'remote.git'
        self.repo = root / 'repo'
        self.tree = root / 'feature tree'
        subprocess.run(['git', 'init', '--bare', str(self.remote)], check=True, capture_output=True)
        subprocess.run(['git', 'init', '-b', 'develop', str(self.repo)], check=True, capture_output=True)
        os.chdir(self.repo)
        self.git('config', 'user.email', 'test@example.com')
        self.git('config', 'user.name', 'Test')
        self.git('commit', '--allow-empty', '-m', 'base')
        self.git('branch', 'master')
        self.git('branch', 'feature')
        self.git('remote', 'add', 'origin', str(self.remote))
        self.git('push', 'origin', '--all')
        self.git('worktree', 'add', str(self.tree), 'feature')

    def tearDown(self):
        os.chdir(self.previous)
        self.tmp.cleanup()

    def git(self, *args):
        return cleanup.git(*args).stdout.strip()

    def row(self):
        return next(r for r in cleanup.snapshot('origin') if r['name'] == 'feature')

    def test_full_cleanup(self):
        cleanup.remove(self.row(), 'origin', False)
        self.assertFalse(self.tree.exists())
        self.assertEqual(self.git('branch', '--list', 'feature'), '')
        self.assertEqual(self.git('ls-remote', 'origin', 'refs/heads/feature'), '')

    def test_worktree_only_preserves_both_branches(self):
        cleanup.remove(self.row(), 'origin', True)
        self.assertFalse(self.tree.exists())
        self.assertTrue(self.git('branch', '--list', 'feature'))
        self.assertTrue(self.git('ls-remote', 'origin', 'refs/heads/feature'))

    def test_dirty_worktree_preserves_everything(self):
        (self.tree / 'untracked').write_text('keep me')
        with self.assertRaises(subprocess.CalledProcessError):
            cleanup.remove(self.row(), 'origin', False)
        self.assertTrue(self.tree.exists())
        self.assertTrue(self.git('branch', '--list', 'feature'))
        self.assertTrue(self.git('ls-remote', 'origin', 'refs/heads/feature'))

    def test_unmerged_local_tip_excludes_remote_counterpart(self):
        self.git('-C', str(self.tree), 'commit', '--allow-empty', '-m', 'unmerged')
        self.assertNotIn('feature', [r['name'] for r in cleanup.snapshot('origin')])

    def test_remote_change_rejected_by_lease(self):
        row = self.row()
        oid = self.git('commit-tree', 'HEAD^{tree}', '-p', 'HEAD', '-m', 'remote advance')
        self.git('push', 'origin', oid + ':refs/heads/server-change')
        self.git('--git-dir=' + str(self.remote), 'update-ref', 'refs/heads/feature', oid)
        with self.assertRaises(subprocess.CalledProcessError):
            cleanup.remove(row, 'origin', False)
        self.assertTrue(self.git('branch', '--list', 'feature'))
        self.assertIn(oid, self.git('ls-remote', 'origin', 'refs/heads/feature'))

    def test_changed_selection_is_rejected(self):
        row = self.row()
        self.git('-C', str(self.tree), 'commit', '--allow-empty', '-m', 'advance')
        with self.assertRaises(ValueError):
            cleanup.remove(row, 'origin', False)
        self.assertTrue(self.tree.exists())

    def test_protected_and_current_worktrees_excluded(self):
        self.assertEqual([r['name'] for r in cleanup.snapshot('origin')], ['feature'])
        os.chdir(self.tree)
        self.assertEqual(cleanup.snapshot('origin'), [])

    def test_local_only_and_remote_only(self):
        self.git('branch', 'local-only')
        self.git('push', 'origin', 'develop:refs/heads/remote-only')
        rows = {r['name']: r for r in cleanup.snapshot('origin')}
        cleanup.remove(rows['local-only'], 'origin', False)
        cleanup.remove(rows['remote-only'], 'origin', False)
        self.assertEqual(self.git('branch', '--list', 'local-only'), '')
        self.assertEqual(self.git('ls-remote', 'origin', 'refs/heads/remote-only'), '')

    def test_merged_into_either_base(self):
        self.git('checkout', 'master')
        self.git('commit', '--allow-empty', '-m', 'master only')
        self.git('branch', 'master-feature')
        self.git('push', 'origin', 'master')
        self.git('checkout', 'develop')
        self.assertIn('master-feature', [r['name'] for r in cleanup.snapshot('origin')])

    def test_locked_worktree_is_preserved(self):
        self.git('worktree', 'lock', str(self.tree))
        with self.assertRaises(subprocess.CalledProcessError):
            cleanup.remove(self.row(), 'origin', False)
        self.assertTrue(self.tree.exists())


    def test_push_timeout_kills_hook_children_and_preserves_local_branch(self):
        pid_file = Path(self.tmp.name) / 'sleep.pid'
        hook = self.repo / '.git/hooks/pre-push'
        hook.write_text('#!/bin/sh\nsleep 60 &\necho "$!" >> ' + str(pid_file) + '\nwait\n')
        hook.chmod(0o755)
        row = self.row()
        started = time.monotonic()
        with patch.object(cleanup, 'GIT_TIMEOUT', 0.5), patch.object(cleanup, 'sleep') as sleep:
            with self.assertRaises(cleanup.GitTimeout) as caught:
                cleanup.remove(row, 'origin', False)
        self.assertEqual(sleep.call_count, 3)
        self.assertEqual(sleep.call_args_list, [call(5)] * 3)
        self.assertLess(time.monotonic() - started, 5)
        self.assertIn('git push', str(caught.exception))
        self.assertFalse(self.tree.exists())
        self.assertTrue(self.git('branch', '--list', 'feature'))
        self.assertTrue(self.git('ls-remote', 'origin', 'refs/heads/feature'))
        self.assertTrue(pid_file.exists(), 'pre-push hook was not reached')
        pids = pid_file.read_text().splitlines()
        self.assertEqual(len(pids), 4)
        for pid in pids:
            state = subprocess.run(['ps', '-p', pid, '-o', 'stat='],
                                   text=True, capture_output=True, timeout=2).stdout.strip()
            self.assertTrue(not state or state.startswith('Z'), f'Child {pid} still running: {state}')

    def test_remote_deleted_before_timeout_response_is_not_deleted_twice(self):
        row = self.row()
        real_git_once = cleanup.git_once

        def lose_reply(*args, **kwargs):
            result = real_git_once(*args, **kwargs)
            if args[0] == 'push':
                raise cleanup.GitTimeout('reply lost')
            return result

        with patch.object(cleanup, 'git_once', side_effect=lose_reply) as command, \
                patch.object(cleanup, 'sleep'):
            cleanup.remove(row, 'origin', False)
        pushes = [c for c in command.call_args_list if c.args[0] == 'push']
        self.assertEqual(len(pushes), 1)
        self.assertEqual(self.git('branch', '--list', 'feature'), '')
        self.assertEqual(self.git('ls-remote', 'origin', 'refs/heads/feature'), '')

    def test_worktree_removed_before_timeout_response_is_not_removed_twice(self):
        row = self.row()
        real_git_once = cleanup.git_once

        def lose_reply(*args, **kwargs):
            result = real_git_once(*args, **kwargs)
            if args[:2] == ('worktree', 'remove'):
                raise cleanup.GitTimeout('reply lost')
            return result

        with patch.object(cleanup, 'git_once', side_effect=lose_reply) as command, \
                patch.object(cleanup, 'sleep'):
            cleanup.remove(row, 'origin', True)
        removals = [c for c in command.call_args_list if c.args[:2] == ('worktree', 'remove')]
        self.assertEqual(len(removals), 1)
        self.assertFalse(self.tree.exists())
        self.assertTrue(self.git('branch', '--list', 'feature'))

    def test_local_branch_deleted_before_timeout_response_is_not_deleted_twice(self):
        row = self.row()
        real_git_once = cleanup.git_once

        def lose_reply(*args, **kwargs):
            result = real_git_once(*args, **kwargs)
            if args[:2] == ('update-ref', '-d'):
                raise cleanup.GitTimeout('reply lost')
            return result

        with patch.object(cleanup, 'git_once', side_effect=lose_reply) as command, \
                patch.object(cleanup, 'sleep'):
            cleanup.remove(row, 'origin', False)
        removals = [c for c in command.call_args_list if c.args[:2] == ('update-ref', '-d')]
        self.assertEqual(len(removals), 1)
        self.assertEqual(self.git('branch', '--list', 'feature'), '')

    def test_remote_advanced_during_retry_is_preserved(self):
        row = self.row()
        oid = self.git('commit-tree', 'HEAD^{tree}', '-p', 'HEAD', '-m', 'remote advance')
        self.git('push', 'origin', oid + ':refs/heads/server-change')
        real_git_once = cleanup.git_once
        pushes = []

        def timeout_first_push(*args, **kwargs):
            if args[0] == 'push':
                pushes.append(args)
                if len(pushes) == 1:
                    raise cleanup.GitTimeout('timeout')
            return real_git_once(*args, **kwargs)

        def advance_remote(_):
            self.git('--git-dir=' + str(self.remote), 'update-ref', 'refs/heads/feature', oid)

        with patch.object(cleanup, 'git_once', side_effect=timeout_first_push), \
                patch.object(cleanup, 'sleep', side_effect=advance_remote):
            with self.assertRaises(subprocess.CalledProcessError):
                cleanup.remove(row, 'origin', False)
        self.assertEqual(len(pushes), 2)
        self.assertTrue(self.git('branch', '--list', 'feature'))
        self.assertIn(oid, self.git('ls-remote', 'origin', 'refs/heads/feature'))

    def test_timeout_on_sixth_branch_stops_batch(self):
        rows = [dict(self.row(), name=f'branch-{i}') for i in range(8)]
        with patch.object(cleanup, 'remove', side_effect=[None] * 5 + [cleanup.GitTimeout('timeout')]) as remove:
            self.assertEqual(cleanup.prune(rows, 'origin', False), 1)
        self.assertEqual(remove.call_count, 6)

    def test_no_timeout_allows_remaining_branches_after_known_error(self):
        rows = [self.row(), dict(self.row(), name='second')]
        with patch.object(cleanup, 'remove', side_effect=[ValueError('dirty'), None]) as remove:
            self.assertEqual(cleanup.prune(rows, 'origin', False), 1)
        self.assertEqual(remove.call_count, 2)


class Screen:
    def __init__(self, keys, size=(14, 100)):
        self.keys = iter(keys)
        self.size = size
        self.frames = []

    def keypad(self, value):
        pass

    def getmaxyx(self):
        return self.size

    def erase(self):
        self.frames.append([])

    def addnstr(self, y, x, text, count, attr):
        self.frames[-1].append((y, text[:count]))

    def refresh(self):
        pass

    def getch(self):
        return next(self.keys)


class TuiTests(unittest.TestCase):
    def setUp(self):
        self.rows = [{'name': f'branch-{i}', 'worktree': f'/tmp/tree-{i}' if i % 2 else None,
                      'refs': {}} for i in range(30)]
        self.c = cleanup.curses

    def test_arrows_toggle_and_prune_all(self):
        screen = Screen([self.c.KEY_DOWN, ord(' '), 9, self.c.KEY_RIGHT, 10, ord('y')])
        chosen, only = cleanup.select(screen, self.rows)
        self.assertFalse(only)
        self.assertEqual(chosen, [r for i, r in enumerate(self.rows) if i != 1])

    def test_prune_worktree_only(self):
        screen = Screen([9, self.c.KEY_RIGHT, self.c.KEY_RIGHT, 10, ord('y')])
        chosen, only = cleanup.select(screen, self.rows)
        self.assertTrue(only)
        self.assertEqual(chosen, [r for r in self.rows if r['worktree']])

    def test_select_all_toggle_and_empty_action(self):
        screen = Screen([9, 10, self.c.KEY_RIGHT, 10, self.c.KEY_LEFT, 10,
                         self.c.KEY_RIGHT, 10, ord('y')])
        self.assertEqual(cleanup.select(screen, self.rows), (self.rows, False))
        self.assertTrue(any('Nothing selected' in text for frame in screen.frames for _, text in frame))

    def test_confirmation_cancel_and_quit_button(self):
        screen = Screen([9, self.c.KEY_RIGHT, 10, ord('n'),
                         self.c.KEY_RIGHT, self.c.KEY_RIGHT, 10])
        self.assertIsNone(cleanup.select(screen, self.rows))

    def test_scroll_to_last_row_and_resize(self):
        screen = Screen([self.c.KEY_END, self.c.KEY_RESIZE, ord(' '), 9,
                         self.c.KEY_RIGHT, 10, ord('y')])
        self.assertEqual(cleanup.select(screen, self.rows), (self.rows[:-1], False))
        self.assertTrue(any('branch-29' in text for frame in screen.frames for _, text in frame))

    def test_small_terminal_can_quit(self):
        self.assertIsNone(cleanup.select(Screen([ord('q')], (5, 20)), self.rows))

    def test_worktrees_only_cannot_prune_branches(self):
        screen = Screen([9, self.c.KEY_RIGHT, 10, ord('y'), ord('q')])
        self.assertIsNone(cleanup.select(screen, self.rows, True))
        self.assertTrue(any('disabled' in text for frame in screen.frames for _, text in frame))

    def test_mouse_toggle_and_button(self):
        screen = Screen([self.c.KEY_MOUSE, self.c.KEY_MOUSE, ord('y')])
        with patch.object(self.c, 'getmouse', side_effect=[
                (0, 3, 3, 0, self.c.BUTTON1_CLICKED),
                (0, 20, 10, 0, self.c.BUTTON1_CLICKED)]):
            self.assertEqual(cleanup.select(screen, self.rows), (self.rows[1:], False))


class RetryTests(unittest.TestCase):
    def test_success_after_three_retries(self):
        result = subprocess.CompletedProcess(['git', 'fetch'], 0, 'done', '')
        with patch.object(cleanup, 'git_once', side_effect=[cleanup.GitTimeout('timeout')] * 3 + [result]) as once, \
                patch.object(cleanup, 'sleep') as sleep:
            self.assertIs(cleanup.git('fetch', 'origin'), result)
        self.assertEqual(once.call_count, 4)
        self.assertEqual(sleep.call_args_list, [call(5)] * 3)

    def test_command_error_does_not_retry(self):
        with patch.object(cleanup, 'git_once', side_effect=subprocess.CalledProcessError(1, ['git'])) as once, \
                patch.object(cleanup, 'sleep') as sleep:
            with self.assertRaises(subprocess.CalledProcessError):
                cleanup.git('fetch', 'origin')
        self.assertEqual(once.call_count, 1)
        sleep.assert_not_called()

    def test_cancel_during_retry_delay_does_not_start_another_attempt(self):
        with patch.object(cleanup, 'git_once', side_effect=cleanup.GitTimeout('timeout')) as once, \
                patch.object(cleanup, 'sleep', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                cleanup.git('fetch', 'origin')
        self.assertEqual(once.call_count, 1)


class TimeoutArgumentTests(unittest.TestCase):
    def test_finite_positive_timeout(self):
        self.assertEqual(cleanup.positive_timeout('2.5'), 2.5)
        for value in ('0', '-1', 'nan', 'inf'):
            with self.subTest(value=value), self.assertRaises(cleanup.argparse.ArgumentTypeError):
                cleanup.positive_timeout(value)


if __name__ == '__main__':
    unittest.main()
