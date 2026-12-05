#!/usr/bin/env python3
"""Render a bounded, evidence-labeled Mermaid view; never discovers real topology."""
import argparse
import json
from pathlib import Path
import re
import sys


def diagram(data):
    nodes = data.get('nodes', []); edges = data.get('edges', [])
    if not isinstance(nodes, list) or not 3 <= len(nodes) <= 5:
        raise ValueError('Use 3–5 nodes per view; split larger views and use prose for trivial relationships')
    ids = set(); labels = {}
    def label(value):
        if not isinstance(value, str) or not value.strip() or re.search(r'["`<>\[\]{}\\\n\r]', value):
            raise ValueError('Labels must be nonempty plain text without Mermaid delimiters')
        return value
    for node in nodes:
        nid = node.get('id')
        if not isinstance(nid, str) or not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,40}', nid) or nid in ids:
            raise ValueError('Node IDs must be unique simple identifiers')
        ids.add(nid); labels[nid] = label(node.get('label'))
    if not isinstance(edges, list) or len(edges) < 3:
        raise ValueError('Use prose for low-density relationships')
    evidence = data.get('evidence', {})
    if not isinstance(evidence, dict): raise ValueError('evidence must be an object')
    degrees = {nid: 0 for nid in ids}; seen = set(); lines = ['flowchart TD']
    for nid in labels: lines.append(f'  {nid}["{labels[nid]}"]')
    ledger = []
    for edge in edges:
        source, target = edge.get('from'), edge.get('to')
        if source not in ids or target not in ids: raise ValueError('Unknown edge endpoint')
        if (source, target) in seen: raise ValueError('Duplicate edge; consolidate its explanation')
        seen.add((source, target)); degrees[source] += 1
        text = label(edge.get('label'))
        if '|' in text: raise ValueError('Edge labels cannot contain pipes')
        basis = edge.get('basis')
        if basis not in {'observed', 'inferred', 'proposed'}: raise ValueError('Edge basis must be observed, inferred or proposed')
        ref = edge.get('evidence_id')
        if not isinstance(ref, str) or not re.fullmatch(r'[A-Za-z0-9_-]+', ref) or ref not in evidence: raise ValueError('Edge needs a simple known evidence reference')
        if not isinstance(evidence[ref], str) or not evidence[ref].strip(): raise ValueError('Evidence description required')
        lines.append(f'  {source} -->|"{basis}: {text}"| {target}')
        ledger.append(f'- {source} to {target}: {basis}; evidence {ref}.')
    if max(degrees.values()) < 2: raise ValueError('Use prose for a simple chain; reserve diagrams for branching relationships')
    text = '# Architecture topology view\n\nThis view renders supplied relationships; it does not inspect infrastructure or verify the evidence.\n\n```mermaid\n'+'\n'.join(lines)+'\n```\n\n## Relationship basis\n\n'+'\n'.join(ledger)+'\n'
    # Evidence prose is JSON-encoded in a fenced block rather than interpreted as Markdown.
    return text+'\n## Supplied evidence descriptions\n\n```json\n'+json.dumps(evidence,indent=2).replace('`','\\u0060')+'\n```\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--input',required=True);parser.add_argument('--output',required=True);args=parser.parse_args()
    try:
        text=diagram(json.loads(Path(args.input).read_text()))
        output=Path(args.output);output.parent.mkdir(parents=True,exist_ok=True)
        with output.open('x') as file:file.write(text)
        return 0
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as exc:
        print(str(exc),file=sys.stderr);return 1

if __name__=='__main__':raise SystemExit(main())
