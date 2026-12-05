import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('sandbox_collection',ROOT/'scripts/summarize_skill_sandbox.py')
collector=importlib.util.module_from_spec(spec);spec.loader.exec_module(collector)

class SandboxCollectionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.base=Path(self.temp.name)
        self.old_root=collector.ROOT;self.addCleanup(setattr,collector,'ROOT',self.old_root)
        self.repo=self.base/'repo';(self.repo/'catalog').mkdir(parents=True)
        (self.repo/'catalog/skills.json').write_text(json.dumps({'skills':[{'name':'fixture-skill'}]}))
        (self.repo/'catalog/artifact-workflows.json').write_text(json.dumps({'workflows':[]}))
        collector.ROOT=self.repo;self.lab=self.base/'lab';self.case=self.lab/'fixture-skill';(self.case/'.kiro/skills/fixture-skill').mkdir(parents=True)
        (self.case/'.kiro/skills/fixture-skill/SKILL.md').write_text('Synthetic skill snapshot')
    def test_incomplete_task_files_cannot_be_collected_as_complete(self):
        (self.case/'normal.md').write_text('Normal task')
        destination=self.base/'out'
        with self.assertRaises(ValueError):collector.collect(self.lab,destination)
        self.assertFalse(destination.exists())
    def test_collection_records_scope_without_domain_certification(self):
        for name in ['normal.md','missing-information.md','counterexample.md']:(self.case/name).write_text('Synthetic task response')
        result=collector.collect(self.lab,self.base/'out')
        self.assertEqual(result['response_count'],3)
        self.assertIn('not independent fresh-model',result['scope'])
        self.assertIn('not independently certified',result['skills'][0]['domain_review'])
    def test_existing_evaluation_is_preserved(self):
        output=self.base/'out';output.mkdir();(output/'user.md').write_text('User record')
        with self.assertRaises(ValueError):collector.collect(self.lab,output)
        self.assertEqual((output/'user.md').read_text(),'User record')

if __name__=='__main__':unittest.main()
