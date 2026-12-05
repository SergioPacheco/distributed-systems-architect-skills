---
name: discover-architecture-problem
description: Frame a business problem before selecting architecture or technology. Use when a request starts with
  a proposed solution, an unclear business outcome, a modernization initiative, or a request to define scope and
  success criteria.
---

## Collection usage contract

Read [the local usage contract](references/usage-contract.md) before applying this skill in this collection. It governs workflow integration: proportional effort, task-authorized actions, missing evidence/dependencies, and honest output status. Treat upstream numeric shortcuts and review scores as heuristics, not universal requirements or independent approval authority.

# Discover Architecture Problem

## Inputs and boundaries

Use the user request, stakeholder statements, source documents, observations and known constraints. Do not require production access to draft a brief. Treat statements as attributed claims until independently supported. Do not select a target stack, negotiate on behalf of absent people, or imply authorization to contact stakeholders.

## Procedure

1. Restate the affected actor, activity, current obstacle and business consequence in plain language. Separate a requested solution (such as Kafka or microservices) from the underlying problem.
2. Build an evidence ledger: ID, claim, classification, source/location, date or unknown, scope and limitation. Classify as observation, stakeholder claim, assumption, proposal or decision. Record conflicting evidence instead of choosing the most convenient story.
3. Identify who experiences the problem, who owns the process, who can decide, who pays, and who will support the change. Leave unknown names and authority explicitly unresolved.
4. Describe the current user journey and workaround. Ask what happens if nothing changes; include a no-change/process-change option where plausible. Do not assume a reported symptom is its technical cause.
5. Define scope, exclusions, constraints and dependencies. Distinguish fixed constraints with sources from negotiable preferences. Ask the smallest number of high-value questions; continue a clearly labeled provisional brief when answers are unavailable.
6. State the intended outcome and how it could be observed. Separate business measures from system indicators. Do not invent baseline values, financial loss, workload, target percentiles or stakeholder agreement. Put suggested targets in a proposal column.
7. Identify the decision to be made, available decision owner, risky unknowns and next investigation. For a solution-first request, establish problem and requirements before recommending implementation.
8. Check the brief with the supplied evidence; make the readiness conclusion conditional if decision authority, outcome or scope remains unresolved.

## Required output

Use [the problem brief](references/output-template.md). Include problem statement, evidence ledger, stakeholders/authority, scope, constraints, outcome measures, assumptions, open questions and next action. Use `provisional`, `ready for stakeholder review`, or `confirmed by supplied approval evidence`; only the last status requires actual approval evidence and a named scope of approval.

## Completion checks

- Can a nontechnical stakeholder explain why the change is needed?
- Are symptoms separated from causes and technologies from outcomes?
- Is every significant factual claim sourced or labeled uncertain?
- Are unknown authority, missing baseline and missing agreement visible?
- Does the next action reduce uncertainty without committing to an unsupported design?

## Counterexample

If a request concerns a localized defect with a clear accepted requirement, summarize the problem and hand off to diagnosis; do not force a full organizational discovery exercise. If there is no evidence that a technology change helps, keep it as an option rather than an outcome.

## Handoff

Give the brief to stakeholder alignment, current-state investigation and quality elicitation as needed. Pass evidence IDs and unresolved questions, not just a polished narrative. These handoffs do not require other skills to be installed; explicitly identify any unavailable workflow.

## Circumstances, trade-offs and POC

Before recommending a stack, boundary or mechanism, use [the context and trade-off procedure](references/context-and-tradeoffs.md). Produce a conditional recommendation grounded in project type, actual stack and team build/operation evidence. Connect any POC to a decision-changing uncertainty; keep planned and executed results distinct. For a narrow question, deliver only the relevant parts.
