# Worker Recovery and Concurrency Protocol

Artifact: `design-worker-recovery`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Propose durable job state, fenced attempts and bounded recovery. The lease/call mismatch is a risk hypothesis from unmeasured reports. Fencing a draft cannot prevent duplicate external charges.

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

## Durable execution transitions

| id | from_state | event | atomic_condition | to_state | evidence_ids |
|---|---|---|---|---|---|
| states-1 | Absent | Accept submission | Single transaction inserts request and job using stable client submission key | Ready; durable acceptance distinct from broker receipt | proposal, case-publication, case-worker, case-history, case-migration |
| states-2 | Ready or retry\_due | Claim | Atomic compare-and-update eligible status, deadline and next\_attempt; increment monotonic token and persisted attempt count | Running with owner token and lease expiry | proposal, case-publication, case-worker, case-history, case-migration |
| states-3 | Running | Heartbeat | Update only if token matches and lease still live; use database time | Running; expiry extended according to measured policy | proposal, case-publication, case-worker, case-history, case-migration |
| states-4 | Running | Complete | Single DB transaction checks current token, nonexpired lease and nonterminal state before inserting unique draft and setting completion | Completed; stale completion rejected without overwriting winner | proposal, case-publication, case-worker, case-history, case-migration |
| states-5 | Running expired | Reclaim | Sweeper atomically invalidates token before scheduling retry; evaluate ambiguous external call first | Retry\_wait or quarantined; old result cannot commit | proposal, case-publication, case-worker, case-history, case-migration |
| states-6 | Retry\_wait | Budget/deadline exhausted or permanent invalid input | Persist classification and terminal transition; never reset attempts at restart | Failed or quarantined; explicit authorized redrive only | proposal, case-publication, case-worker, case-history, case-migration |

## Lease and execution ownership

| id | claim | expiry_policy | completion_guard | external_limit | evidence_ids |
|---|---|---|---|---|---|
| ownership-1 | Atomic PostgreSQL claim; exact SQL awaits schema/version | Do not approve 30 seconds; measure tails, pauses and provider timeout; derive lease with safety margin and heartbeat; stopped heartbeat allows recovery | Completion and heartbeat require live current token; unique request draft remains secondary invariant | Timeout caps local wait, not provider execution; provider cancellation/idempotency unknown | proposal, case-publication, case-worker, case-history, case-migration |
| ownership-2 | Broker delivery is wake-up signal, job is source of truth | Acknowledge after durable completion or durable retry/quarantine handoff; sweep missed notifications | Duplicate message checks completed state before external call | Inspect provider stable idempotency key semantics, lifetime, billing and retrieve-result API before promising charge behavior | proposal, case-publication, case-worker, case-history, case-migration |

## Recovery and retry cases

| id | failure | action | budget | verification | evidence_ids |
|---|---|---|---|---|---|
| recovery-1 | Claim race | Only one token wins atomic predicate; losing worker performs no call | Persisted total attempt/deadline caps; numeric values require product cost and latency agreement | Planned concurrent claim test with token and call ledger; unexecuted | proposal, case-publication, case-worker, case-history, case-migration |
| recovery-2 | Expiry while provider runs and old worker returns | Fence old token; do not equate reclaim with cancellation; quarantine ambiguous call or use verified provider lookup before retry | No unbounded reclaim loop; retry only under explicit cost policy | Planned delayed response through lease expiry, heartbeat loss and stale commit; unexecuted | proposal, case-publication, case-worker, case-history, case-migration |
| recovery-3 | Lost provider response | Record ambiguous attempt; query provider if supported; otherwise require cost-aware recovery decision | Durable finite attempt budget includes ambiguous calls; values unresolved | Planned lost-response test and billing reconciliation; unexecuted | proposal, case-publication, case-worker, case-history, case-migration |
| recovery-4 | Commit before ack; restart with scheduled retry; poison input | Dedup terminal state; sweep stranded due jobs; isolate permanent malformed work with audit | Persist next\_attempt, attempts, deadline and failure reason; operations redrive authority unresolved | Planned crashes before/after commit and ack; prove no extra call for completed state; unexecuted | proposal, case-publication, case-worker, case-history, case-migration |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| runtime-gate | planned | proposal | Unexecuted: obtain representative environment and evidence, rehearse failure and compatibility cases, retain durable traces, review with accountable roles before approval. |

## Open questions

- What latency distributions, provider limits and heartbeat failure modes apply?
- What finite retry, total deadline and duplicate-charge budget is acceptable?
- Who may reclaim ambiguous attempts, issue refunds or redrive quarantine?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
