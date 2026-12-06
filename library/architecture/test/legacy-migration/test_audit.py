#!/usr/bin/env python3
"""Exercise inventory safety and reference discovery without changing source assets."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import audit


class InventorySafety(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = audit.validate(audit.build())

    def rejected(self, mutate):
        model = deepcopy(self.model)
        mutate(model)
        with self.assertRaises(ValueError):
            audit.validate(model)

    def test_missing_and_duplicate_source_rejected(self):
        self.rejected(lambda m: m['files'].pop())
        self.rejected(lambda m: m['files'].append(dict(m['files'][0])))

    def test_invalid_ownership_and_disposition_rejected(self):
        self.rejected(lambda m: m['files'][0].update(owner='missing-owner'))
        self.rejected(lambda m: m['files'][0].update(classification='delete-now'))
        self.rejected(lambda m: m['units'].append(dict(m['units'][0])))

    def test_retained_cache_sources_are_history(self):
        prefix = 'library/architecture/docs/service/reference/cache/'
        for path in ('go/solution/solution-cached-db.skill.md.txt',
                     'go/solution/adr/business-named-port-not-generic-cache.md.txt',
                     'go/example/internal/domain/services/linkcheck.go.txt', 'manifest.json'):
            self.assertEqual(audit.source_role(prefix + path), 'history-or-audit-tooling')
        self.assertEqual(audit.source_role('library/go/architecture/solutions/other.skill/adr/choice.md'), 'active-decision')

    def test_unproved_removal_rejected(self):
        self.rejected(lambda m: m['units'][0].update(retirement_ready=True))

    def test_missing_replacement_and_consumer_rejected(self):
        self.rejected(lambda m: m['units'][0].update(replacement_candidates=['library/does-not-exist.skill.md']))
        self.rejected(lambda m: m['references'][0].update(source='missing-consumer.md'))
        self.rejected(lambda m: m['references'][0].update(target='library/develop/not-a-legacy-source'))

    def test_stale_source_and_missing_root_rejected(self):
        self.rejected(lambda m: m['files'][0].update(sha256='0'*64))
        self.rejected(lambda m: m['roots'].pop())

    def test_kind_registry_candidates(self):
        candidates = audit.candidate('vp-grpc-api')
        self.assertIn('library/architecture/implementation/service/spec/vp-grpc-api.skill/vp-grpc-api.skill.md', candidates)
        self.assertIn('library/architecture/implementation/service/go/vp-grpc-api-in-go.skill/vp-grpc-api-in-go.skill.md', candidates)
        self.assertTrue(all('/implementation/service/' in path for path in candidates))

    def test_retirement_keeps_unrelated_snapshot_ids(self):
        # Removing a source keeps its path/owner slots; new archival consumers
        # do not shift unrelated roots (and make huge unrelated published diffs).
        before = deepcopy(self.model)
        removed = before['files'][0]
        owner = removed['owner']
        own_files = [f for f in before['files'] if f['owner'] == owner]
        consumers = next(u['consumers'] for u in before['units'] if u['id'] == owner)
        anchor_paths = {f['path'] for f in own_files} | set(consumers)
        anchor_order = {owner}
        with patch.object(audit, 'snapshot_anchors', return_value=(anchor_paths, anchor_order)):
            first = audit.snapshots(before)
            after = deepcopy(before)
            after['files'] = [f for f in after['files'] if f['owner'] != owner]
            after['units'] = [u for u in after['units'] if u['id'] != owner]
            after['units'][-1]['consumers'].append('library/architecture/docs/service/reference/probe/source.txt')
            second = audit.snapshots(after)
        def ids(data):
            index = json.loads(data['inventory.json'])
            paths = [p for name in index['path_tables'] for p in json.loads(data[name])['paths']]
            units = {paths[u[1]]: u[0] for name in index['shards'] for u in json.loads(data[name])['units']}
            return {p: i for i, p in enumerate(paths)}, units
        old_paths, old_units = ids(first)
        new_paths, new_units = ids(second)
        self.assertTrue(all(new_paths[p] == i for p, i in old_paths.items()))
        self.assertTrue(all(old_units[p] == i for p, i in new_units.items()))

    def test_snapshot_tables_preserve_all_ownership_and_consumers(self):
        snapshots = {name: json.loads(text) for name, text in audit.snapshots(self.model).items()}
        index = snapshots['inventory.json']
        paths = [path for table in index['path_tables'] for path in snapshots[table]['paths']]
        for table in index['path_tables']:
            self.assertEqual(paths[snapshots[table]['first_path_id']], snapshots[table]['paths'][0])
        for content in audit.snapshots(self.model).values():
            self.assertLess(len(content.encode()), 100_000)
            self.assertLess(len(content.splitlines()), 1500)
        policies = index['policies']
        files = [row for shard in index['shards'] for row in snapshots[shard]['files']]
        units = [row for shard in index['shards'] for row in snapshots[shard]['units']]
        originals = {unit['id']: unit for unit in self.model['units']}
        self.assertEqual(len(files), len(self.model['files']))
        self.assertEqual(len(units), len(originals))
        self.assertEqual(len({row[0] for row in units}), len(units))
        self.assertEqual({paths[row[0]] for row in files}, {file['path'] for file in self.model['files']})
        for row in units:
            original = originals[paths[row[1]]]
            self.assertEqual([paths[i] for i in row[6]], original['consumers'])
            self.assertEqual(policies[row[3]]['gaps'], original['gaps'])
            self.assertFalse(row[7])
        self.assertEqual(index['reference_count'], len(self.model['references']))
        self.assertEqual(index['reference_sha256'], audit.digest(self.model['references']))
        self.assertNotEqual(index['reference_sha256'], audit.digest(self.model['references'][1:]))


class ReportDependencies(unittest.TestCase):
    def test_existing_reports_and_missing_dependency(self):
        audit.check_report_links()
        with tempfile.TemporaryDirectory() as temporary:
            here = Path(temporary)
            summary = here/'anchor.md'
            summary.write_text('[missing](absent.md)')
            (here/'README.md').write_text('Readme')
            (here/'STATUS.md').write_text('Status')
            with patch.object(audit, 'SUMMARY', summary), patch.object(audit, 'HERE', here), patch.object(audit, 'ROOT', here):
                with self.assertRaisesRegex(ValueError, 'Missing report dependency'):
                    audit.check_report_links()


class ScannerDiscovery(unittest.TestCase):
    def test_links_names_imports_selections_and_owned_history(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            sources = {
                'library/angular/architecture/example.skill/example.skill.md': '---\nname: angular-example\n---\n',
                'library/angular/architecture/example.skill/adr/superseded/old.md': 'History\n',
                'library/angular/architecture/consumer.md': 'Use angular-example.\n',
                'library/common-workflow/develop/fixture-skill.skill.md': '---\nname: fixture-skill\n---\n',
                'library/architecture/docs/kinds.json': '{"kinds": []}',
                'consumer.md': '\n'.join([
                    '[skill](library/angular/architecture/example.skill/example.skill.md#goal)',
                    '[[library/angular/architecture/example.skill/example.skill|wiki]]',
                    '@import "library/angular/architecture/example.skill/example.skill.md"',
                    'A bare angular-example name.',
                    'Path library/angular/architecture/example.skill/example.skill.md',
                ]),
                'nested/consumer.md': '[relative](../library/common-workflow/develop/fixture-skill.skill.md)',
                '''test/ai-skills.yaml''': '''subpath:
  - "library/angular" # quoted ancestor
  - 'library/common-workflow'
  - library/angular # unquoted comment
''',
                '.agents/skills/generated.md': 'angular-example\n',
                'library/architecture/test/legacy-migration/ignored.md': 'angular-example\n',
            }
            for path, content in sources.items():
                target = root/path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content)
            plan = root/'plan.json'
            plan.write_text(json.dumps({'skills': {'fixture-skill': {
                'classification': 'procedure-to-migrate', 'action': 'retain', 'destination': 'proposal',
                'reason': 'fixture', 'existing_targets': [], 'gates': ['review'],
            }}}))
            with patch.object(audit, 'ROOT', root), patch.object(audit, 'PLAN', plan), \
                    patch.object(audit, 'SUMMARY', root/'summary.md'), patch.object(audit, 'tracked', return_value=list(sources)):
                model = audit.validate(audit.build())
                refs = model['references']
                self.assertTrue(any(r['source']=='library/angular/architecture/consumer.md' and 'name-mention' in r['relations'] for r in refs))
                for relation in ('markdown-link', 'wiki-link', 'import', 'name-mention', 'path-mention'):
                    self.assertTrue(any(r['source']=='consumer.md' and relation in r['relations'] for r in refs), relation)
                self.assertTrue(any(r['source']=='nested/consumer.md' and r['target'].startswith(audit.DEVELOP) for r in refs))
                for source_root in model['roots']:
                    self.assertTrue(any(r['target']==source_root and r['source']=='test/ai-skills.yaml' and 'source-selection' in r['relations'] for r in refs))
                self.assertTrue(any(r['source']=='test/ai-skills.yaml' and r['line']==4 and r['target']=='library/angular/architecture' for r in refs))
                self.assertFalse(any(r['source'].startswith(('.agents/', audit.EXCLUDE)) for r in refs))
                history = next(file for file in model['files'] if '/superseded/' in file['path'])
                self.assertEqual(history['classification'], 'history-to-preserve')
                self.assertTrue(history['owner'].endswith('/example.skill/example.skill.md'))
                # Adding a new development source without a disposition must fail closed.
                extra = audit.DEVELOP + '/unmapped.skill.md'
                (root/extra).write_text('---\nname: unmapped\n---\n')
                with patch.object(audit, 'tracked', return_value=[*sources, extra]), self.assertRaisesRegex(ValueError, 'Development mapping'):
                    audit.build()


if __name__ == '__main__':
    unittest.main(verbosity=2)
