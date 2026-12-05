# Implementation status

## Current delivery

- 87 skills: 60 unmodified upstream imports and 27 repository-original workflows.
- 18 responsibility areas, including team architecture autonomy and architecture knowledge maintenance.
- All 22 candidate gaps from the previous topic review now have original artifact-oriented workflows.
- Each of the 22 new folders has a standalone Python artifact script, local field contract, domain reference, manual template, source JSON example and rendered Markdown example.
- A repository-level builder assembles relevant artifact JSON into a case index and documents with input hashes.
- Deployment includes a bounded Mermaid topology generator. Java conformance includes an uncompiled ArchUnit source template.
- 30 automated tests passed locally, including isolated execution of all 22 new packages, validation failure cases, deterministic rendering, output preservation, bundle assembly and topology checks.
- Four fresh fictional exercises built all 22 artifact sets. The coordinating assistant identified no critical failures against 40 predefined common/domain criteria; this is preliminary model evidence, not independent human certification.

## What coverage means here

All topics identified in the latest review have implemented procedures and artifact construction resources. All capability-level statuses remain partial because broad professional competence, real organizational authority and target-system outcomes cannot be established by file presence or finite model exercises. Import integrity, structural tests, fictional domain review, actual Kiro activation and production validation are separate states.

## Plan wave status

| Wave | Delivered | Remaining validation or infrastructure |
|---|---|---|
| W0 | Versioned mapping for 18 capabilities and 87 skills | Full semantic dependency closure and conflict resolution for all imports |
| W1 | Catalog/provenance checks, artifact validation, topology validation and 30 tests | CI wiring and deeper source/license automation |
| W2 | Five original discovery workflows and recorded fictional exercises | Broader cases and independent domain review |
| W3 | Publication, recovery, ordering/replay procedures and constructed failure artifacts | Actual broker/provider fault drills against a target system |
| W4 | Data/contracts, threats/exposure, deployment, implementation, outcome review, governance and evolution artifacts | Real migration/rollback/security/load/recovery execution and owner agreement |
| W5 | Self-contained Python packages tested after copying; import guidance and selection profiles | Actual Kiro IDE/CLI discovery/configuration smoke tests and selective installer |
| W6 | Teaching-plan artifact examples, Java rule asset and AI evaluation procedure | Compiled Java fixtures, actual AI evaluation and additional applied profiles |
| W7 | Reproducible local checks, source hashes and evaluation records | A release claim requires the scope-specific gates in the plan |

## Review and use

- [Artifact construction guide](ARTIFACT-CONSTRUCTION.md)
- [Generated example case index](../examples/artifact-case/CASE.md)
- [Preliminary 22-artifact evaluation](../evaluations/results/artifact-lifecycle-2026-12-05/README.md)
- [Original core-discovery guide](CORE-DISCOVERY.md)
- [Capability registry](../catalog/capabilities.json)
- [Original content provenance](../catalog/originals.json)

## Reproduce checks

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_catalog.py
python3 scripts/check_artifact_bundles.py
python3 -m unittest discover -s tests -v
```

The recorded model exercises are separate evidence and are not automatically reproduced by these structural commands. No Kiro activation, Java build, production access, provider use, real incident review or human approval occurred in this delivery.
