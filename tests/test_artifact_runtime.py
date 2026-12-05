import copy
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('artifact_runtime', ROOT / 'tools/artifact_runtime.py')
runtime = importlib.util.module_from_spec(spec); spec.loader.exec_module(runtime)
NAME = 'design-reliable-event-publication'
SCHEMA = runtime.load_json(ROOT / 'skills' / NAME / 'references/artifact-schema.json')
EXAMPLE = runtime.load_json(ROOT / 'skills' / NAME / 'assets/example.json')
WORKFLOWS = runtime.load_json(ROOT / 'catalog/artifact-workflows.json')['workflows']

class ArtifactRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.data = copy.deepcopy(EXAMPLE)

    def run_script(self, script, *args):
        return subprocess.run([sys.executable, str(script), *map(str, args)], cwd=self.dir,
                              text=True, capture_output=True)

    def test_examples_are_structurally_valid_and_render_deterministically(self):
        for item in WORKFLOWS:
            with self.subTest(item=item['skill']):
                folder = ROOT / 'skills' / item['skill']
                schema = runtime.load_json(folder / 'references/artifact-schema.json')
                data = runtime.load_json(folder / 'assets/example.json')
                self.assertEqual(runtime.validate(data, schema), [])
                self.assertEqual(runtime.render(data, schema), (folder / 'assets/example.md').read_text())

    def test_every_bundle_runs_after_copy_without_repository(self):
        for item in WORKFLOWS:
            with self.subTest(item=item['skill']):
                folder = self.dir / item['skill']
                shutil.copytree(ROOT / 'skills' / item['skill'], folder)
                script = folder / 'scripts/artifact.py'
                draft = folder / 'new-draft.json'
                self.assertEqual(self.run_script(script, 'init', '--title', 'Fixture', '--output', draft).returncode, 0)
                self.assertEqual(self.run_script(script, 'validate', '--input', draft).returncode, 0)
                self.assertEqual(self.run_script(script, 'validate', '--input', draft, '--strict').returncode, 1)
                output = folder / 'rendered.md'
                self.assertEqual(self.run_script(script, 'render', '--input', folder / 'assets/example.json', '--output', output).returncode, 0)
                self.assertEqual(output.read_text(), (folder / 'assets/example.md').read_text())

    def test_draft_does_not_fake_completeness(self):
        data = runtime.skeleton(SCHEMA, 'Draft')
        self.assertEqual(runtime.validate(data, SCHEMA), [])
        self.assertTrue(runtime.validate(data, SCHEMA, strict=True))
        self.assertFalse(data['evidence'])
        self.assertTrue(all(not rows for rows in data['sections'].values()))

    def test_unknown_evidence_reference_rejected(self):
        self.data['sections']['boundaries'][0]['evidence_ids'] = ['MISSING']
        self.assertTrue(any('unknown evidence' in e for e in runtime.validate(self.data, SCHEMA)))

    def test_fictional_artifact_cannot_claim_approval(self):
        self.data['status'] = 'approved'
        self.data['evidence'].append({'id': 'A1', 'kind': 'approval', 'source': 'Fictional', 'claim': 'Illustrative approval'})
        self.assertTrue(any('Fictional' in e for e in runtime.validate(self.data, SCHEMA)))

    def test_approval_claim_requires_approval_evidence(self):
        self.data.update(fictional=False, status='approved')
        self.assertTrue(any('approval evidence' in e for e in runtime.validate(self.data, SCHEMA)))

    def test_pass_claim_requires_execution_evidence(self):
        self.data['checks'][0]['result'] = 'pass'
        self.assertTrue(any('test-result evidence' in e for e in runtime.validate(self.data, SCHEMA)))

    def test_verified_status_requires_passing_checks(self):
        self.data.update(fictional=False, status='verified', checks=[])
        self.data['evidence'].append({'id': 'A1', 'kind': 'approval', 'source': 'Fixture', 'claim': 'Claimed approval'})
        self.assertTrue(any('nonempty passing checks' in e for e in runtime.validate(self.data, SCHEMA)))

    def test_duplicate_rows_and_extra_fields_rejected(self):
        self.data['sections']['failures'][0]['id'] = 'ROW-1'
        self.data['sections']['boundaries'][0]['unexpected'] = 'value'
        errors = runtime.validate(self.data, SCHEMA)
        self.assertTrue(any('Duplicate row' in e for e in errors))
        self.assertTrue(any('fields differ' in e for e in errors))

    def test_wrong_skill_and_malformed_inputs_rejected(self):
        self.assertTrue(runtime.validate([], SCHEMA))
        self.data['artifact_type'] = '../other'
        self.assertTrue(any('does not match' in e for e in runtime.validate(self.data, SCHEMA)))

    def test_json_duplicate_keys_rejected(self):
        file = self.dir / 'duplicate.json'
        file.write_text('{"status":"draft","status":"verified"}')
        with self.assertRaises(ValueError): runtime.load_json(file)

    def test_existing_file_is_not_overwritten(self):
        output = self.dir / 'keep.md'; output.write_text('Existing user work')
        with self.assertRaises(FileExistsError): runtime.write_new(output, 'Changed')
        self.assertEqual(output.read_text(), 'Existing user work')

    def test_markdown_input_is_escaped(self):
        self.data['title'] = '[click](https://example.test) <script> | table'
        text = runtime.render(self.data, SCHEMA)
        self.assertNotIn('[click](https://example.test)', text)
        self.assertNotIn('<script>', text)
        self.assertIn('\\| table', text)

    def test_bundle_assembly_and_provenance_index(self):
        inputs = self.dir / 'inputs'; inputs.mkdir()
        for item in WORKFLOWS:
            shutil.copyfile(ROOT / 'skills' / item['skill'] / 'assets/example.json', inputs / (item['skill'] + '.json'))
        output = self.dir / 'out'
        result = self.run_script(ROOT / 'scripts/build_architecture_case.py', '--input-dir', inputs, '--output-dir', output, '--require-all')
        self.assertEqual(result.returncode, 0, result.stderr)
        index = json.loads((output / 'index.json').read_text())
        self.assertEqual(len(index['artifacts']), len(WORKFLOWS))
        self.assertFalse(index['missing_artifact_types'])
        self.assertTrue(all(a['fictional'] for a in index['artifacts']))
        again = self.run_script(ROOT / 'scripts/build_architecture_case.py', '--input-dir', inputs, '--output-dir', output)
        self.assertEqual(again.returncode, 1)

    def test_missing_types_and_unknown_types_fail_before_writing(self):
        inputs = self.dir / 'inputs'; inputs.mkdir()
        file = inputs / 'one.json'; file.write_text(json.dumps(self.data))
        output = self.dir / 'out'
        result = self.run_script(ROOT / 'scripts/build_architecture_case.py', '--input-dir', inputs, '--output-dir', output, '--require-all')
        self.assertEqual(result.returncode, 1); self.assertFalse(output.exists())
        self.data['artifact_type'] = '../../escape'; file.write_text(json.dumps(self.data))
        result = self.run_script(ROOT / 'scripts/build_architecture_case.py', '--input-dir', inputs, '--output-dir', output)
        self.assertEqual(result.returncode, 1); self.assertFalse(output.exists())

if __name__ == '__main__':
    unittest.main()
