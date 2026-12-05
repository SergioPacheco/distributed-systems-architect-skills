import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import os
import importlib.util
ROOT=Path(__file__).resolve().parents[1]
KIT=ROOT/'scripts/skillkit.py'

def call(*args):return subprocess.run([sys.executable,str(KIT),*map(str,args)],text=True,capture_output=True)

class SkillUsabilityTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.dir=Path(self.temp.name)
    def test_search_and_capability_filter(self):
        p=call('search','worker recovery','--json');self.assertEqual(p.returncode,0)
        self.assertIn('design-worker-recovery',[x['name'] for x in json.loads(p.stdout)])
        p=call('list','--capability','CAP-06','--json');self.assertTrue(all('CAP-06' in x['capabilities'] for x in json.loads(p.stdout)))
    def test_prepare_portable_task_and_preserve_existing(self):
        target=self.dir/'task';p=call('prepare','architecture-decision-framework','--output',target)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertTrue((target/'.kiro/skills/architecture-decision-framework/LICENSE').is_file())
        (target/'CONTEXT.md').write_text('User work')
        self.assertEqual(call('prepare','architecture-decision-framework','--output',target).returncode,1)
        self.assertEqual((target/'CONTEXT.md').read_text(),'User work')
    def test_install_dry_run_does_not_write(self):
        target=self.dir/'skills';p=call('install','--target',target,'--skills','design-worker-recovery')
        self.assertEqual(p.returncode,0,p.stderr);self.assertFalse(target.exists())
    def test_selective_install_and_conflict_refusal(self):
        target=self.dir/'skills';p=call('install','--target',target,'--skills','design-worker-recovery','--apply')
        self.assertEqual(p.returncode,0,p.stderr);file=target/'design-worker-recovery/SKILL.md';file.write_text('User version')
        self.assertEqual(call('install','--target',target,'--skills','design-worker-recovery','--apply').returncode,1)
        self.assertEqual(file.read_text(),'User version')
    def test_profile_selection_and_invalid_names(self):
        p=call('install','--target',self.dir/'skills','--profile','core-discovery')
        self.assertEqual(len(json.loads(p.stdout)['skills']),5)
        self.assertEqual(call('install','--target',self.dir/'s','--profile','../../outside').returncode,1)
        self.assertEqual(call('prepare','missing-skill','--output',self.dir/'o').returncode,1)
    def test_related_workflows_are_navigation_not_equivalence(self):
        p=call('show','nfr-to-architecture-mapping');self.assertEqual(p.returncode,0,p.stderr)
        data=json.loads(p.stdout)
        self.assertIn('elicit-quality-scenarios',data['related_local_workflows']['sla-definition-workshop'])
        self.assertIn('not equivalent',data['routing_limit'])
    def test_seeded_draft_exposes_fields_without_faking_readiness(self):
        spec=importlib.util.spec_from_file_location('runtime',ROOT/'tools/artifact_runtime.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        schema=module.load_json(ROOT/'skills/design-worker-recovery/references/artifact-schema.json')
        draft=module.skeleton(schema,'Draft',seed_rows=True)
        self.assertEqual(module.validate(draft,schema),[]);self.assertTrue(module.validate(draft,schema,True))
        self.assertEqual(draft['sections']['ownership'][0]['claim'],'UNKNOWN')

class PolluterRegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.dir=Path(self.temp.name)
        (self.dir/'src').mkdir();(self.dir/'src/a test.test.ts').write_text('// fixture')
        bin=self.dir/'bin';bin.mkdir();fake=bin/'npm'
        fake.write_text('#!/bin/sh\nif [ "$POLLUTER_TEST_MODE" = fail ]; then exit 7; fi\nif [ "$POLLUTER_TEST_MODE" = pollute ]; then touch "$POLLUTER_TEST_TARGET"; fi\nexit 0\n');fake.chmod(0o755)
        self.env={**os.environ,'PATH':str(bin)+os.pathsep+os.environ.get('PATH',''),'POLLUTER_TEST_TARGET':str(self.dir/'unwanted')}
    def run_scan(self,mode,script=None,pattern='src/*.test.ts'):
        return subprocess.run(['bash',str(script or ROOT/'skills/systematic-debugging/find-polluter.sh'),'unwanted',pattern],cwd=self.dir,env={**self.env,'POLLUTER_TEST_MODE':mode},text=True,capture_output=True)
    def test_runner_failure_is_inconclusive(self):
        p=self.run_scan('fail');self.assertEqual(p.returncode,2);self.assertNotIn('No pollution observed',p.stdout)
    def test_no_matching_tests_is_inconclusive(self):
        self.assertEqual(self.run_scan('clean',pattern='absent/*.ts').returncode,2)
    def test_pollution_detected_and_space_path_preserved(self):
        p=self.run_scan('pollute');self.assertEqual(p.returncode,1);self.assertIn('a test.test.ts',p.stdout)
    def test_successful_clean_scan(self):self.assertEqual(self.run_scan('clean').returncode,0)
    def test_preexisting_pollution_is_inconclusive(self):
        (self.dir/'unwanted').write_text('existing');self.assertEqual(self.run_scan('clean').returncode,2)

if __name__=='__main__':unittest.main()
