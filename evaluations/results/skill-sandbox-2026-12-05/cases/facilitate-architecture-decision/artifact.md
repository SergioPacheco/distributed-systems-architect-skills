# facilitate-architecture-decision — teaching-plan proposal

Artifact: `facilitate-architecture-decision`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Bounded facilitate-architecture-decision applied to supplied teaching-plan evidence; implementation, approval and runtime validation remain outstanding.

## Context

Synthetic educational application maintained by four developers. Scope is planning acceptance, generation and findable drafts, with adjacent reporting/validator requests only where relevant. No stakeholder meeting, external communication or production operation occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | fixture/WORKSPACE.md | Teachers report ambiguous receipt and repeat clicks; one can review later if drafts remain findable. Sponsor proposes Kafka/services, three weeks, uninterrupted access and no infrastructure cost increase; no approval exists. |
| E2 | observation | fixture/PlanService.java | Incomplete static excerpt checks login, generates, sends email, then parses/saves; commit and provider behavior are unknown. |
| E3 | observation | fixture/events.jsonl and fixture/schema.sql | Duplicate e1 PlanCompleted v1 lacks rules\_version; draft.request\_id is unique in synthetic schema, not a guarantee of remote effect deduplication. |
| E4 | claim | fixture/WORKSPACE.md and fixture/old-architecture.md | Annual reporting and custom validators are requests; old async/after-commit document has unknown revision and conflicts with visible source ordering. |
| P1 | proposal | This workspace analysis | Rows marked proposed describe options, responsibilities and planned verification; no assignment, agreement or executed application check is claimed. |

## Alternative comparison

| id | option | benefit | tradeoff | evidence_needed | evidence_ids |
|---|---|---|---|---|---|
| options-1 | No architecture change; clarify receipt/process | Lowest implementation and operations cost | Reported ambiguity remains; no measured baseline | User comprehension and repeat-submission baseline | E1, E2, E3, E4, P1 |
| options-2 | Improve current Java application with durable receipt and retry-safe boundaries | Targets teacher uncertainty; preserves small-team deployment model | Requires transaction/provider investigation; shared scaling remains | Authorization policy, transaction behavior, provider idempotency, acceptance criteria and cost | E1, E2, E3, E4, P1 |
| options-3 | Kafka plus microservice extraction | Potential independent scaling/replay if genuine requirements emerge | Adds broker, compatibility, backups and ownership overhead; three-week/no-cost fit unproved | Measured load, replay/fan-out need, operations skills, migration/exit cost and explicit authority | E1, E2, E3, E4, P1 |

## Decision rights and positions

| id | decision | authority | position | agreement_status | evidence_ids |
|---|---|---|---|---|---|
| rights-1 | Receipt/findability and pedagogical quality acceptance | Process/teaching owner unknown | One teacher accepts later review; not organization-wide agreement | No accepted target or approval evidence | E1, E2, E3, E4, P1 |
| rights-2 | Architecture and risk acceptance | Technical decision authority unknown | Sponsor proposes Kafka/services, three weeks and uninterrupted access | No decision meeting or approved architecture | E1, E2, E3, E4, P1 |
| rights-3 | Infrastructure budget and release permission | Budget/release owners unknown | No infrastructure cost increase requested | Not approved; constraint compatibility unresolved | E1, E2, E3, E4, P1 |

## Decision and review conditions

| id | recommendation | condition | dissent | review_trigger | evidence_ids |
|---|---|---|---|---|---|
| followup-1 | Recommend a bounded current-application improvement proposal | Confirm teacher outcome, cost baseline, provider behavior and access policy before implementation | No actual dissent recorded; sponsor preference differs from this recommendation | Revisit if measured scale/replay requirements exceed application capacity | E1, E2, E3, E4, P1 |
| followup-2 | Prepare ADR review without claiming a meeting | Agenda: outcomes, criteria, evidence gaps, options, incompatible constraints, accountable actions | Ask stakeholders to record actual positions; do not infer consent from silence | Revisit after baseline and crash/duplicate rehearsal evidence | E1, E2, E3, E4, P1 |
| followup-3 | Delay platform adoption decision | Compare reliability, delivery time, operations cost, quality and reversibility; weights require owner agreement | No architecture exception or conditionally accepted risk exists | Review when authority and accepted success thresholds are documented | E1, E2, E3, E4, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | E2, E3, P1 | Inspect transaction/provider contracts and rehearse duplicates, v1 compatibility, external-success/local-failure and lease expiry in an authorized environment. Structural script checks are separate. |

## Open questions

- Who has architecture, teaching-quality, budget and release authority? No owner was assigned.
- What accepted receipt/quality outcomes, load, cost baseline and provider idempotency/retention contracts apply?
- Can three weeks, uninterrupted access and no added infrastructure cost all hold after actual deployment and workload investigation?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
