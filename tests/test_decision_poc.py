import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/'skills/validate-architecture-hypotheses/scripts/rate_limit_poc.py'
spec=importlib.util.spec_from_file_location('poc',PATH);poc=importlib.util.module_from_spec(spec);spec.loader.exec_module(poc)
class AdmissionTests(unittest.TestCase):
    def test_boundary_distinguishes_fixed_from_rolling(self):
        out=poc.simulate([999]*5+[1000]*5)
        self.assertEqual(sum(out['fixed-window']),10)
        self.assertEqual(sum(out['sliding-log']),5)
        self.assertEqual(sum(out['token-bucket']),5)
    def test_sliding_interval_excludes_exactly_one_second_ago(self):
        self.assertEqual(poc.simulate([0,999,1000],1)['sliding-log'],[True,False,True])
    def test_token_burst_then_refill(self):
        self.assertEqual(poc.simulate([0,0,0,499,500],2)['token-bucket'],[True,True,False,False,True])
    def test_token_bucket_is_not_strict_rolling_window(self):
        out=poc.simulate([0]*5+[200,400,600,800])
        self.assertEqual(sum(out['sliding-log']),5)
        self.assertEqual(sum(out['token-bucket']),9)
    def test_empty(self):
        self.assertTrue(all(not flags for flags in poc.simulate([]).values()))
    def test_invalid_inputs(self):
        for times,limit in [([-1],5),([10,0],5),([1.5],5),([True],5),([0],0),([0],True)]:
            with self.subTest(times=times,limit=limit),self.assertRaises(ValueError):poc.simulate(times,limit)
    def test_cli_creates_evidence_and_preserves_existing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'result.json'
            args=[sys.executable,str(ROOT/'scripts/rate_limit_poc.py'),'--output',str(out)]
            self.assertEqual(subprocess.run(args,capture_output=True).returncode,0)
            before=out.read_bytes();self.assertIn('results',json.loads(before))
            self.assertEqual(subprocess.run(args,capture_output=True).returncode,1)
            self.assertEqual(before,out.read_bytes())
    def test_portable_folder_execution(self):
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)/'skill';shutil.copytree(PATH.parent.parent,folder)
            p=subprocess.run([sys.executable,str(folder/'scripts/rate_limit_poc.py'),'--output',str(Path(tmp)/'e.json')],capture_output=True)
            self.assertEqual(p.returncode,0,p.stderr)
if __name__=='__main__':unittest.main()
