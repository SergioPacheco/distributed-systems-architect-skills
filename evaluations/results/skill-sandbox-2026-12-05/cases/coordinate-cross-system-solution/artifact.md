# coordinate-cross-system-solution — teaching-plan proposal

Artifact: `coordinate-cross-system-solution`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Bounded coordinate-cross-system-solution applied to supplied teaching-plan evidence; implementation, approval and runtime validation remain outstanding.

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

## Cross-system responsibility

| id | from | to | contract | ownership | evidence_ids |
|---|---|---|---|---|---|
| boundaries-1 | Teacher UI / application | Planning module | Proposed authenticated POST acceptance + GET status; teacher/org object policy and request identity | Application role proposed; actual accountable owner unknown | E1, E2, E3, E4, P1 |
| boundaries-2 | Planning module | Model provider | Source calls generate before persistence; quota, billing and idempotency contract unknown | Application integration role proposed; provider responsibility not agreed | E1, E2, E3, E4, P1 |
| boundaries-3 | Planning module | Notification provider | Source emailTeacher precedes save; proposed durable outbox after local completion, with remote dedup/reconciliation | Notification/support role unresolved; local transaction cannot guarantee email atomicity | E1, E2, E3, E4, P1 |

## Delivery dependencies

| id | deliverable | provider | consumer | status | evidence_ids |
|---|---|---|---|---|---|
| dependencies-1 | Request identity/status and access contract vNext | Proposed application/domain owner | UI and worker implementers | Proposed; no committed date. Sponsor three-week request is not agreement | E1, E2, E3, E4, P1 |
| dependencies-2 | PlanCompleted v1-compatible parsing with unknown rules\_version | Proposed event owner | Historic email-sending consumers | Required before additive producer rollout; no agreement or test | E1, E2, E3, E4, P1 |
| dependencies-3 | Provider idempotency, billing and timeout behavior evidence | Provider contract owner unknown | Generation recovery implementation | Unresolved prerequisite; no vendor date supplied | E1, E2, E3, E4, P1 |

## Integration and cutover

| id | stage | validation | failure_owner | rollback_limit | evidence_ids |
|---|---|---|---|---|---|
| cutover-1 | Integration rehearsal before production | Planned duplicate submission, external success/local failure, expired lease and v1 replay checks | Proposed application/integration support roles; assignment absent | Already billed model calls or sent emails cannot be retracted by rollback | E1, E2, E3, E4, P1 |
| cutover-2 | Compatible consumer then producer rollout | Planned old/new matrix; reconcile accepted requests to drafts and notification intents | Release/operator owner unknown | Keep tolerant readers and original v1 events through rollback and replay window | E1, E2, E3, E4, P1 |
| cutover-3 | Bounded cutover and recovery | Planned readiness and pending-age gates; stop if state reconciliation fails | Decision authority and support escalation unresolved | No hard cutover date; return to prior compatible writer without replaying external effects | E1, E2, E3, E4, P1 |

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
