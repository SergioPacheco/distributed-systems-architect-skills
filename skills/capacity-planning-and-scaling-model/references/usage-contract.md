# capacity-planning-and-scaling-model — usage contract

## Start with the requested task

Required inputs: the problem or change, available source evidence, constraints, intended audience and current decision/implementation status. If these are missing, make a provisional artifact, list the highest-value questions and continue the analysis that the supplied evidence supports. Do not invent observations, approvals, assignments, targets or executed tests.

## Deliver a useful result

State scope and status, apply the skill's domain procedure, produce its native output, show material evidence/assumptions, and end with unresolved decisions and a verification/handoff plan. A document can be complete as a proposal while the design remains unapproved and untested. For a small reversible task, use the minimum sufficient artifact.

## Native output guidance

A capacity plan (e.g., `docs/architecture/capacity-plan-<event-or-system>.md`) with the current baseline and binding constraint per tier, load-test results toward the actual breaking point, concrete scaling triggers with lead-time justification, a cost estimate per scenario, and a runbook for any known upcoming event — feeding into autoscaling policy configuration and pre-event on-call planning.

## Dependencies and workflow boundaries

Local navigation references: cost-aware-architecture-design.

Upstream references not installed in this collection: autoscaling-policy-design, capacity-testing-and-headroom-planning, resource-contention-diagnosis.

These lists are navigation hints, not an exhaustive dependency solver. If an instruction invokes a missing skill or tool, state the gap and use a self-contained, evidence-based alternative where possible. Do not invent the missing instructions, install a package, call another agent, contact someone or change a system merely because upstream text suggests it. Existing user authorization and host permissions govern actions.

## Practical use

Use the source folder intact. For a Markdown-first workflow, use assets/response-template.md if present; for the original artifact workflows, follow their local schema/script/template. Preserve licenses and supporting resources when importing. Run local script commands only in an authorized workspace and distinguish construction checks from application/domain verification.

## Completion checks

- Is the output tailored to the task rather than a generic pattern recommendation?
- Are actual facts separated from assumptions, proposals and verification results?
- Are material alternatives, consequences and ownership addressed where relevant?
- Are absent dependencies and missing evidence explicit without blocking useful provisional work?
- Are external side effects and production changes separately authorized and evidenced?

## Related local navigation

These are related procedures, not exact replacements or automatically invoked dependencies. Load only what the task and host allow; specialist gaps remain explicit.

- autoscaling-policy-design: consider capacity-planning-and-scaling-model, design-deployment-and-connectivity.
- capacity-testing-and-headroom-planning: consider capacity-planning-and-scaling-model, validate-architecture-hypotheses.
- resource-contention-diagnosis: consider systematic-debugging, observability-architecture-design.
