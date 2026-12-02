"""Integration checks use disposable repositories, including a local bare remote."""
import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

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

    def test_checkbox_toggle(self):
        rows = [self.row(), dict(self.row(), name='second')]
        with patch('builtins.input', side_effect=['1', '']):
            self.assertEqual(cleanup.select(rows, False), [rows[1]])


if __name__ == '__main__':
    unittest.main()
