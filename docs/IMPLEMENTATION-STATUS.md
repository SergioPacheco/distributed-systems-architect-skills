# Implementation status

## Current delivery

- 87 skills: 60 intentional source-based adaptations and 27 original workflows.
- 18 responsibility areas; capability-level validation remains partial.
- All skills have portable usage contracts; source-based skills also have native response templates and bundled licenses.
- Search/capability navigation, task preparation, selective dry-run installation, receipts and conflict refusal are implemented and tested against disposable directories.
- A reproducible filesystem sandbox prepares one copied skill and three synthetic tasks per workspace. It does not invoke models or enforce OS/network isolation.
- The recorded run contains all 261 task responses across 87 skills and substantive normal-case artifacts for all 22 script-backed workflows. Authorship distinguishes grouped-agent execution from coordinator completion after interruptions.
- Metadata normalization improved strict-helper acceptance from 76/87 to 87/87. All 87 final copied-folder smoke checks passed.
- 45 repository tests passed, including diagnosis false-clean regression, portability, artifact/evidence guards, installation/collision handling and incomplete-evaluation protection.
- Supporting Python fixture tests demonstrate a bounded TDD red/green cycle and a deliberately failing verification case. No provider, production or Java/TypeScript build claim follows.

## Important fixes

The imported polluter scan no longer reports success when no matching test ran, a runner failed or preexisting pollution made the scan inconclusive. Paths with spaces are preserved. Fixed checklist thresholds and mandatory review ceremony are scoped to evidence and risk; TDD does not authorize deleting pre-existing user code. Artifact scripts expose field contracts and seeded UNKNOWN rows, and reports separate structural validity from completeness.

## Evidence and provenance

- [Per-skill sandbox results](../evaluations/results/skill-sandbox-2026-12-05/README.md)
- [Sandbox/usability guide](SANDBOX-AND-USABILITY.md)
- [Artifact construction guide](ARTIFACT-CONSTRUCTION.md)
- [Adapted source records](../catalog/adaptations.json)
- [Original content records](../catalog/originals.json)

Actual Kiro IDE/CLI activation, Java compilation, TypeScript checking, representative production workloads, independent human domain review and broader behavioral repetitions remain unverified. The run is not 87 statistically independent fresh-model tests or proof of universal architecture competence. Saved model outputs include actual installed-entry/tree hashes; post-refinement smoke/unit checks are separate evidence.

## Reproduce local checks

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_catalog.py
python3 scripts/check_artifact_bundles.py
python3 -m unittest discover -s tests -v
python3 scripts/run_skill_sandbox.py --output /tmp/architect-lab-new
```

An explicitly selected agent or manual application is required to reproduce task responses. Do not equate the smoke command with automatic model or semantic validation.

## Context and decision refinement

The [practitioner manual](PRACTITIONER-MANUAL.md) adds composable new/legacy/integration routes, stack and team-readiness assessment, conditional trade-offs and decision-linked POCs. Sixteen skills were revised, with twelve portable context references and technical corrections. See the [revision evidence](../evaluations/results/context-decisions-2026-12-05/README.md) for a bounded forward application and executable algorithm experiment. The catalog deliberately marks revised behavior as pending evaluation; previous results do not validate changed instructions. The current regression suite has 53 tests; no Kiro activation or production feasibility claim is added.
