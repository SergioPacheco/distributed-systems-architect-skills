#!/usr/bin/env python3
"""Validate structure and provenance, without claiming behavioral correctness."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import yaml


def validate(root):
    root = Path(root).resolve()
    errors = []
    def fail(message):
        errors.append(message)
    def local(path):
        candidate = (root / path).resolve()
        if not candidate.is_relative_to(root):
            raise ValueError(f'Path escapes repository: {path}')
        return candidate
    try:
        caps = json.loads((root / 'catalog/capabilities.json').read_text())['capabilities']
        skills = json.loads((root / 'catalog/skills.json').read_text())['skills']
        upstream = json.loads((root / 'UPSTREAM.json').read_text())
        originals = json.loads((root / 'catalog/originals.json').read_text())
        adaptations = json.loads((root / 'catalog/adaptations.json').read_text())
        support = json.loads((root / 'catalog/local-support.json').read_text())
    except (OSError, ValueError, KeyError) as exc:
        return [f'Cannot load registries: {exc}']
    names = [s['name'] for s in skills]
    if len(names) != len(set(names)):
        fail('Duplicate skill name')
    cap_ids = [c['id'] for c in caps]
    if len(cap_ids) != len(set(cap_ids)):
        fail('Duplicate capability id')
    actual = {p.parent.name for p in (root / 'skills').glob('*/SKILL.md')}
    if set(names) != actual:
        fail('Registry and skill directory inventory differ')
    valid_status = {'missing', 'partial', 'covered-by-design', 'evaluated', 'validated-in-Kiro'}
    for cap in caps:
        if cap['status'] not in valid_status:
            fail(f"Unknown coverage status: {cap['id']}")
        if cap['status'] in {'evaluated', 'validated-in-Kiro'} and not cap.get('evaluation_cases'):
            fail(f"Evaluated status without evidence: {cap['id']}")
        for name in cap['skills']:
            if name not in actual:
                fail(f"Unknown mapped skill: {cap['id']} -> {name}")
    for skill in skills:
        name = skill['name']
        try:
            expected = f'skills/{name}/SKILL.md'
            if skill['path'] != expected:
                fail(f'Unexpected skill path: {name}')
            text = local(skill['path']).read_text()
            if not text.startswith('---\n'):
                raise ValueError('Missing frontmatter')
            meta = yaml.safe_load(text.split('---', 2)[1])
            if meta['name'] != name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
                fail(f'Invalid/mismatched name: {name}')
            if not isinstance(meta.get('description'), str) or not 1 <= len(meta['description']) <= 1024:
                fail(f'Invalid description: {name}')
            if meta.get('description') != skill['description']:
                fail(f'Stale description in registry: {name}')
            mapped = {c['id'] for c in caps if name in c['skills']}
            if set(skill['capabilities']) != mapped or not mapped:
                fail(f'Capability mapping mismatch: {name}')
            for ref in skill['referenced_skills']:
                if ref not in actual:
                    fail(f'Unknown local reference: {name} -> {ref}')
        except (OSError, ValueError, KeyError, IndexError, yaml.YAMLError) as exc:
            fail(f'{name}: {exc}')
    sources = {s['repository']: s for s in upstream['sources']}
    adapted = {item['path']: item for item in adaptations['files']}
    if len(adapted) != len(adaptations['files']):
        fail('Duplicate adaptation path')
    tracked = set()
    for item in upstream['files']:
        try:
            path = local(item['path'])
            if item['path'] in tracked:
                fail(f"Duplicate provenance path: {item['path']}")
            tracked.add(item['path'])
            source = sources[item['source']]
            if item['commit'] != source['commit']:
                fail(f"Source commit mismatch: {item['path']}")
            change = adapted.get(item['path'])
            if change:
                if change['source_sha256'] != item['sha256'] or change['source_commit'] != item['commit']:
                    fail(f"Adaptation source mismatch: {item['path']}")
                if hashlib.sha256(local(change['source_snapshot']).read_bytes()).hexdigest() != item['sha256']:
                    fail(f"Upstream snapshot hash mismatch: {item['path']}")
                if hashlib.sha256(path.read_bytes()).hexdigest() != change['sha256']:
                    fail(f"Imported/adapted content hash mismatch: {item['path']}")
            elif hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
                fail(f"Imported content hash mismatch: {item['path']}")
        except (OSError, ValueError, KeyError) as exc:
            fail(f'Provenance: {exc}')
    if not set(adapted) <= tracked:
        fail('Adaptation points to an untracked upstream path')
    for item in support['files']:
        try:
            path = local(item['path'])
            if item['path'] in tracked:
                fail(f"Overlapping support path: {item['path']}")
            tracked.add(item['path'])
            if hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
                fail(f"Local support hash mismatch: {item['path']}")
        except (OSError, ValueError, KeyError) as exc:
            fail(f'Local support: {exc}')
    original_names = set(originals['skills'])
    for item in originals['files']:
        try:
            path = local(item['path'])
            parts = Path(item['path']).parts
            if len(parts) < 3 or parts[0] != 'skills' or parts[1] not in original_names:
                fail(f"Unexpected original file path: {item['path']}")
            if item['path'] in tracked:
                fail(f"Overlapping provenance path: {item['path']}")
            tracked.add(item['path'])
            if hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
                fail(f"Original content hash mismatch: {item['path']}")
        except (OSError, ValueError, KeyError) as exc:
            fail(f'Original provenance: {exc}')
    actual_files = {str(p.relative_to(root)) for p in (root / 'skills').rglob('*')
                    if p.is_file() and '__pycache__' not in p.parts}
    if tracked != actual_files:
        fail('Skill file inventory and provenance differ')
    for skill in skills:
        if skill['content_status'] == 'repository-original':
            if skill['name'] not in original_names or skill['source'] != originals['source']:
                fail(f"Original source registry mismatch: {skill['name']}")
            if skill.get('original_revision') != originals['revision']:
                fail(f"Original revision mismatch: {skill['name']}")
            continue
        source = sources.get(skill['source'])
        if not source or skill['name'] not in source['skills'] or skill['source_commit'] != source['commit']:
            fail(f"Source registry mismatch: {skill['name']}")
        if skill['content_status'] == 'adapted-import' and skill['path'] not in adapted:
            fail(f"Missing adaptation record: {skill['name']}")
    registered_originals = {s['name'] for s in skills if s['content_status'] == 'repository-original'}
    if registered_originals != original_names:
        fail('Original skill registry and provenance differ')
    for skill in skills:
        if skill['content_status'] not in {'repository-original', 'unmodified-import', 'adapted-import'}:
            fail(f"Unsupported content status: {skill['name']}")
        if skill['behavioral_status'] == 'preliminary-evaluated':
            if not skill.get('evaluation_results'):
                fail(f"Behavioral status without evidence: {skill['name']}")
            for result in skill.get('evaluation_results', []):
                try:
                    if not local(result).is_file():
                        fail(f"Missing evaluation result: {result}")
                except ValueError as exc:
                    fail(str(exc))
    if not (root / 'licenses').is_dir() or not list((root / 'licenses').glob('*LICENSE')):
        fail('Missing bundled license files')
    for file in root.rglob('*.md'):
        if '.git' in file.parts:
            continue
        for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)', file.read_text()):
            target = target.split('#', 1)[0]
            if not target or '://' in target or target.startswith(('mailto:', '/')):
                continue
            resolved = (file.parent / target).resolve()
            if not resolved.is_relative_to(root) or not resolved.exists():
                fail(f'Unresolved relative link: {file.relative_to(root)} -> {target}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print('PASS: catalog structure, metadata, mappings, relative links and provenance hashes. This command does not evaluate behavior or Kiro compatibility.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
