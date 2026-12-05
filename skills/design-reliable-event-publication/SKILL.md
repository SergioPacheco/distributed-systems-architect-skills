---
name: design-reliable-event-publication
description: Design the boundary between a durable business update and downstream event publication, including outbox
  alternatives, duplicates and recovery. Use when preparing or reviewing reliable event publication design.
---

## Collection usage contract

Read [the local usage contract](references/usage-contract.md) before applying this skill in this collection. It governs workflow integration: proportional effort, task-authorized actions, missing evidence/dependencies, and honest output status. Treat upstream numeric shortcuts and review scores as heuristics, not universal requirements or independent approval authority.

# Reliable Event Publication Design

## Objective and inputs

Design the boundary between a durable business update and downstream event publication, including outbox alternatives, duplicates and recovery.

Use the problem, constraints, current-state evidence, decision status and relevant project artifacts. Record unavailable information as unknown, stakeholder statements as claims, and suggestions as proposals. Do not invent actual measurements, approvals, ownership assignments or executed tests. Scale detail to risk; a small change does not require an organizational ceremony.

## Procedure

1. Trace database mutation, event recording, broker confirmation and publisher bookkeeping. Identify every interval where a crash creates ambiguity.
2. Compare an existing single-store job, transactional outbox with polling or CDC, and available transaction coordination against actual requirements; do not introduce a broker by default.
3. Specify stable event identity, publisher concurrency, commit order, retry budget, consumer deduplication scope, retention and reconciliation. Publication confirmation and application processing are different boundaries.
4. Build the failure matrix including commit-without-send, send-without-marking, rollback, poison events and unavailable broker. Assign recovery and observability ownership.
5. Define a fault-injection protocol with durable evidence before accepting delivery claims. A unique database row does not guarantee a single external side effect.

## Build the artifact

Read [the domain reference](references/design-checklist.md) for failure cases, decision questions and completion checks. Read [the artifact schema](references/artifact-schema.json) for the exact section and field contract. Use [the document template](assets/template.md) when working manually.

1. Run the local Python 3 script to initialize a draft JSON artifact. The script uses only the standard library, performs no network calls and does not change application or infrastructure state.
2. Fill the fields using supplied evidence; retain unresolved questions. Add evidence IDs with kind, source and claim. Keep proposals separate from approval or test-result evidence.
3. Validate structure and, optionally, strict field completeness. Render the Markdown artifact and review it against the domain reference.
4. Review the rendered content with the responsible roles. A passing script is not technical verification or organizational approval.

```bash
# Run from this skill folder; outputs must not already exist.
python3 scripts/artifact.py describe
python3 scripts/artifact.py init --title "Reliable Event Publication Design" --output ./artifacts/draft.json --seed-rows
python3 scripts/artifact.py validate --input ./artifacts/draft.json --report ./artifacts/check.json
python3 scripts/artifact.py render --input ./artifacts/draft.json --output ./artifacts/draft.md
# After adding substantive rows and references:
python3 scripts/artifact.py validate --input ./artifacts/draft.json --strict
```

Initialize without pretending to have answers: the draft has empty sections and explicit unknowns. Review [the fictional example](assets/example.json) and [its rendered artifact](assets/example.md) for field usage. The example is illustrative proposal data, not a recommended or verified production design. `--strict` checks field completeness and local evidence references; it does not authenticate evidence or assess domain correctness.

## Required sections

- **Transaction and publication boundaries**: component, atomic_scope, external_effect, confirmation.
- **Failure and recovery matrix**: failure, outcome, recovery, owner.
- **Verification protocol**: scenario, invariant, method, execution_status.

Every row also has an ID and evidence references. Record verification checks as planned until actual execution evidence is available. If an executed check is claimed, reference test-result evidence. Approved and verified status require approval evidence; fictional examples cannot claim either status. These checks do not prove that the claimed evidence is genuine.

## Completion and handoff

- Deliver the source JSON, rendered Markdown, validation report and a list of unresolved questions.
- State artifact/decision status, scope, limitations, accountable roles or unresolved ownership, and next verification action.
- Link related requirements, ADRs, tests and operational documents when supplied. Do not invent existing documents or mandatory installed skills.
- Keep runtime tests, stakeholder agreement and production changes separately authorized and evidenced. This skill does not grant tool permissions or decision authority.
- Update the artifact when new evidence changes the decision. Retain the rationale and version history.

## Counterexample and limits

Do not treat the presence of filled tables as proof that the design works. If only a proposed design is available, deliver a proposed artifact and verification plan. If the task is a localized question already supported by evidence, answer proportionally rather than producing unnecessary tables. Use [the domain reference](references/design-checklist.md) to check the specific failure modes that a generic template cannot detect.

## Circumstances, trade-offs and POC

Before recommending a stack, boundary or mechanism, use [the context and trade-off procedure](references/context-and-tradeoffs.md). Produce a conditional recommendation grounded in project type, actual stack and team build/operation evidence. Connect any POC to a decision-changing uncertainty; keep planned and executed results distinct. For a narrow question, deliver only the relevant parts.
