---
name: learn-from-production-incidents
description: Turn an incident into an evidence-based timeline, contributing-factor analysis and verifiable prevention
  work without assigning blame. Use when preparing or reviewing incident learning and architecture actions.
---

## Collection usage contract

Read [the local usage contract](references/usage-contract.md) before applying this skill in this collection. It governs workflow integration: proportional effort, task-authorized actions, missing evidence/dependencies, and honest output status. Treat upstream numeric shortcuts and review scores as heuristics, not universal requirements or independent approval authority.

# Incident Learning and Architecture Actions

## Objective and inputs

Turn an incident into an evidence-based timeline, contributing-factor analysis and verifiable prevention work without assigning blame.

Use the problem, constraints, current-state evidence, decision status and relevant project artifacts. Record unavailable information as unknown, stakeholder statements as claims, and suggestions as proposals. Do not invent actual measurements, approvals, ownership assignments or executed tests. Scale detail to risk; a small change does not require an organizational ceremony.

## Procedure

1. Record incident scope, user impact, detection and recovery evidence; distinguish reported times from measured timestamps and uncertainty.
2. Reconstruct the timeline and causal/contributing factors across technology, process and coordination without inventing a single root cause.
3. Compare actual behavior with design assumptions, alerts, runbooks and ownership. Explain why existing defenses did not prevent or limit impact.
4. Define prioritized corrective actions with owners, due dates or unresolved scheduling, and verification criteria; separate mitigation from prevention.
5. Feed lessons into ADRs, tests, risk registers and knowledge maintenance. Do not call an action complete until evidence demonstrates the intended change.

## Build the artifact

Read [the domain reference](references/design-checklist.md) for failure cases, decision questions and completion checks. Read [the artifact schema](references/artifact-schema.json) for the exact section and field contract. Use [the document template](assets/template.md) when working manually.

1. Run the local Python 3 script to initialize a draft JSON artifact. The script uses only the standard library, performs no network calls and does not change application or infrastructure state.
2. Fill the fields using supplied evidence; retain unresolved questions. Add evidence IDs with kind, source and claim. Keep proposals separate from approval or test-result evidence.
3. Validate structure and, optionally, strict field completeness. Render the Markdown artifact and review it against the domain reference.
4. Review the rendered content with the responsible roles. A passing script is not technical verification or organizational approval.

```bash
# Run from this skill folder; outputs must not already exist.
python3 scripts/artifact.py describe
python3 scripts/artifact.py init --title "Incident Learning and Architecture Actions" --output ./artifacts/draft.json --seed-rows
python3 scripts/artifact.py validate --input ./artifacts/draft.json --report ./artifacts/check.json
python3 scripts/artifact.py render --input ./artifacts/draft.json --output ./artifacts/draft.md
# After adding substantive rows and references:
python3 scripts/artifact.py validate --input ./artifacts/draft.json --strict
```

Initialize without pretending to have answers: the draft has empty sections and explicit unknowns. Review [the fictional example](assets/example.json) and [its rendered artifact](assets/example.md) for field usage. The example is illustrative proposal data, not a recommended or verified production design. `--strict` checks field completeness and local evidence references; it does not authenticate evidence or assess domain correctness.

## Required sections

- **Incident timeline**: time, event, evidence_status, user_impact.
- **Contributing factors**: factor, mechanism, uncertainty, defense.
- **Prevention and learning actions**: action, owner, verification, status.

Every row also has an ID and evidence references. Record verification checks as planned until actual execution evidence is available. If an executed check is claimed, reference test-result evidence. Approved and verified status require approval evidence; fictional examples cannot claim either status. These checks do not prove that the claimed evidence is genuine.

## Completion and handoff

- Deliver the source JSON, rendered Markdown, validation report and a list of unresolved questions.
- State artifact/decision status, scope, limitations, accountable roles or unresolved ownership, and next verification action.
- Link related requirements, ADRs, tests and operational documents when supplied. Do not invent existing documents or mandatory installed skills.
- Keep runtime tests, stakeholder agreement and production changes separately authorized and evidenced. This skill does not grant tool permissions or decision authority.
- Update the artifact when new evidence changes the decision. Retain the rationale and version history.

## Counterexample and limits

Do not treat the presence of filled tables as proof that the design works. If only a proposed design is available, deliver a proposed artifact and verification plan. If the task is a localized question already supported by evidence, answer proportionally rather than producing unnecessary tables. Use [the domain reference](references/design-checklist.md) to check the specific failure modes that a generic template cannot detect.
