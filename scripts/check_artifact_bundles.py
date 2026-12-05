#!/usr/bin/env python3
"""Check standalone bundle integrity and examples without certifying architecture."""
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('artifact_runtime', ROOT / 'tools/artifact_runtime.py')
runtime = importlib.util.module_from_spec(spec); spec.loader.exec_module(runtime)


def check(root=ROOT):
    root = Path(root); errors = []
    catalog = runtime.load_json(root / 'catalog/artifact-workflows.json')
    source = (root / 'tools/artifact_runtime.py').read_bytes()
    seen = set()
    for workflow in catalog['workflows']:
        name = workflow['skill']
        if name in seen: errors.append(f'Duplicate artifact workflow: {name}')
        seen.add(name)
        folder = root / 'skills' / name
        for path in ['SKILL.md', 'LICENSE', 'references/artifact-schema.json', 'references/design-checklist.md',
                     'assets/template.md', 'assets/example.json', 'assets/example.md', 'scripts/artifact.py']:
            if not (folder / path).is_file(): errors.append(f'Missing bundle file: {name}/{path}')
        try:
            schema = runtime.load_json(folder / 'references/artifact-schema.json')
            if schema.get('skill') != name: errors.append(f'Schema owner mismatch: {name}')
            section_ids = [s['id'] for s in schema['sections']]
            if len(section_ids) != len(set(section_ids)): errors.append(f'Duplicate schema section: {name}')
            if (folder / 'scripts/artifact.py').read_bytes() != source: errors.append(f'Runtime copy differs: {name}')
            example = runtime.load_json(folder / 'assets/example.json')
            errors.extend(f'{name}: {e}' for e in runtime.validate(example, schema))
            if not example['fictional'] or example['status'] != 'proposed': errors.append(f'Example scope is not fictional/proposed: {name}')
            if runtime.render(example, schema) != (folder / 'assets/example.md').read_text():
                errors.append(f'Stale rendered example: {name}')
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f'{name}: {exc}')
    return errors

if __name__ == '__main__':
    errors = check()
    if errors: print('\n'.join(errors), file=sys.stderr)
    else: print('PASS: standalone resources, runtime copies and 22 rendered examples; domain behavior not certified.')
    raise SystemExit(bool(errors))
