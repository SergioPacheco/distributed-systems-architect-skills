# api-gateway-design — usage contract

## Start with the requested task

Required inputs: the problem or change, available source evidence, constraints, intended audience and current decision/implementation status. If these are missing, make a provisional artifact, list the highest-value questions and continue the analysis that the supplied evidence supports. Do not invent observations, approvals, assignments, targets or executed tests.

## Deliver a useful result

State scope and status, apply the skill's domain procedure, produce its native output, show material evidence/assumptions, and end with unresolved decisions and a verification/handoff plan. A document can be complete as a proposal while the design remains unapproved and untested. For a small reversible task, use the minimum sufficient artifact.

## Native output guidance

An API gateway design document (e.g., `docs/architecture/api-gateway-design.md`) specifying: gateway topology (single edge gateway, BFF-per-client, or both), the explicit list of cross-cutting concerns centralized at each layer, routing rules per client type, aggregation endpoints with their partial-failure behavior, and the gateway's own HA/deployment plan — feeding into ADRs and into the gateway's routing configuration.

## Dependencies and workflow boundaries

Local navigation references: api-versioning-strategy, circuit-breaker-pattern-design, high-availability-architecture-design, monolith-to-microservices-migration-plan, observability-architecture-design, rate-limiting-strategy-design, service-mesh-evaluation, zero-downtime-deployment-architecture.

Upstream references not installed in this collection: none detected by the current registry.

These lists are navigation hints, not an exhaustive dependency solver. If an instruction invokes a missing skill or tool, state the gap and use a self-contained, evidence-based alternative where possible. Do not invent the missing instructions, install a package, call another agent, contact someone or change a system merely because upstream text suggests it. Existing user authorization and host permissions govern actions.

## Practical use

Use the source folder intact. For a Markdown-first workflow, use assets/response-template.md if present; for the original artifact workflows, follow their local schema/script/template. Preserve licenses and supporting resources when importing. Run local script commands only in an authorized workspace and distinguish construction checks from application/domain verification.

## Completion checks

- Is the output tailored to the task rather than a generic pattern recommendation?
- Are actual facts separated from assumptions, proposals and verification results?
- Are material alternatives, consequences and ownership addressed where relevant?
- Are absent dependencies and missing evidence explicit without blocking useful provisional work?
- Are external side effects and production changes separately authorized and evidenced?
