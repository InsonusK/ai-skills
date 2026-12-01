#!/usr/bin/env python3
"""Behavioral placement/ownership guards; no real source mutations."""
from copy import deepcopy
from pathlib import Path
import json
import unittest
from unittest.mock import patch
import check as placement


class PlacementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model=json.loads(placement.MODEL.read_text())
        cls.files=placement.source_files()
        cls.result=placement.validate(cls.model,cls.files)

    def test_real_catalog_and_three_base_contexts(self):
        self.assertEqual(self.result['totals']['contexts'],42)
        self.assertEqual(len(self.result['summaries']),42)
        self.assertGreater(self.result['totals']['templates'],200)

    def test_unknown_owner_is_rejected(self):
        definition=self.model['stacks']['go']
        with self.assertRaisesRegex(placement.PlacementError,'Unknown owner'):
            placement.validate_claim({'owner':'vp-does-not-exist','path':'internal/api/http/server.go'},definition)

    def test_client_in_infrastructure_is_rejected(self):
        with self.assertRaisesRegex(placement.PlacementError,'undeclared placement'):
            placement.validate_claim({'owner':'vp-http-client','path':'internal/infrastructure/client/http.go'},self.model['stacks']['go'])

    def test_missing_delivered_evidence_is_rejected(self):
        model=deepcopy(self.model)
        model['stacks']['go']['owners']['vp-health']['required_paths'].append('internal/api/management/not-present.go')
        with self.assertRaisesRegex(placement.PlacementError,'missing delivered path'):
            placement.validate(model,self.files)

    def test_removed_real_file_cannot_be_hidden_by_cached_model(self):
        owner=self.model['stacks']['go']['owners']['vp-health']
        path=owner['required_paths'][0]
        files=self.files-{p for p in self.files if '/vp-health-in-go.skill/examples/'+path in p}
        with self.assertRaisesRegex(placement.PlacementError,'missing delivered path|documented placement'):
            placement.validate(self.model,files)

    def test_existing_template_requires_its_real_target(self):
        path='library/architecture/implementation/service/go/vp-http-client-in-go.skill/examples/internal/client/core/httpclient/client.go'
        with self.assertRaisesRegex(placement.PlacementError,'template has no own example|missing delivered path'):
            placement.validate(self.model,self.files-{path})

    def test_display_path_must_resolve_to_physical_files(self):
        # Alter both cell copies so textual equality alone would pass.
        model=deepcopy(self.model)
        rule=model['stacks']['go']['owners']['vp-health']
        rule['documented_placement']='api/nonexistent'
        real_rows=placement.placement_rows
        def changed(page):
            rows=real_rows(page)
            if page.name=='go.md':rows['vp-health']='api/nonexistent'
            return rows
        with patch.object(placement,'placement_rows',changed):
            with self.assertRaisesRegex(placement.PlacementError,'documented placement'):
                placement.validate(model,self.files)

    @staticmethod
    def claim(owner='vp-http-api',digest='same',example='one',application=False):
        return dict(owner=owner,path='shared/core.cs',digest=digest,example=example,application=application)

    def test_identical_fixed_sharing_requires_explicit_providers(self):
        a,b=self.claim(),self.claim('vp-health',example='two')
        with self.assertRaisesRegex(placement.PlacementError,'undeclared shared fixed ownership'):
            placement.collision(a,b,{})
        shared={a['path']:dict(owners=[a['owner'],b['owner']])}
        self.assertEqual(placement.collision(a,b,shared),'identical-fixed-alias')

    def test_conflicting_fixed_owners_are_rejected(self):
        a,b=self.claim(),self.claim('vp-health','different','two')
        with self.assertRaisesRegex(placement.PlacementError,'incompatible fixed-file ownership'):
            placement.collision(a,b,{a['path']:dict(owners=[a['owner'],b['owner']])})

    def test_alternative_fixtures_are_not_compared_as_coexisting_definitions(self):
        a,b=self.claim(),self.claim(digest='different',example='two')
        self.assertEqual(placement.collision(a,b,{},[frozenset(('one','two'))]),'alternative-example-mode')
        with self.assertRaisesRegex(placement.PlacementError,'undeclared alternative'):
            placement.collision(a,b,{})

    def test_application_contributions_are_not_fixed_aliases(self):
        a,b=self.claim(application=True),self.claim('vp-postgres','different','two',True)
        self.assertEqual(placement.collision(a,b,{}),'application-contributors')
        b['application']=False
        with self.assertRaisesRegex(placement.PlacementError,'fixed/application ownership'):
            placement.collision(a,b,{})

    def test_real_cross_base_application_intersections_are_visible(self):
        records=self.result['intersections']
        expected={'src/todo/service/errors.py','src/todo/service/__init__.py','internal/service/test/runner_test.go'}
        observed={path for _,path,kind,_,_ in records if kind=='application-contributors'}
        self.assertTrue(expected<=observed)

    def test_edited_elements_keep_their_original_owner(self):
        # All own-source snapshots use the base's composition root; API VPs contribute edits.
        edits=self.result['contributions']
        self.assertIn(('go','cmd/todo/main.go','base-plateau','vp-http-api','change'),edits)
        self.assertIn(('go','cmd/todo/main.go','base-plateau','vp-postgres','change'),edits)

    def assert_template_slot_collision(self,template_owners,expected):
        relative='src/Modules/Todo/Todo.Application/FixedPlacementProbe.cs'
        prefix='library/architecture/implementation/service/dotnet/'
        files=set(self.files)
        for owner in ('vp-http-client','vp-client-retry','vp-postgres','vp-unit-of-work','vp-row-version'):
            files.add(f'{prefix}{owner}-in-dotnet.skill/examples/{relative}')
        for owner in template_owners:
            files.add(f'{prefix}{owner}-in-dotnet.skill/templates/{relative}')
        actual_digest=placement.digest
        def content(path):
            if path.endswith('/'+relative):
                return 'client-fixed-body' if '/vp-http-client-' in path or '/vp-client-retry-' in path else 'store-fixed-body'
            return actual_digest(path)
        with patch.object(placement,'digest',content):
            with self.assertRaisesRegex(placement.PlacementError,expected):
                placement.validate(self.model,files)

    def test_two_new_fixed_templates_cannot_hide_in_application_slot(self):
        self.assert_template_slot_collision(('vp-http-client','vp-postgres'),'undeclared shared fixed ownership|incompatible fixed-file ownership')

    def test_fixed_template_cannot_hide_against_application_contribution(self):
        self.assert_template_slot_collision(('vp-http-client',),'fixed/application ownership collision')

    def test_component_globs_do_not_silently_match_nested_fixed_code(self):
        self.assertTrue(placement.matches('src/todo/service/errors.py',['src/todo/service/*.py']))
        self.assertFalse(placement.matches('src/todo/service/core/fixed.py',['src/todo/service/*.py']))

    def test_example_presence_does_not_promote_recorded_readiness(self):
        model=deepcopy(self.model)
        rule=model['stacks']['go']['owners']['vp-health']
        rule['state']='planned';rule['required_paths']=[]
        actual_load=json.loads
        def read(text,*args,**kwargs):
            result=actual_load(text,*args,**kwargs)
            if isinstance(result,dict) and 'variation_points' in result:
                next(v for v in result['variation_points'] if v['id']=='vp-health')['stack_status']['go']='planned'
            return result
        with patch.object(placement.json,'loads',read):
            result=placement.validate(model,self.files)
        self.assertIn(('go','vp-health','planned',1,0),result['summaries'])


    def test_partial_record_is_not_collapsed_to_planned(self):
        model=deepcopy(self.model)
        rule=model['stacks']['go']['owners']['vp-health']
        rule['state']='partial'
        actual_load=json.loads
        def read(text,*args,**kwargs):
            result=actual_load(text,*args,**kwargs)
            if isinstance(result,dict) and 'variation_points' in result:
                next(v for v in result['variation_points'] if v['id']=='vp-health')['stack_status']['go']='partial'
            return result
        with patch.object(placement.json,'loads',read):
            result=placement.validate(model,self.files)
        self.assertIn(('go','vp-health','partial',1,len(rule['required_paths'])),result['summaries'])


if __name__=='__main__':
    unittest.main()
