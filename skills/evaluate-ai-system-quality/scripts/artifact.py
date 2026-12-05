#!/usr/bin/env python3
"""Standalone architecture artifact builder. Structural checks do not certify design or evidence."""
import argparse
import html
import json
from pathlib import Path
import re
import sys

PLACEHOLDERS = {'', 'unknown', 'tbd', 'todo', 'pending', 'not supplied', 'not provided'}
KINDS = {'observation', 'claim', 'assumption', 'proposal', 'approval', 'test-result'}


def load_json(path):
    def pairs(items):
        data = {}
        for key, value in items:
            if key in data:
                raise ValueError(f'Duplicate JSON key: {key}')
            data[key] = value
        return data
    return json.loads(Path(path).read_text(encoding='utf-8'), object_pairs_hook=pairs)


def write_new(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as file:
        file.write(text)


def skeleton(schema, title, seed_rows=False):
    data = {'schema_version': 1, 'artifact_type': schema['skill'], 'title': title,
            'status': 'draft', 'fictional': False, 'summary': 'UNKNOWN', 'context': 'UNKNOWN',
            'evidence': [], 'sections': {s['id']: [] for s in schema['sections']},
            'checks': [], 'open_questions': ['Identify missing evidence, owners and acceptance criteria.']}
    if seed_rows:
        for i, section in enumerate(schema['sections']):
            data['sections'][section['id']] = [{'id': f'ROW-{i+1}',
                **{column: 'UNKNOWN' for column in section['columns']}, 'evidence_ids': []}]
    return data


def validate(data, schema, strict=False):
    errors = []
    if not isinstance(data, dict):
        return ['Artifact must be an object']
    if data.get('schema_version') != 1 or isinstance(data.get('schema_version'), bool):
        errors.append('schema_version must be 1')
    if data.get('artifact_type') != schema['skill']:
        errors.append('artifact_type does not match this skill')
    for key in ['title', 'summary', 'context']:
        value = data.get(key)
        if not isinstance(value, str):
            errors.append(f'{key} must be a string')
        elif strict and value.strip().lower() in PLACEHOLDERS:
            errors.append(f'{key} is unresolved')
    if data.get('status') not in {'draft', 'proposed', 'approved', 'verified'}:
        errors.append('Unknown artifact status')
    if not isinstance(data.get('fictional'), bool):
        errors.append('fictional must be boolean')
    evidence = data.get('evidence')
    if not isinstance(evidence, list):
        errors.append('evidence must be a list')
        evidence = []
    kinds = {}
    for e in evidence:
        if not isinstance(e, dict) or not isinstance(e.get('id'), str) or not e['id'].strip():
            errors.append('Evidence needs a nonempty id'); continue
        eid = e['id']
        if eid in kinds: errors.append(f'Duplicate evidence id: {eid}')
        kinds[eid] = e.get('kind')
        if e.get('kind') not in KINDS: errors.append(f'Invalid evidence kind: {eid}')
        for field in ['source', 'claim']:
            if not isinstance(e.get(field), str) or not e[field].strip():
                errors.append(f'Evidence {eid} needs {field}')
            elif strict and e[field].strip().lower() in PLACEHOLDERS:
                errors.append(f'Evidence {eid} has unresolved {field}')
    def refs(record, label):
        ids = record.get('evidence_ids')
        if not isinstance(ids, list) or not all(isinstance(i, str) for i in ids):
            errors.append(f'{label} needs evidence_ids list'); return []
        for eid in ids:
            if eid not in kinds: errors.append(f'{label} has unknown evidence: {eid}')
        if strict and not ids: errors.append(f'{label} needs evidence references')
        return ids
    sections = data.get('sections')
    if not isinstance(sections, dict):
        errors.append('sections must be an object'); sections = {}
    expected = {s['id'] for s in schema['sections']}
    if set(sections) != expected: errors.append('Section inventory differs from schema')
    row_ids = set()
    for section in schema['sections']:
        rows = sections.get(section['id'])
        if not isinstance(rows, list):
            errors.append(f"Section {section['id']} must be a list"); continue
        if strict and not rows: errors.append(f"Section {section['id']} is empty")
        for row in rows:
            if not isinstance(row, dict): errors.append('Section row must be an object'); continue
            rid = row.get('id')
            if not isinstance(rid, str) or not rid.strip():
                errors.append('Section row needs a nonempty id')
            elif rid in row_ids: errors.append(f'Duplicate row id: {rid}')
            else: row_ids.add(rid)
            if set(row) != set(section['columns']) | {'id', 'evidence_ids'}:
                errors.append(f'Row {rid} fields differ from schema')
            for field in section['columns']:
                if not isinstance(row.get(field), str): errors.append(f'Row {rid} needs text field {field}')
                elif strict and row[field].strip().lower() in PLACEHOLDERS:
                    errors.append(f'Row {rid} has unresolved {field}')
            refs(row, f'Row {rid}')
    checks = data.get('checks')
    if not isinstance(checks, list): errors.append('checks must be a list'); checks = []
    check_ids = set()
    for check in checks:
        if not isinstance(check, dict): errors.append('Check must be an object'); continue
        cid = check.get('id')
        if not isinstance(cid, str) or not cid.strip() or cid in check_ids:
            errors.append('Check needs a unique nonempty id')
        else: check_ids.add(cid)
        if check.get('result') not in {'planned', 'pass', 'fail', 'inconclusive'}:
            errors.append(f'Invalid check result: {cid}')
        ids = refs(check, f'Check {cid}')
        if check.get('result') in {'pass', 'fail', 'inconclusive'} and not any(kinds.get(i) == 'test-result' for i in ids):
            errors.append(f'Executed check {cid} requires test-result evidence')
        if not isinstance(check.get('notes'), str): errors.append(f'Check {cid} needs notes')
    questions = data.get('open_questions')
    if not isinstance(questions, list) or not all(isinstance(q, str) for q in questions):
        errors.append('open_questions must be a list of strings')
    if strict and not evidence: errors.append('Evidence inventory is empty')
    if data.get('status') in {'approved', 'verified'}:
        if data.get('fictional'): errors.append('Fictional artifacts cannot claim approved or verified status')
        if 'approval' not in kinds.values(): errors.append('Approval status requires approval evidence')
    if data.get('status') == 'verified':
        if not checks or any(c.get('result') != 'pass' for c in checks if isinstance(c, dict)):
            errors.append('Verified status requires nonempty passing checks')
        if not strict:
            errors.extend(validate(data, schema, strict=True))
    return list(dict.fromkeys(errors))


def escape(value):
    text = html.escape(str(value), quote=False).replace('\\', '\\\\').replace('\n', ' / ').replace('\r', '')
    return re.sub(r'([|`\[\]!*_#])', r'\\\1', text)


def render(data, schema):
    lines = ['# ' + escape(data['title']), '', f"Artifact: `{schema['skill']}`", '',
             f"Declared status: **{data['status']}**. Fictional example: **{str(data['fictional']).lower()}**.", '',
             'This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.', '',
             '## Summary', '', escape(data['summary']), '', '## Context', '', escape(data['context']), '',
             '## Evidence', '', '| ID | Kind | Source | Claim |', '|---|---|---|---|']
    for item in data['evidence']:
        lines.append('| ' + ' | '.join(escape(item.get(k, '')) for k in ['id', 'kind', 'source', 'claim']) + ' |')
    for section in schema['sections']:
        fields = ['id'] + section['columns'] + ['evidence_ids']
        lines.extend(['', '## ' + escape(section['title']), '', '| ' + ' | '.join(fields) + ' |', '|' + '---|' * len(fields)])
        for row in data['sections'][section['id']]:
            lines.append('| ' + ' | '.join(escape(', '.join(row[f]) if f == 'evidence_ids' else row[f]) for f in fields) + ' |')
    lines.extend(['', '## Verification checks', '', '| ID | Result | Evidence | Notes |', '|---|---|---|---|'])
    for check in data['checks']:
        lines.append('| ' + ' | '.join([escape(check['id']), escape(check['result']), escape(', '.join(check['evidence_ids'])), escape(check['notes'])]) + ' |')
    lines.extend(['', '## Open questions', ''])
    lines.extend('- ' + escape(q) for q in data['open_questions'])
    unresolved = validate(data, schema, strict=True)
    lines.extend(['', '## Completeness review', '', f'{len(unresolved)} structural completeness issue(s). This count is not an architecture quality score.'])
    lines.extend('- ' + escape(e) for e in unresolved)
    return '\n'.join(lines) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    init = sub.add_parser('init'); init.add_argument('--output', required=True); init.add_argument('--title', required=True)
    init.add_argument('--seed-rows', action='store_true', help='Show field names with UNKNOWN values; strict completeness still fails')
    sub.add_parser('describe', help='Print this skill artifact field contract')
    for name in ['render', 'validate']:
        cmd = sub.add_parser(name); cmd.add_argument('--input', required=True); cmd.add_argument('--strict', action='store_true')
        if name == 'render': cmd.add_argument('--output', required=True)
        else: cmd.add_argument('--report')
    args = parser.parse_args(argv)
    schema_path = Path(__file__).resolve().parents[1] / 'references' / 'artifact-schema.json'
    try:
        schema = load_json(schema_path)
        if args.command == 'describe':
            print(json.dumps(schema, indent=2)); return 0
        if args.command == 'init':
            write_new(args.output, json.dumps(skeleton(schema, args.title, args.seed_rows), indent=2) + '\n'); return 0
        data = load_json(args.input)
        errors = validate(data, schema, strict=args.strict)
        if args.command == 'validate':
            if args.report: write_new(args.report, json.dumps({'valid': not errors, 'scope': 'structure-only; evidence authenticity not checked', 'errors': errors,
                'completeness_issues': validate(data, schema, strict=True)}, indent=2) + '\n')
        if errors:
            print('\n'.join(errors), file=sys.stderr); return 1
        if args.command == 'render': write_new(args.output, render(data, schema))
        print('PASS: artifact structure only; approval, technical correctness and evidence authenticity are not verified.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(str(exc), file=sys.stderr); return 2

if __name__ == '__main__':
    raise SystemExit(main())
