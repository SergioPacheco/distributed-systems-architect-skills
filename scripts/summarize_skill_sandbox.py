#!/usr/bin/env python3
"""Collect actual per-skill task files and structural evidence; not an automatic domain grader."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('runtime',ROOT/'tools/artifact_runtime.py')
runtime=importlib.util.module_from_spec(spec);spec.loader.exec_module(runtime)

def collect(lab,output,origins=None):
    lab=Path(lab);output=Path(output)
    if output.exists():raise ValueError('Output exists; preserve the prior evaluation revision')
    registry=json.loads((ROOT/'catalog/skills.json').read_text())['skills']
    native={x['skill'] for x in json.loads((ROOT/'catalog/artifact-workflows.json').read_text())['workflows']}
    records=[];prepared=[]
    for skill in registry:
        name=skill['name'];workspace=lab/name
        files={f:(workspace/f).is_file() for f in ['normal.md','missing-information.md','counterexample.md']}
        record={'skill':name,'task_files':files,'response_files_complete':all(files.values()),
                'domain_review':'Coordinating-assistant review; not independently certified.',
                'normal_author':'not-recorded','edge_authors':{},'native_artifact':None,
                'skill_snapshot_sha256':hashlib.sha256((workspace/'.kiro/skills'/name/'SKILL.md').read_bytes()).hexdigest()}
        if origins:
            record['normal_author']='grouped-agent' if origins[name]['normal.md'] else 'coordinating-assistant-resume'
            record['edge_authors']={f:('grouped-agent' if origins[name][f] else 'coordinating-assistant-resume') for f in ['missing-information.md','counterexample.md']}
        if name in native:
            schema=runtime.load_json(ROOT/'skills'/name/'references/artifact-schema.json');candidates=[]
            for path in workspace.glob('*.json'):
                if path.name.startswith('smoke-'):continue
                try:
                    data=runtime.load_json(path)
                    if isinstance(data,dict) and data.get('artifact_type')==name and not runtime.validate(data,schema,strict=True):
                        candidates.append((path,data))
                except (ValueError,OSError):pass
            if candidates:
                path,data=candidates[0];record['native_artifact']={'source':path.name,'strict_structure':'passed',
                    'rows':sum(len(v) for v in data['sections'].values()),'domain_checks':'not executed by collector'}
            else:record['native_artifact']={'strict_structure':'no valid substantive artifact found'}
        if not record['response_files_complete']:raise ValueError('Missing task response: '+name)
        if name in native and record['native_artifact']['strict_structure']!='passed':raise ValueError('Missing native artifact: '+name)
        records.append(record);prepared.append((name,workspace,record))
    output.mkdir(parents=True,exist_ok=False)
    for name,workspace,record in prepared:
        target=output/'cases'/name;target.mkdir(parents=True)
        for path in workspace.rglob('*'):
            rel=path.relative_to(workspace)
            if not path.is_file() or '.kiro' in rel.parts or '__pycache__' in rel.parts:continue
            if 'fixture' in rel.parts and name not in {'test-driven-development','systematic-debugging','verification-before-completion'}:continue
            if path.name.startswith('smoke-') or path.name.startswith('build') or path.name=='result.json':continue
            if path.suffix not in {'.md','.json','.mmd','.svg','.txt','.py','.log'}:continue
            dest=target/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dest)
        (target/'review-record.json').write_text(json.dumps(record,indent=2)+'\n')
    summary={'scope':f'{len(records)} per-skill filesystem workspaces and three task responses each; grouped-agent and coordinating-assistant applications, not independent fresh-model runs per skill or Kiro activation.',
             'skill_count':len(records),'response_count':3*len(records),'native_artifact_count':sum(x['native_artifact'] is not None for x in records),'skills':records}
    (output/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    return summary

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--lab',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--origins',type=Path);a=p.parse_args()
    try:
        result=collect(a.lab,a.output,json.loads(a.origins.read_text()) if a.origins else None)
        print(f"Collected {result['skill_count']} skill applications and {result['response_count']} responses; domain conclusions require review.");return 0
    except (OSError,ValueError,KeyError,TypeError) as exc:print(str(exc),file=sys.stderr);return 1
if __name__=='__main__':raise SystemExit(main())
