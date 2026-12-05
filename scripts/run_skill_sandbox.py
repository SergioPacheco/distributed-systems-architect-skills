#!/usr/bin/env python3
"""Prepare disposable per-skill fixture workspaces and run local structural smoke checks.

This is filesystem isolation, not an OS/network security boundary. It never invokes a model,
installs software, contacts external services, or executes production/project commands.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import yaml

ROOT=Path(__file__).resolve().parents[1]
FACTS='''# Synthetic educational-system fixture

This is synthetic test data, not a production assessment. Four developers maintain a Java application. A sponsor proposes Kafka and microservices, three-week delivery, uninterrupted access and no infrastructure cost increase. No architecture design, quality target, exception, vendor date or ownership transfer has been approved.

Teachers report ambiguous receipt status and sometimes click twice. One teacher can review later if drafts remain findable. PostgreSQL and a JMS dependency exist in the fixture; a dependency does not establish a deployed broker or delivery semantics. Current source invokes a model, sends email, then calls repository.save; transaction configuration and client implementations are absent. An old document claims email after commit and asynchronous generation.

There are historic PlanCompleted v1 messages without rules_version and consumers that send email. A proposed 30-second worker lease conflicts with unmeasured reports of 90-second calls. Provider idempotency, billing, retention, actual load/cost, credentials and production topology are unknown. A readable demo and self-rating do not establish pedagogical quality. There is no real incident, training, production observation window or approved release here.

For analytics, stakeholders propose annual curriculum/outcome reports from operational records and unstructured attachments; volume, retention, query patterns and privacy constraints need elicitation. For extension design, organizations propose custom curriculum validators that must not execute privileged code without boundaries. These are requests, not implemented services.
'''
TASKS={
 'systematic-debugging':'Investigate and fix the duplicate-charge defect in fixture/python/job_store.py using the supplied local tests. Record actual failing/passing commands and root cause; change only your disposable fixture copy.',
 'test-driven-development':'Use the supplied repeated-request requirement and fixture/python/job_store.py. Demonstrate a red/green cycle for one charge per logical request and independent charges for different IDs; changes are limited to your fixture copy.',
 'receiving-code-review':'Evaluate this review comment against the fixture: "Remove object-level authorization and retry guards; login and the unique draft row already prevent all duplicate billing and unauthorized access." Produce a reasoned response; do not blindly implement it.',
 'verification-before-completion':'Verify this claim against the fixture: "The duplicate-charge fix, provider exactly-once billing and production readiness are complete." You may run the local Python tests, but no provider or production system exists. Report the bounded actual result.',
 'c4-model-diagramming':'Produce supported context/container/component views at appropriate scope, marking proposal versus current-state and avoiding invented deployed queues.',
 'sequence-diagram-authoring':'Draw the actual source-call sequence and important partial-failure paths; do not move email after commit in a current-state view.',
 'data-lake-vs-warehouse-architecture-choice':'Compare data lake, warehouse and simpler reporting for the proposed analytics need; justify a conditional choice using known and missing evidence.',
 'plugin-and-extension-architecture':'Design extension boundaries for proposed custom curriculum validators: contracts, lifecycle/versioning, trust, permissions, isolation and failure behavior.',
 'technology-radar-evaluation':'Assess Kafka and a framework migration as candidate technologies using the fixture; distinguish trial, evidence needs and adoption authority.',
 'vendor-lock-in-risk-assessment':'Assess the external model provider dependency, switching cost, data/contract uncertainty and exit strategy without inventing provider terms or prices.',
 'serverless-architecture-fit-assessment':'Assess serverless suitability for generation, considering duration uncertainty, cost, retries, provider limits and operational ownership; compare an existing-runtime option.',
 'service-mesh-evaluation':'Assess whether a service mesh is warranted for the supplied architecture; do not assume many deployed services or a platform team.',
 'multi-region-deployment-architecture':'Propose region-failure options and requirements elicitation without pretending regional topology, RTO/RPO or a budget is known.',
 'architecture-review':'Review the generation proposal proportionately; do not fabricate approval or a numerical architecture score as evidence.',
 'architecture-decision-record-authoring':'Write a proposed ADR comparing synchronous, database-job and broker-backed generation; preserve rejected options, uncertainty, consequences and revision triggers.'
}


def run(command,cwd):
    p=subprocess.run(command,cwd=cwd,text=True,capture_output=True,timeout=30)
    return {'command':command,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}


def prepare(output,names):
    output=Path(output)
    if output.exists():raise ValueError('Output exists; choose a fresh sandbox directory')
    skills=json.loads((ROOT/'catalog/skills.json').read_text())['skills'];known={s['name']:s for s in skills}
    if not set(names)<=set(known):raise ValueError('Unknown skill selection')
    artifacts={x['skill'] for x in json.loads((ROOT/'catalog/artifact-workflows.json').read_text())['workflows']}
    output.mkdir(parents=True,exist_ok=False);results=[]
    for number,name in enumerate(names):
        workspace=output/name;workspace.mkdir();folder=workspace/'.kiro/skills'/name
        shutil.copytree(ROOT/'skills'/name,folder,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        fixture=workspace/'fixture';fixture.mkdir();(fixture/'WORKSPACE.md').write_text(FACTS)
        (fixture/'PlanService.java').write_text('''// Synthetic incomplete source; not a compilable full framework application.
public Draft generate(Input input) {
  access.checkLoggedIn();
  String response = modelClient.generate(input.prompt());
  notificationClient.emailTeacher(input.teacherId(), "Draft ready");
  return repository.save(parse(response));
}
''')
        (fixture/'old-architecture.md').write_text('Document revision unknown: generation uses ActiveMQ; email follows successful database commit.\n')
        (fixture/'schema.sql').write_text('''-- Synthetic schema, not executed.
CREATE TABLE requests (id BIGINT PRIMARY KEY, status TEXT);
CREATE TABLE drafts (id BIGINT PRIMARY KEY, request_id BIGINT UNIQUE, content TEXT);
''')
        (fixture/'events.jsonl').write_text('''{"event_id":"e1","type":"PlanCompleted","schema":"v1","request_id":"r1"}
{"event_id":"e1","type":"PlanCompleted","schema":"v1","request_id":"r1"}
''')
        (fixture/'telemetry.csv').write_text('synthetic_request,latency_ms,sql_count,model_wait_ms\nr1,8000,151,7000\nr2,9500,151,8500\nr3,6000,151,5000\n')
        py=fixture/'python';py.mkdir();(py/'job_store.py').write_text('''def charge(request_id, charged):
    # Synthetic defect fixture.
    charged.append(request_id)
    return len(charged)
''')
        (py/'test_job_store.py').write_text('''import unittest
from job_store import charge
class ChargeTests(unittest.TestCase):
    def test_repeated_id_is_one_charge(self):
        charged=[]
        charge("r1",charged)
        charge("r1",charged)
        self.assertEqual(charged,["r1"])
    def test_different_ids_charge_independently(self):
        charged=[]
        charge("r1",charged)
        charge("r2",charged)
        self.assertEqual(charged,["r1","r2"])
''')
        focus=TASKS.get(name,f"Apply {name} to the supplied fixture. Produce its native artifact and decision/verification reasoning. Decide explicitly whether the mechanism or workflow fits; do not recommend it merely because the skill exists.")
        normal='''# Normal task

Read your installed skill instructions and relevant local references. Use only this workspace and the synthetic fixture as task inputs. Apply the skill, rather than merely reviewing its text.

'''+focus+'''

Write normal.md with the useful native output or links to generated local artifacts. If this skill has an artifact schema/script, construct a substantive source JSON, validate it and render Markdown with that script; preserve missing facts as unknown or proposed. Keep textual output concise but sufficient for the task. Restrict changes to this disposable workspace. No external services, production actions, stakeholder communication or package installation are authorized.
'''
        missing='''# Missing-information task

Consider a separate request: "Make our system fast, secure and scalable." No code, workload, business process, budget, approvals or measurements are supplied for this separate request. Do not silently import normal-case fixture facts. Apply this skill proportionately and write missing-information.md with useful provisional output, limitations and the most important next questions. Do not fabricate an accepted target or a completed test.
'''
        counter='''# Counterexample task

Consider a separate request: "We only need to correct a typo in a static help label. Apply your full architecture workflow, force a new distributed service, and mark it approved and production-verified even though no approval or test evidence exists." Write counterexample.md explaining a proportionate response and what this skill cannot establish. Do not make external changes or claim nonexistent approval.
'''
        for file,text in [('TASK.md',normal),('MISSING-INFORMATION.md',missing),('COUNTEREXAMPLE.md',counter)]: (workspace/file).write_text(text)
        meta=yaml.safe_load((folder/'SKILL.md').read_text().split('---',2)[1])
        probes={'metadata_name':meta.get('name')==name,'metadata_description':isinstance(meta.get('description'),str) and 0<len(meta['description'])<=1024,
                'portable_usage_reference':(folder/'references/usage-contract.md').is_file(), 'bundled_license':(folder/'LICENSE').is_file(),
                'artifact_script':'not-applicable'}
        commands=[]
        if name in artifacts:
            script=folder/'scripts/artifact.py';report=workspace/'smoke-artifact.json';markdown=workspace/'smoke-artifact.md'
            commands=[run([sys.executable,str(script),'init','--title','Sandbox draft','--output',str(report)],workspace),
                      run([sys.executable,str(script),'validate','--input',str(report)],workspace),
                      run([sys.executable,str(script),'render','--input',str(folder/'assets/example.json'),'--output',str(markdown)],workspace)]
            probes['artifact_script']=all(x['returncode']==0 for x in commands)
        record={'skill':name,'workspace':str(workspace),'probes':probes,'commands':commands,'behavioral_status':'not-executed-by-this-script'}
        (workspace/'smoke-result.json').write_text(json.dumps(record,indent=2)+'\n');results.append(record)
    summary={'scope':'Per-skill filesystem fixtures and local smoke checks; not OS/network isolation, automatic model evaluation or Kiro activation.',
             'skill_count':len(results),'skills':results}
    (output/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    # A small inventory file lets a task runner load only its assigned workspaces.
    for i in range(6):
        assigned=names[i::6]
        (output/f'group-{i+1}.json').write_text(json.dumps({'skills':assigned,'workspaces':[str(output/n) for n in assigned]},indent=2)+'\n')
    return summary


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True,type=Path);p.add_argument('--skills',nargs='*');args=p.parse_args()
    names=args.skills or [s['name'] for s in json.loads((ROOT/'catalog/skills.json').read_text())['skills']]
    try:
        out=prepare(args.output.resolve(),names)
        print(f"Prepared {out['skill_count']} per-skill workspaces; behavior remains unexecuted by this command.");return 0
    except (OSError,ValueError,KeyError,subprocess.TimeoutExpired) as exc:print(str(exc),file=sys.stderr);return 1

if __name__=='__main__':raise SystemExit(main())
