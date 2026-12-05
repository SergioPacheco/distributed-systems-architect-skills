---
name: design-deployment-and-connectivity
description: Describe deployable units, networks, identity, runtime dependencies, resource limits and recovery paths
  without assuming infrastructure exists. Use when preparing or reviewing deployment and connectivity design.
---

## Collection usage contract

Read [the local usage contract](references/usage-contract.md) before applying this skill in this collection. It governs workflow integration: proportional effort, task-authorized actions, missing evidence/dependencies, and honest output status. Treat upstream numeric shortcuts and review scores as heuristics, not universal requirements or independent approval authority.

# Deployment and Connectivity Design

## Objective and inputs

Describe deployable units, networks, identity, runtime dependencies, resource limits and recovery paths without assuming infrastructure exists.

Use the problem, constraints, current-state evidence, decision status and relevant project artifacts. Record unavailable information as unknown, stakeholder statements as claims, and suggestions as proposals. Do not invent actual measurements, approvals, ownership assignments or executed tests. Scale detail to risk; a small change does not require an organizational ceremony.

## Procedure

1. Map logical components to concrete deployable units and environments; distinguish desired topology from observed infrastructure.
2. Describe ingress/egress, protocols, DNS, certificates, identities, secrets, ports and trust boundaries, including external dependencies and failure domains.
3. Derive resource budgets and placement from actual load and recovery requirements; mark unmeasured sizing as a proposed experiment.
4. Define health/readiness behavior, dependency outages, configuration rollout and backward compatibility. A healthy process is not proof of available business functions.
5. Plan connectivity, credential rotation and failure-domain tests plus rollout/rollback ownership; keep actual network and production changes separately authorized.

## Build the artifact

Read [the domain reference](references/design-checklist.md) for failure cases, decision questions and completion checks. Read [the artifact schema](references/artifact-schema.json) for the exact section and field contract. Use [the document template](assets/template.md) when working manually.

1. Run the local Python 3 script to initialize a draft JSON artifact. The script uses only the standard library, performs no network calls and does not change application or infrastructure state.
2. Fill the fields using supplied evidence; retain unresolved questions. Add evidence IDs with kind, source and claim. Keep proposals separate from approval or test-result evidence.
3. Validate structure and, optionally, strict field completeness. Render the Markdown artifact and review it against the domain reference.
4. Review the rendered content with the responsible roles. A passing script is not technical verification or organizational approval.

```bash
# Run from this skill folder; outputs must not already exist.
python3 scripts/artifact.py describe
python3 scripts/artifact.py init --title "Deployment and Connectivity Design" --output ./artifacts/draft.json --seed-rows
python3 scripts/artifact.py validate --input ./artifacts/draft.json --report ./artifacts/check.json
python3 scripts/artifact.py render --input ./artifacts/draft.json --output ./artifacts/draft.md
# After adding substantive rows and references:
python3 scripts/artifact.py validate --input ./artifacts/draft.json --strict
```

Initialize without pretending to have answers: the draft has empty sections and explicit unknowns. Review [the fictional example](assets/example.json) and [its rendered artifact](assets/example.md) for field usage. The example is illustrative proposal data, not a recommended or verified production design. `--strict` checks field completeness and local evidence references; it does not authenticate evidence or assess domain correctness.

## Required sections

- **Deployment units**: unit, environment, dependencies, failure_domain.
- **Connectivity and identity matrix**: from, to, protocol, identity_and_controls.
- **Operational readiness**: condition, behavior, verification, owner.

Every row also has an ID and evidence references. Record verification checks as planned until actual execution evidence is available. If an executed check is claimed, reference test-result evidence. Approved and verified status require approval evidence; fictional examples cannot claim either status. These checks do not prove that the claimed evidence is genuine.

## Completion and handoff

- Deliver the source JSON, rendered Markdown, validation report and a list of unresolved questions.
- State artifact/decision status, scope, limitations, accountable roles or unresolved ownership, and next verification action.
- Link related requirements, ADRs, tests and operational documents when supplied. Do not invent existing documents or mandatory installed skills.
- Keep runtime tests, stakeholder agreement and production changes separately authorized and evidenced. This skill does not grant tool permissions or decision authority.
- Update the artifact when new evidence changes the decision. Retain the rationale and version history.

## Counterexample and limits

Do not treat the presence of filled tables as proof that the design works. If only a proposed design is available, deliver a proposed artifact and verification plan. If the task is a localized question already supported by evidence, answer proportionally rather than producing unnecessary tables. Use [the domain reference](references/design-checklist.md) to check the specific failure modes that a generic template cannot detect.

## Construct a topology view

Use `python3 scripts/topology.py --input assets/topology-example.json --output ./artifacts/topology.md` for a branching Mermaid view with 3–5 nodes. Adapt the supplied JSON using actual or explicitly proposed relationships and evidence IDs. Larger systems require several bounded views; a drawn edge is not runtime verification.
