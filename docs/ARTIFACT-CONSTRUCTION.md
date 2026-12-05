# Architecture artifact construction guide

## Purpose

Construct reviewable architecture deliverables from actual project evidence. The toolkit creates documents and checks their structure; humans and appropriate technical tests must establish that decisions, controls and implementation work. A generated artifact is not an approval.

## What is delivered

22 original standalone artifact workflows fill every currently listed candidate gap in CAP-04–08, CAP-10–16 and the new CAP-17–18 responsibilities. They complement the five original discovery workflows and 60 source-based skills. The current repository contains 87 skills. Coverage of the defined topics is implemented as procedures; broader behavioral, specialist, Kiro and production validation remains incomplete.

Each package has `SKILL.md`, `scripts/artifact.py`, `references/artifact-schema.json`, `references/design-checklist.md`, `assets/template.md`, a populated fictional JSON example, its rendered Markdown, standalone MIT license and optional OpenAI UI metadata. The deployment package also constructs a bounded Mermaid topology; the Java package includes an uncompiled ArchUnit integration template.

## Artifact catalog

| Responsibility | Skill and procedure | Primary artifact |
|---|---|---|
| CAP-06 | [design-reliable-event-publication](../skills/design-reliable-event-publication/SKILL.md) | Reliable Event Publication Design |
| CAP-06 | [design-worker-recovery](../skills/design-worker-recovery/SKILL.md) | Worker Recovery and Concurrency Protocol |
| CAP-06 | [assess-event-ordering-and-replay](../skills/assess-event-ordering-and-replay/SKILL.md) | Event Ordering and Replay Plan |
| CAP-07 | [plan-data-migration-and-reconciliation](../skills/plan-data-migration-and-reconciliation/SKILL.md) | Data Migration and Reconciliation Plan |
| CAP-07 | [evolve-api-and-event-contracts](../skills/evolve-api-and-event-contracts/SKILL.md) | API and Event Contract Evolution Plan |
| CAP-08 | [conduct-architecture-threat-model](../skills/conduct-architecture-threat-model/SKILL.md) | Architecture Threat Model |
| CAP-08 | [assess-data-exposure](../skills/assess-data-exposure/SKILL.md) | Data Exposure and Retention Assessment |
| CAP-04 | [assess-boundary-and-team-alignment](../skills/assess-boundary-and-team-alignment/SKILL.md) | System Boundaries and Team Ownership Assessment |
| CAP-05 | [facilitate-architecture-decision](../skills/facilitate-architecture-decision/SKILL.md) | Architecture Decision Facilitation Record |
| CAP-10 | [design-deployment-and-connectivity](../skills/design-deployment-and-connectivity/SKILL.md) | Deployment and Connectivity Design |
| CAP-11 | [guide-architecture-implementation](../skills/guide-architecture-implementation/SKILL.md) | Architecture Implementation and Conformance Plan |
| CAP-11 | [verify-java-architecture-rules](../skills/verify-java-architecture-rules/SKILL.md) | Java Architecture Rule Verification Plan |
| CAP-12 | [review-architecture-outcomes](../skills/review-architecture-outcomes/SKILL.md) | Architecture Outcome Review |
| CAP-12 | [learn-from-production-incidents](../skills/learn-from-production-incidents/SKILL.md) | Incident Learning and Architecture Actions |
| CAP-13 | [prioritize-architecture-debt](../skills/prioritize-architecture-debt/SKILL.md) | Architecture Debt and Evolution Roadmap |
| CAP-14 | [communicate-architecture](../skills/communicate-architecture/SKILL.md) | Architecture Communication Package |
| CAP-14 | [manage-architecture-exceptions](../skills/manage-architecture-exceptions/SKILL.md) | Architecture Exception Register |
| CAP-15 | [map-business-capabilities](../skills/map-business-capabilities/SKILL.md) | Business Capability and System Map |
| CAP-15 | [coordinate-cross-system-solution](../skills/coordinate-cross-system-solution/SKILL.md) | Cross-System Solution Coordination Plan |
| CAP-16 | [evaluate-ai-system-quality](../skills/evaluate-ai-system-quality/SKILL.md) | AI System Evaluation Protocol |
| CAP-17 | [develop-team-architecture-autonomy](../skills/develop-team-architecture-autonomy/SKILL.md) | Architecture Knowledge Transfer Plan |
| CAP-18 | [maintain-architecture-knowledge](../skills/maintain-architecture-knowledge/SKILL.md) | Architecture Knowledge Maintenance Plan |

## Build one artifact

Run from the repository root, replacing the example paths with your own fresh artifact paths:

