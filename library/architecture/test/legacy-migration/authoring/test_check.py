#!/usr/bin/env python3
"""Behavioral safety probes for the stage-2a review artifact, not new skill rules."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
import check


class DecisionSafety(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan=check.load(check.HERE/'decisions.json')
        cls.assets=check.load(check.HERE/'assets.json')
        check.validate(cls.plan,cls.assets)

    def reject(self, mutate):
        plan,assets=deepcopy(self.plan),deepcopy(self.assets)
        mutate(plan,assets)
        with self.assertRaises(ValueError):
            check.validate(plan,assets)

    def test_missing_skill_and_clause_fail(self):
        self.reject(lambda p,a:p['skills'].pop('solution-create'))
        self.reject(lambda p,a:p['skills']['solution-create']['rules'].pop('Always provide an Implementation folder'))

    def test_changed_source_and_clause_fail(self):
        self.reject(lambda p,a:p['skills']['solution-create'].update(source_sha256='0'*64))
        self.reject(lambda p,a:p['skills']['solution-create']['rule_sha256'].update({'Always provide an Implementation folder':'0'*64}))

    def test_invented_owner_or_anchor_fail(self):
        self.reject(lambda p,a:p['owners']['vp'].update(path='library/no-such-owner.skill.md'))
        self.reject(lambda p,a:p['owners']['vp'].update(heading='No such clause'))
        self.reject(lambda p,a:p['owners']['vp'].update(planned=True))
        self.reject(lambda p,a:p['skills']['solution-create']['rules'].update({'Always provide an Implementation folder':'missing-policy'}))

    def test_dynamic_template_asset_cannot_disappear(self):
        self.reject(lambda p,a:a['files'].pop(next(i for i,row in enumerate(a['files']) if '/templates/angular/' in row['path'])))
        self.reject(lambda p,a:a['files'].append(dict(a['files'][0])))

    def test_unproved_removal_or_acceptance_fails(self):
        self.reject(lambda p,a:p.update(status='accepted'))
        self.reject(lambda p,a:p['skills']['solution-create'].update(retirement_ready=True))
        self.reject(lambda p,a:a['files'][0].update(removal_ready=True))
        self.reject(lambda p,a:a['files'][0].update(action='delete-now'))

    def test_duplicate_json_keys_fail(self):
        with tempfile.TemporaryDirectory() as temporary:
            path=Path(temporary)/'duplicate.json'
            path.write_text('{"skills":{},"skills":{}}')
            with self.assertRaisesRegex(ValueError,'Duplicate JSON key'):
                check.load(path)

    def test_backend_templates_retire_while_current_inputs_survive(self):
        actions={row['path']:row['action'] for row in self.assets['files']}
        self.assertTrue(any('/templates/angular/' in path and action=='supported-family-dependency' for path,action in actions.items()))
        for path,action in actions.items():
            if any('/templates/'+stack+'/' in path for stack in ('go','dotnet','python')):
                self.assertEqual(action,'remove-obsolete-support')
            if '/web-service-common-variability-map/agent/' in path:
                self.assertEqual(action,'remove-obsolete-support')
        self.assertEqual(next(action for path,action in actions.items() if path.endswith('/adr/service-reference-with-cli.md')),'retain-current-reference')
        self.assertEqual(next(action for path,action in actions.items() if path.endswith('/adr/inbox-status-key-not-task-id.md')),'extract-current-dependency')
        self.assertEqual(next(action for path,action in actions.items() if path.endswith('/adr/contract-vp-realized-by-libraries.md')),'extract-current-dependency')
        self.assertEqual(next(action for path,action in actions.items() if path.endswith('/adr/multi-stack-solution-location.md')),'remove-obsolete-support')

    def test_supported_asset_requires_nonretiring_witness(self):
        def invalid(plan,assets):
            row=next(row for row in assets['files'] if row['action']=='supported-family-dependency')
            row['supported_consumers']=[]
        self.reject(invalid)
        def backend(plan,assets):
            row=next(row for row in assets['files'] if row['action']=='supported-family-dependency')
            row['supported_consumers']=['library/go/architecture/agent/README.md']
        self.reject(backend)

    def test_retiring_role_does_not_restore_script_or_adr_maintenance(self):
        for root in check.audit.RETIRED_BACKEND_ROOTS:
            for tail in ('agent/check.sh','skill/adr/choice.md','agent/data.json'):
                self.assertEqual(check.consumer_policy(root+'/'+tail,['wiki-link'])[0],'retiring-backend-consumer')
        self.assertEqual(check.consumer_policy('library/angular/architecture/README.md',['wiki-link'])[0],'supported-family')


class ConsumerEvidence(unittest.TestCase):
    def test_complete_references_and_consumer_treatments_roundtrip(self):
        plan=check.load(check.HERE/'decisions.json')
        assets=check.load(check.HERE/'assets.json')
        model=check.audit.validate(check.audit.build())
        outputs=check.evidence(plan,assets,model)
        decoded={name:json.loads(text) for name,text in outputs.items()}
        index=decoded['evidence.json']
        refs=[row for shard in index['reference_shards'] for row in decoded[shard]['rows']]
        consumers=[row for shard in index['consumer_shards'] for row in decoded[shard]['rows']]
        expected=check.references(model)
        self.assertEqual(refs,expected)
        self.assertEqual(index['reference_sha256'],check.audit.digest(expected))
        self.assertEqual({row['source'] for row in consumers},{row['source'] for row in expected})
        self.assertEqual(sum(row['reference_count'] for row in consumers),len(expected))
        self.assertTrue(all(row['category'] and row['treatment'] and row['source_sha256'] for row in consumers))
        self.assertTrue(any(row['category']=='selection-or-scope' for row in consumers))
        self.assertTrue(any(row['category']=='supported-family' and row['source'].startswith('library/angular/') for row in consumers))
        self.assertTrue(any('name-mention' in row['relations'] for row in refs))
        self.assertTrue(any('source-selection' in row['relations'] for row in refs))
        catalog=next(row for row in consumers if row['source']=='library/architecture/docs/service/catalog.json')
        self.assertEqual(catalog['category'],'canonical-catalog-input')
        self.assertEqual(set(catalog['bindings']), {'feature_reference.path','feature_reference.diagram'})
        for target in catalog['bindings'].values():
            self.assertTrue(any(row['source']==catalog['source'] and row['target']==target and 'json-path' in row['relations'] for row in refs))
        frozen=next(row for row in consumers if row['source']=='test/mermaid/scope.txt')
        self.assertEqual(frozen['category'],'historical-evidence')
        for content in outputs.values():
            self.assertLess(len(content.encode()),100_000)


if __name__=='__main__':
    unittest.main(verbosity=2)
