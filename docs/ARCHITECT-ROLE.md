# The architect's role and the purpose of this collection

## Purpose

Use this collection to turn an organizational problem into an agreed, implementable architectural decision, and then gather evidence that the implemented solution achieves the intended outcomes. The final objective is a useful, operable system whose trade-offs are understood by the people responsible for it.

A diagram, ADR, score, or AI-generated report is an intermediate artifact. Producing documents alone does not demonstrate a successful architecture. Skills support human judgment; they do not confer authority, replace stakeholder agreement, or prove correctness.

## Where the architect fits

The following is a practical role model, not a universal organization chart. Titles, scope, decision rights, and accountability must be agreed locally.

| Role | Typical responsibility |
|---|---|
| Product and business | Define problems, intended outcomes, and priorities |
| Software architect | Lead decisions about the structure and evolution of an application or related services |
| Solution architect | Coordinate a solution spanning applications, integrations, and infrastructure |
| Tech lead | Guide technical execution and help the team deliver |
| Developers | Build, test, evolve, and contribute to technical decisions |
| Platform, operations, and security | Collaborate on deployment, operation, protection, and recovery |

Roles can overlap. A senior developer can perform architecture work without an architect title. Architecture does not require line-management authority: explain decisions, listen to affected people, establish agreement, and verify outcomes.

## What the architect does

- Establish the business problem, affected people, constraints, and decision owners.
- Investigate the existing system using code, documents, measurements, and stakeholder knowledge.
- Negotiate measurable quality requirements instead of assuming targets.
- Define responsibilities, boundaries, contracts, data ownership, and dependency rules.
- Compare viable options using the same criteria, including keeping the current approach where relevant.
- Explain normal operation, failure behavior, recovery, security, cost, and operational ownership.
- Test the highest-risk assumptions before committing to expensive changes.
- Record decisions and consequences; communicate them to implementers and stakeholders.
- Support implementation and gradual rollout, then compare actual outcomes with agreed targets.
- Revisit decisions when evidence or constraints change.

## What skills cannot supply by themselves

Skills do not supply actual production metrics, authoritative business rules, budget approval, legal interpretation, organizational consensus, or access to your systems. Missing evidence must remain visible. A model's confidence is not a substitute for measurement or expert review.

## Completion is staged

**Design ready for implementation:** the problem and targets are agreed, options and trade-offs are documented, critical risks have evidence or explicit owners, and implementation/validation/rollout plans are reviewable. Stakeholders have recorded their decisions and outstanding conditions.

**Implementation verified:** relevant tests and experiments have run against a stated environment; results are linked to requirements. Failed or untested requirements remain open.

**Operational outcome verified:** the defined observation period has elapsed, production indicators and business feedback have been reviewed, and remaining risks or follow-up work have owners. A design report cannot claim this stage in advance.

Read [the ten-step workflow](ARCHITECT-WORKFLOW.md), [coverage and gaps](COVERAGE-AND-GAPS.md), and use the [architecture case template](../templates/ARCHITECTURE-CASE.md).

## Cross-cutting responsibilities

Develop team autonomy through explanation, paired review and teach-back, and maintain architecture knowledge as the system changes. Use [the artifact construction guide](ARTIFACT-CONSTRUCTION.md) for concrete handover, freshness, drift and ownership records.