```bash
python3 skills/design-worker-recovery/scripts/artifact.py init   --title "Teaching-plan worker recovery" --output artifacts/recovery-v1.json

# Fill JSON sections using the project's actual evidence, proposals and open questions.
python3 skills/design-worker-recovery/scripts/artifact.py validate   --input artifacts/recovery-v1.json --report artifacts/recovery-v1-check.json

python3 skills/design-worker-recovery/scripts/artifact.py render   --input artifacts/recovery-v1.json --output artifacts/recovery-v1.md

# Optional field-completeness check after substantive content has been supplied:
python3 skills/design-worker-recovery/scripts/artifact.py validate   --input artifacts/recovery-v1.json --strict
```

All output files are created exclusively: existing files are not overwritten. Use a new version/path for subsequent output. An initialized draft deliberately contains empty tables and unknowns. It passes shape checks but fails strict field-completeness checks until filled. Rendering a draft is allowed and exposes outstanding completeness issues.

## Evidence and status contract

Evidence kinds distinguish observations, stakeholder claims, assumptions, proposals, approval claims and test-result claims. Section rows reference known evidence IDs. Executed-check claims require test-result references. Approved/verified status requires approval evidence; fictional examples cannot claim either. Verified status additionally requires nonempty passing checks and strict field completeness.

These are consistency checks over supplied data, not evidence authentication. The script cannot verify whether an approval is genuine, whether an evidence source was inspected, whether a human reviewer is qualified, or whether the recorded tests were appropriate. Strict success is not a design-quality score or production-readiness decision. Unknown owners and thresholds must remain visible rather than being fabricated to satisfy a checker.

## Build a document bundle

Collect relevant artifact JSON files in a directory and run:

```bash
python3 scripts/build_architecture_case.py   --input-dir artifacts/case-inputs --output-dir artifacts/case-v1
```

This produces one Markdown document per input plus `CASE.md` navigation and `index.json` with source-file hashes, declared status and fictional flags. Inputs are validated before the destination is created. Existing destination directories are rejected. Add `--strict` for field completeness, or `--require-all` only when intentionally exercising the entire 22-workflow catalog. Most projects should select fewer artifacts.

The builder does not check semantic consistency between documents or solve architecture choices. A bundle of alternative proposals must not be presented as one approved implementation plan.

## Explore populated examples

Start with [the generated example index](../examples/artifact-case/CASE.md). It contains 22 fictional, proposed teaching-plan artifacts. They illustrate different responsibilities and assumptions, not a coherent production-ready target architecture. Some deliberately retain unknown authority or thresholds; their completeness warnings are useful.

Reproduce the example bundle into a fresh directory:

```bash
python3 scripts/generate_example_case.py --output-dir artifacts/example-case-v1
```

## Construct a topology view

```bash
python3 skills/design-deployment-and-connectivity/scripts/topology.py   --input skills/design-deployment-and-connectivity/assets/topology-example.json   --output artifacts/topology-v1.md
```

The diagram labels each relationship observed, inferred or proposed. It uses 3–5 nodes per branching view, rejects unsafe delimiters and requires evidence references. It renders supplied data; it does not discover infrastructure, validate network access or authenticate evidence. Split larger systems into separate views.

## Use from Kiro

Import or copy a selected entire skill folder into a supported workspace/global skill location. Each new artifact folder runs independently with Python 3 standard library; the main repository is not required for its local script. Root-level case assembly does require the cloned repository. Preserve references, assets, scripts and license together.

Use the [artifact-lifecycle selection profile](../profiles/artifact-lifecycle.json) to select workflows, not as a Kiro agent configuration. Python portability was tested by copying all 22 folders to temporary directories and running them separately. Actual discovery/activation in Kiro IDE and CLI remains untested. Do not replace existing agent settings or grant production/MCP permissions during import.

## Reproduce repository checks

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_catalog.py
python3 scripts/check_artifact_bundles.py
python3 -m unittest discover -s tests -v
```

The current checks exercise shape/provenance, deterministic rendering, every standalone package, draft versus strict completeness, fake status claims, missing evidence IDs, duplicate keys/rows, output preservation, bundle assembly and bounded topology generation. They do not execute the Java template, application, database, broker, model provider or production controls.

## Usability update

The artifact scripts now support `describe` and `init --seed-rows`. Seeded fields remain UNKNOWN until actual inputs are supplied, and ordinary validation reports include strict completeness issues. See [sandbox and usability](SANDBOX-AND-USABILITY.md) for search, preparation, selective copying and actual test coverage.
