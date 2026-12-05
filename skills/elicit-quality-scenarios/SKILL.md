---
name: elicit-quality-scenarios
description: Turn vague quality expectations into prioritized, verifiable scenarios tied to business outcomes. Use
  when requirements say fast, reliable, secure or scalable, or when stakeholders disagree about availability, latency,
  recovery, cost or maintainability targets.
---

## Collection usage contract

Read [the local usage contract](references/usage-contract.md) before applying this skill in this collection. It governs workflow integration: proportional effort, task-authorized actions, missing evidence/dependencies, and honest output status. Treat upstream numeric shortcuts and review scores as heuristics, not universal requirements or independent approval authority.

# Elicit Quality Scenarios

## Inputs and boundaries

Use the problem brief, stakeholder positions, workload evidence and known constraints. Elicitation identifies and clarifies requirements before mapping them to design. Do not choose a pattern merely because it appears to satisfy a proposed number. This is an original lightweight workflow, not a claim that a formal QAW was conducted.

## Procedure

1. Identify business activities and quality concerns that can change architectural choices. Capture stakeholder source and priority rationale, not just a list of generic quality attributes.
2. For each concern describe stimulus source, stimulus, affected artifact, environment/workload, expected response and response measure. Use a checkable property instead of a number when appropriate, such as a prohibition on cross-unit access.
3. Separate observed baseline, proposed target, agreed target and actual verification result. Leave absent values unknown; any illustrative number must be labeled illustrative/proposed. Record who can agree the target and what evidence is needed.
4. Make measurement reproducible: define numerator/denominator, percentile, observation window, workload, exclusions and start/end boundaries as relevant. For latency distinguish request acceptance, queue wait and end-to-end completion. A percentile of successful calls does not describe total failure rate.
5. Specify fault and recovery scenarios separately from healthy operation. Distinguish process restart from host loss, region loss and database disaster. Tie RTO/RPO to the stated incident and data boundary rather than a blanket guarantee.
6. Identify conflicts: consistency/latency/availability, cost/redundancy, security/usability, delivery deadline/quality. Prioritize with the decision owners; without their input present a proposed ranking and unresolved trade-offs.
7. Define a verification method, test conditions, accountable role, feasibility concern and open question for each scenario. Mark unexecuted tests as planned. Do not convert an aspiration into a contractual service commitment.
8. Hand off the scenario set to architecture option comparison and NFR-to-architecture mapping. Retain the source and status of each target through later changes.

## Required output

Use [the scenario worksheet](references/output-template.md). Include priority status, full scenario fields, target status, baseline, source, verification and conflicts. Keep a proposed set useful even when stakeholder responses are missing.

## Completion checks

- Is each scenario testable under stated conditions?
- Are healthy, degraded and recovery cases distinct?
- Are proposed numbers separated from agreed requirements and measured results?
- Is prioritization attributed, with unresolved conflicts visible?

## Counterexample

“Secure” cannot become “zero vulnerabilities guaranteed.” Identify relevant threat/access properties and their verification limits. “Always available” cannot become 99.99% agreed availability without defining the service window, failure model, budget and approval.

## Methodological reference

For the distinction between early stakeholder quality discovery and design analysis, see [SEI Quality Attribute Workshops, Third Edition](https://www.sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/). Consult the original method when a formal workshop is required; this skill does not reproduce or certify that method.

## Circumstances, trade-offs and POC

Before recommending a stack, boundary or mechanism, use [the context and trade-off procedure](references/context-and-tradeoffs.md). Produce a conditional recommendation grounded in project type, actual stack and team build/operation evidence. Connect any POC to a decision-changing uncertainty; keep planned and executed results distinct. For a narrow question, deliver only the relevant parts.
