#!/usr/bin/env python3
"""Find, inspect, prepare and selectively copy architecture skills. No model or external calls."""
import argparse
import json
from pathlib import Path
import re
import shutil
import sys
import uuid

ROOT=Path(__file__).resolve().parents[1]

def catalog():return json.loads((ROOT/'catalog/skills.json').read_text())['skills']

def terms(text):
    words=re.findall(r'[a-z0-9]+',text.lower())
    return {w[:-1] if len(w)>4 and w.endswith('s') else w for w in words} - {'how','to','the','for','with','and','use','skill','can','you'}

def copy_skill(name,dest):
    shutil.copytree(ROOT/'skills'/name,dest,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);commands=p.add_subparsers(dest='command',required=True)
    listing=commands.add_parser('list');listing.add_argument('--capability');listing.add_argument('--json',action='store_true')
    search=commands.add_parser('search');search.add_argument('query');search.add_argument('--json',action='store_true')
    show=commands.add_parser('show');show.add_argument('skill')
    prep=commands.add_parser('prepare');prep.add_argument('skill');prep.add_argument('--output',required=True,type=Path);prep.add_argument('--context',type=Path)
    install=commands.add_parser('install');install.add_argument('--target',required=True,type=Path);install.add_argument('--skills',nargs='+');install.add_argument('--profile');install.add_argument('--apply',action='store_true')
    args=p.parse_args(argv);items=catalog();known={s['name']:s for s in items}
    try:
        if args.command in {'list','search'}:
            if args.command=='list':found=[s for s in items if not args.capability or args.capability in s['capabilities']]
            else:
                query=terms(args.query);ranked=[]
                for s in items:
                    title=terms(s['name']);hay=terms(s['name']+' '+s['description'])
                    matched=query & hay
                    if matched:
                        score=len(matched)*3+len(query & title)*2+(10 if query<=hay else 0)
                        ranked.append((score,s))
                found=[{**s,'search_score':score} for score,s in sorted(ranked,key=lambda x:(-x[0],x[1]['name']))[:12]]
            if args.json:print(json.dumps(found,indent=2))
            else:
                for s in found:print(s['name']+' — '+s['description'])
                print(f'\n{len(found)} skill(s). Use show or prepare for a selected skill.')
            return 0
        if args.command=='show':
            s=known.get(args.skill)
            if not s:raise ValueError('Unknown skill; use list/search')
            routes=json.loads((ROOT/'catalog/dependency-routes.json').read_text())
            alternatives={key:routes['routes'][key] for key in s.get('external_skill_references',[]) if key in routes['routes']}
            print(json.dumps({**s,'entrypoint':str(ROOT/s['path']),'usage_contract':str(ROOT/'skills'/s['name']/'references/usage-contract.md'),
                              'related_local_workflows':alternatives,'routing_limit':routes['scope']},indent=2));return 0
        if args.command=='prepare':
            if args.skill not in known:raise ValueError('Unknown skill; use list/search')
            context=args.context.read_text() if args.context else 'Describe the problem, available evidence, constraints, desired output and decision status. Unknown inputs must remain explicit.'
            if args.output.exists():raise ValueError('Output exists; choose a fresh task workspace')
            args.output.mkdir(parents=True,exist_ok=False)
            folder=args.output/'.kiro/skills'/args.skill;copy_skill(args.skill,folder)
            (args.output/'CONTEXT.md').write_text(context)
            (args.output/'TASK.md').write_text(f'# Task\n\nUse .kiro/skills/{args.skill}/SKILL.md and its local usage contract with CONTEXT.md. Produce the native artifact, evidence/assumptions, status, unresolved questions and next action. No external action is authorized by preparing this workspace.\n')
            for path in ['assets/response-template.md','assets/template.md','references/output-template.md']:
                source=folder/path
                if source.is_file():shutil.copyfile(source,args.output/'OUTPUT-TEMPLATE.md');break
            print(f'Prepared {args.skill}: {args.output}. No agent was invoked; no Kiro settings changed.');return 0
        if bool(args.skills)==bool(args.profile):raise ValueError('Choose exactly one of --skills or --profile')
        names=args.skills
        if args.profile:
            if not re.fullmatch(r'[a-z0-9-]+',args.profile):raise ValueError('Invalid profile name')
            names=json.loads((ROOT/'profiles'/(args.profile+'.json')).read_text())['skills']
        if len(set(names))!=len(names) or not set(names)<=set(known):raise ValueError('Unknown or duplicate skill selection')
        conflicts=[n for n in names if (args.target/n).exists() or (args.target/n).is_symlink()]
        preview={'mode':'apply' if args.apply else 'dry-run','target':str(args.target),'skills':names,'conflicts':conflicts,'scope':'Copies selected folders only; does not change agents, MCP settings or permissions.'}
        if conflicts:print(json.dumps(preview,indent=2));return 1
        if not args.apply:print(json.dumps(preview,indent=2));return 0
        args.target.mkdir(parents=True,exist_ok=True)
        installed=[]
        for name in names:
            copy_skill(name,args.target/name);installed.append(name)
        receipts=args.target/'skillkit-receipts';receipts.mkdir(exist_ok=True)
        receipt=receipts/(str(uuid.uuid4())+'.json')
        with receipt.open('x') as file:json.dump({**preview,'installed':installed,'host_activation':'not-tested'},file,indent=2)
        print(json.dumps({**preview,'installed':installed,'receipt':str(receipt)},indent=2));return 0
    except (OSError,ValueError,KeyError,TypeError) as exc:print(str(exc),file=sys.stderr);return 1

if __name__=='__main__':raise SystemExit(main())
