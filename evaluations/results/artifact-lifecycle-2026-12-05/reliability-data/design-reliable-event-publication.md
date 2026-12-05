# Reliable Event Publication Design

Artifact: `design-reliable-event-publication`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Propose a PostgreSQL job first; if broker distribution is needed, use an atomic outbox. Write/send/mark has loss and duplication windows. A unique draft protects storage, not model billing.

## Context

Fictional case only. Scope: local artifact construction. No application, provider, broker or database operations executed. All runtime checks are planned and unexecuted. Named roles below are proposed accountabilities, not assignments. No approval or production-readiness claim.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| case-goal | observation | reliability-data.md paragraph 1 | Fictional teacher submission and later draft review; no approved quality targets or architecture. |
| case-publication | claim | reliability-data.md paragraph 2 | Proposed PostgreSQL write/send/mark sequence; ActiveMQ reportedly operated; configuration and provider contract absent. |
| case-worker | claim | reliability-data.md paragraph 2 | Proposed 30-second lease, reported 90-second calls without measurements, stale return possible, sponsor claims unique draft ensures one charge. |
| case-history | observation | reliability-data.md paragraph 3 | Historic PlanCompleted v1 lacks rules\_version; new readers expect it; some consumers email teachers; replay requested. |
| case-migration | observation | reliability-data.md paragraph 3 | Populated status rename requested during mixed application versions; database version, volume, locks, schemas and test environment absent. |
| proposal | proposal | Local design analysis of reliability-data.md; not an approved decision | The following safeguards and investigations are proposed; no runtime validation or stakeholder approval has occurred. |

## Transaction and publication boundaries

| id | component | atomic_scope | external_effect | confirmation | evidence_ids |
|---|---|---|---|---|---|
| boundaries-1 | Current proposal | Request state commits separately from broker send and sent marker | Paid model call occurs downstream and is outside both transactions | A broker acknowledgement cannot prove processing; acknowledgement configuration unknown | proposal, case-publication, case-worker, case-history, case-migration |
| boundaries-2 | Single-store job alternative | Persist accepted request and job in one PostgreSQL transaction; worker polls atomic claims | External model remains non-atomic | Simplest candidate for submit/later-review; workload and latency targets required before selection | proposal, case-publication, case-worker, case-history, case-migration |
| boundaries-3 | Proposed polling outbox | Commit request and immutable event ID/outbox row together; relay only committed rows | Send stable event ID; separate marker transaction after confirmed publication | At-least-once publication; broker persistence/confirmation semantics must be checked for actual ActiveMQ version | proposal, case-publication, case-worker, case-history, case-migration |
| boundaries-4 | CDC and coordination alternatives | CDC needs retained log, connector offsets and operations capability; distributed transaction needs supported DB/broker coordinator | Neither wraps an ordinary paid HTTP call | Do not select CDC or XA solely because broker reportedly exists; compare recovery complexity and required latency | proposal, case-publication, case-worker, case-history, case-migration |
| boundaries-5 | Relay concurrency and consumer scope | Claim outbox rows with expiring token; fence sent update; preserve per-request version order | Consumer dedup event ID in same transaction as local mutation, scoped to consumer identity | Persist retry attempts/next-attempt; budget and retention await requirements; retain dedup and source records through replay horizon | proposal, case-publication, case-worker, case-history, case-migration |

## Failure and recovery matrix

| id | failure | outcome | recovery | owner | evidence_ids |
|---|---|---|---|---|---|
| failures-1 | Commit without send | Current proposal can strand work | Atomic outbox plus sweeper scans committed unsent events; reconcile accepted IDs to job/event IDs | Proposed application/operations roles; assignment unresolved | proposal, case-publication, case-worker, case-history, case-migration |
| failures-2 | Send without mark or acknowledgement lost | Relay cannot know whether broker accepted; resend may duplicate | Retry same event ID; consumer transaction dedup; do not generate fresh identity | Proposed messaging/application roles; assignment unresolved | proposal, case-publication, case-worker, case-history, case-migration |
| failures-3 | Database rollback | No durable acceptance should be visible | Never publish before commit; fault inject rollback; client retry uses stable submission identity | Proposed application role | proposal, case-publication, case-worker, case-history, case-migration |
| failures-4 | Broker unavailable or poison event | Backlog grows or one item blocks progress | Durable retry/backoff with finite approved budget; quarantine malformed payload; alert on age and count; authorized redrive preserves ID | Proposed operations role; thresholds unresolved | proposal, case-publication, case-worker, case-history, case-migration |
| failures-5 | Consumer commit before acknowledgement | Redelivery after successful local work | Dedup local effect; reconcile terminal job state; do not re-call model for completed job | Proposed worker role | proposal, case-publication, case-worker, case-history, case-migration |
| failures-6 | Model returns but response/commit lost | Unique draft row may reject duplicate save after two charged calls | Reject sponsor claim; inspect provider idempotency/retrieval contract and usage ledger; quarantine ambiguous billing if unsupported | Proposed product/provider integration roles | proposal, case-publication, case-worker, case-history, case-migration |

## Verification protocol

| id | scenario | invariant | method | execution_status | evidence_ids |
|---|---|---|---|---|---|
| verification-1 | Crash at each DB/send/mark boundary | Every accepted request becomes recoverable; duplicate delivery causes one local state transition | Planned fault injection with event IDs, DB snapshots, broker confirmations and consumer receipts; reconcile counts and keys | Unexecuted; environment absent | proposal, case-publication, case-worker, case-history, case-migration |
| verification-2 | Concurrent relays, poison and outage recovery | No lost accepted work; bounded retries; observable backlog | Planned races, restart, malformed payload and unavailable-broker rehearsal; record oldest age, duplicates, quarantine and recovery audit | Unexecuted; no delivery guarantee accepted | proposal, case-publication, case-worker, case-history, case-migration |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| runtime-gate | planned | proposal | Unexecuted: obtain representative environment and evidence, rehearse failure and compatibility cases, retain durable traces, review with accountable roles before approval. |

## Open questions

- What are acceptance durability, response time, backlog age, throughput and retention targets?
- Which ActiveMQ product/version, persistence, confirmation and redelivery settings exist?
- Who owns publisher alerts, reconciliation and quarantined-event redrive?
- Can provider deduplicate calls by stable request identity, and for how long?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
