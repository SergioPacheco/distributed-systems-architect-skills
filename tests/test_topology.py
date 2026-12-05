import copy
import importlib.util
import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'skills/design-deployment-and-connectivity'
spec=importlib.util.spec_from_file_location('topology',FOLDER/'scripts/topology.py')
topology=importlib.util.module_from_spec(spec);spec.loader.exec_module(topology)

class TopologyTests(unittest.TestCase):
    def setUp(self):self.data=json.loads((FOLDER/'assets/topology-example.json').read_text())
    def test_exact_example_render(self):self.assertEqual(topology.diagram(self.data),(FOLDER/'assets/topology-example.md').read_text())
    def test_large_view_is_rejected(self):
        self.data['nodes'].append({'id':'Extra','label':'Extra'})
        with self.assertRaises(ValueError):topology.diagram(self.data)
    def test_missing_endpoint_is_rejected(self):
        self.data['edges'][0]['to']='Absent'
        with self.assertRaises(ValueError):topology.diagram(self.data)
    def test_mermaid_injection_is_rejected(self):
        self.data['nodes'][0]['label']='Injected"] --> X'
        with self.assertRaises(ValueError):topology.diagram(self.data)
    def test_evidence_reference_is_required(self):
        self.data['edges'][0]['evidence_id']='Absent'
        with self.assertRaises(ValueError):topology.diagram(self.data)

if __name__=='__main__':unittest.main()
