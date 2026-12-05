#!/usr/bin/env python3
"""Build a Markdown case bundle from local artifact JSON; no domain certification."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('artifact_runtime', ROOT / 'tools/artifact_runtime.py')
runtime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runtime)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input-dir', required=True, type=Path)
    parser.add_argument('--output-dir', required=True, type=Path)
    parser.add_argument('--strict', action='store_true')
    parser.add_argument('--require-all', action='store_true')
    args = parser.parse_args(argv)
    try:
        files = sorted(args.input_dir.glob('*.json'))
        if not files: raise ValueError('No artifact JSON inputs found')
        if args.output_dir.exists(): raise ValueError('Output directory already exists; choose a fresh revision directory')
        catalog = runtime.load_json(ROOT / 'catalog/artifact-workflows.json')
        known = {w['skill'] for w in catalog['workflows']}
        prepared = []; types = set()
        for file in files:
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', file.stem):
                raise ValueError(f'Unsafe output name derived from input: {file.name}')
            data = runtime.load_json(file); kind = data.get('artifact_type')
            if kind not in known: raise ValueError(f'Unknown artifact_type in {file.name}')
            schema = runtime.load_json(ROOT / 'skills' / kind / 'references/artifact-schema.json')
            errors = runtime.validate(data, schema, args.strict)
            if errors: raise ValueError(f'{file.name}: ' + '; '.join(errors))
            types.add(kind)
            prepared.append((file, data, runtime.render(data, schema)))
        if args.require_all and types != known:
            raise ValueError('Missing artifact types: ' + ', '.join(sorted(known - types)))
        # Validate all inputs before creating a destination; never overwrite existing work.
        args.output_dir.mkdir(parents=True, exist_ok=False)
        index = {'scope': 'Artifact assembly and structural validation only; cross-document design consistency and evidence authenticity are not verified.',
                 'strict': args.strict, 'missing_artifact_types': sorted(known - types), 'artifacts': []}
        lines = ['# Architecture artifact case bundle', '', index['scope'], '',
                 '| Artifact | Declared status | Fictional | Document |', '|---|---|---|---|']
        for file, data, markdown in prepared:
            output = file.stem + '.md'
            runtime.write_new(args.output_dir / output, markdown)
            index['artifacts'].append({'artifact_type': data['artifact_type'], 'source_file': file.name,
                                      'source_sha256': hashlib.sha256(file.read_bytes()).hexdigest(),
                                      'document': output, 'status': data['status'], 'fictional': data['fictional']})
            lines.append(f"| {runtime.escape(data['artifact_type'])} | {data['status']} | {data['fictional']} | [{output}]({output}) |")
        lines += ['', '## Missing artifact types', '', ', '.join(index['missing_artifact_types']) or 'None from the selected artifact-workflow catalog.', '',
                  'Not every project needs every artifact. Catalog completeness is not system readiness.']
        runtime.write_new(args.output_dir / 'index.json', json.dumps(index, indent=2) + '\n')
        runtime.write_new(args.output_dir / 'CASE.md', '\n'.join(lines) + '\n')
        print(f'Built {len(prepared)} documents; no domain or production verification performed.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(str(exc), file=sys.stderr); return 1

if __name__ == '__main__':
    raise SystemExit(main())
