import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validate_catalog', ROOT / 'scripts/validate_catalog.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class CatalogValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'fixture'
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns('.git', '__pycache__'))

    def edit_json(self, path, change):
        file = self.root / path
        data = json.loads(file.read_text())
        change(data)
        file.write_text(json.dumps(data))

    def test_valid_catalog(self):
        self.assertEqual(module.validate(self.root), [])

    def test_import_tampering_is_rejected(self):
        file = next((self.root / 'skills').glob('*/SKILL.md'))
        file.write_text(file.read_text() + '\nChanged text.\n')
        self.assertTrue(any('hash mismatch' in e for e in module.validate(self.root)))

    def test_unknown_mapping_is_rejected(self):
        self.edit_json('catalog/capabilities.json', lambda d: d['capabilities'][0]['skills'].append('missing-skill'))
        self.assertTrue(any('Unknown mapped skill' in e for e in module.validate(self.root)))

    def test_unjustified_evaluated_status_is_rejected(self):
        self.edit_json('catalog/capabilities.json', lambda d: d['capabilities'][0].update(status='evaluated', evaluation_cases=[]))
        self.assertTrue(any('without evidence' in e for e in module.validate(self.root)))

    def test_path_escape_is_rejected(self):
        self.edit_json('UPSTREAM.json', lambda d: d['files'][0].update(path='../outside'))
        self.assertTrue(any('escapes repository' in e for e in module.validate(self.root)))

    def test_untracked_import_is_rejected(self):
        (self.root / 'skills' / 'ai-system-architecture' / 'untracked.txt').write_text('extra')
        self.assertTrue(any('file inventory' in e for e in module.validate(self.root)))

    def test_original_tampering_is_rejected(self):
        file = self.root / 'skills/discover-architecture-problem/references/output-template.md'
        file.write_text(file.read_text() + '\nChanged template.\n')
        self.assertTrue(any('Original content hash mismatch' in e for e in module.validate(self.root)))

    def test_original_revision_mismatch_is_rejected(self):
        def mutate(data):
            original = next(s for s in data['skills'] if s['content_status'] == 'repository-original')
            original['original_revision'] = 'incorrect-revision'
        self.edit_json('catalog/skills.json', mutate)
        self.assertTrue(any('Original revision mismatch' in e for e in module.validate(self.root)))

    def test_behavioral_status_needs_result(self):
        def mutate(data):
            data['skills'][0].update(behavioral_status='preliminary-evaluated', evaluation_results=[])
        self.edit_json('catalog/skills.json', mutate)
        self.assertTrue(any('Behavioral status without evidence' in e for e in module.validate(self.root)))

    def test_missing_result_is_rejected(self):
        def mutate(data):
            data['skills'][0].update(behavioral_status='preliminary-evaluated', evaluation_results=['evaluations/results/absent.md'])
        self.edit_json('catalog/skills.json', mutate)
        self.assertTrue(any('Missing evaluation result' in e for e in module.validate(self.root)))

if __name__ == '__main__':
    unittest.main()
