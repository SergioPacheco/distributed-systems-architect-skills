# Worker Recovery and Concurrency Protocol — synthetic draft generation

Artifact: `design-worker-recovery`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Proposed worker recovery and concurrency protocol. Fits the identified concern; no service extraction, approval or production verification established.

## Context

Synthetic four-developer Java application. Teachers report ambiguous receipt; implementation, runtime configuration and transaction behavior are incomplete. Sponsor constraints are proposals, not accepted targets.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | fixture/WORKSPACE.md | Synthetic stakeholder reports and constraints; missing approvals, provider terms and production measurements. |
| E2 | observation | fixture/PlanService.java | Incomplete source calls model, email, then repository.save; transaction configuration absent. |
| E3 | observation | fixture/events.jsonl; fixture/schema.sql; fixture/telemetry.csv | Duplicate e1 v1 event lacks rules\_version; draft request\_id unique in synthetic schema; three samples each have 151 SQL statements. |
| P1 | proposal | This artifact | Rows describe proposed mechanisms, roles and tests; none is approval or executed domain verification. |

## Durable execution transitions

| id | from_state | event | atomic_condition | to_state | evidence_ids |
|---|---|---|---|---|---|
| states-1 | Absent | Accept request | Proposed unique client idempotency key and atomic insert; acknowledge after commit | QUEUED | E1, E2, E3, P1 |
| states-2 | QUEUED or RETRY\_WAIT due | Claim | Atomic compare-and-update state/version, assign unique fencing token and lease; persist attempt count | RUNNING | E1, E2, E3, P1 |
| states-3 | RUNNING | Complete | Current token + expected version + valid ownership; transaction saves unique draft, DONE and outbox intent | DONE | E1, E2, E3, P1 |
| states-4 | RUNNING expired | Recovery | Invalidate old token atomically; persisted retry budget/deadline checked | RETRY\_WAIT or NEEDS\_REVIEW | E1, E2, E3, P1 |
| states-5 | RUNNING | Permanent malformed input or exhausted deadline | Token-checked terminal transition and diagnostic quarantine record | FAILED or NEEDS\_REVIEW | E1, E2, E3, P1 |

## Lease and execution ownership

| id | claim | expiry_policy | completion_guard | external_limit | evidence_ids |
|---|---|---|---|---|---|
| ownership-1 | PostgreSQL conditional claim; broker acknowledgement is not ownership | 30-second proposal unsafe without tail bounds; 90-second report unmeasured. Proposed timeout 120s, lease 150s, heartbeat 20s for simulation only; measure and approve before use | Completion CAS requires current token/version and unexpired ownership; rejected stale completions cannot overwrite terminal state | Lease expiry cannot stop remote execution; unknown provider idempotency/billing leaves duplicate call risk | E1, E2, E3, P1 |

## Recovery and retry cases

| id | failure | action | budget | verification | evidence_ids |
|---|---|---|---|---|---|
| recovery-1 | Two workers race / heartbeat stops during model call | One atomic claim wins; sweeper invalidates expired token; old worker cannot commit | Persist attempts, max 3 total and 10-minute deadline as unapproved starting proposal | Planned race, expiry during call and stale completion checks | E1, E2, E3, P1 |
| recovery-2 | Response lost after provider success | Persist UNKNOWN\_OUTCOME, reconcile by provider request identity if supported; require recovery authority before blind costly replay | Unknown provider lookup/idempotency; bound retries and money budget after elicitation | Planned lost-response test; no exactly-once billing claim | E1, E2, E3, P1 |
| recovery-3 | Commit succeeds before broker ack | Redelivery finds DONE and acknowledges; dispatch outbox separately | Do not reset deadline/attempt count on restart | Planned commit-before-ack failure check | E1, E2, E3, P1 |
| recovery-4 | Retry schedule commit / ack gap; poison input | Persist next\_attempt\_at then ack; sweeper redispatches stranded due work; quarantine poison input | Exponential backoff+jitter within persisted total budget; manual replay authorized by unresolved role | Planned restart, stranded work and quarantine/replay checks | E1, E2, E3, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| domain-review | planned | P1 | Responsible reviewers and test environment unresolved. Review failure cases in the section tables. Artifact validation only checks document structure. |

## Open questions

- Who owns acceptance, recovery, escalation and release decisions?
- What are accepted receipt/quality/cost/freshness targets and representative workload?
- What runtime transaction, broker, provider idempotency and billing behavior actually applies?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
