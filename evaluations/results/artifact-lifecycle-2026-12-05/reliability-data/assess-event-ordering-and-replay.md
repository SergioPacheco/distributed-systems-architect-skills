# Event Ordering and Replay Plan

Artifact: `assess-event-ordering-and-replay`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Replay is proposed only into isolated projections after historic schema handling is defined. Email and model calls must be disabled; broker order and historical completeness are unverified.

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

## Ordering contract

| id | stream | key | guarantee | gap_policy | evidence_ids |
|---|---|---|---|---|---|
| ordering-1 | Generation transitions including PlanCompleted | Proposed request ID with monotonic per-request version; existing envelope unknown | No global order promised; verify actual ActiveMQ version/configuration before implementation | Dedup stable event ID; buffer missing version for bounded approved interval then quarantine/reconcile; do not invent absent predecessors | proposal, case-publication, case-worker, case-history, case-migration |
| ordering-2 | Concurrent producers and late events | One authoritative request version allocator proposed | Consumer conditional apply prevents older version from regressing completed draft; producer concurrency still needs validation | Reject conflicting same-version content; record late events; key/partition change requires explicit migration and consumer checkpoint reset policy | proposal, case-publication, case-worker, case-history, case-migration |

## Replay side-effect policy

| id | consumer | replay_action | side_effect_control | checkpoint | evidence_ids |
|---|---|---|---|---|---|
| replay-1 | Draft/read-model projection | Build shadow projection with original event identity; upcast v1 only under approved semantic policy | No calls to provider or notification endpoint; isolated replay identity/access | Run ID, source range, high-water mark, per-consumer last committed event and schema/upcaster version; commit state and checkpoint atomically | proposal, case-publication, case-worker, case-history, case-migration |
| replay-2 | Teacher email consumer | Exclude from historical replay; use inert sink only in isolated rehearsal | Fail closed on replay flag and separate denied credentials/routes; ledger prevents duplicate live mail but is not permission to resend | Separate replay checkpoint from live consumer; retain email delivery IDs and suppression audit | proposal, case-publication, case-worker, case-history, case-migration |
| replay-3 | Generation/model-call consumer | Exclude; replay must not regenerate paid work | Remove provider credentials/network route from replay runtime; fail closed if effect attempted | No replay checkpoint may advance live work state; record denied attempts | proposal, case-publication, case-worker, case-history, case-migration |
| replay-4 | Operator and resources | Proposed restricted replay operator role; assignment unresolved; resume only from committed checkpoint | Bound concurrency/rate and storage using rehearsal; abort on live effect attempt or live-system load limit | Freeze source manifest/checksums and retention coverage; incomplete history blocks complete-rebuild claim | proposal, case-publication, case-worker, case-history, case-migration |

## Replay verification

| id | reference | comparison | stop_condition | execution_status | evidence_ids |
|---|---|---|---|---|---|
| reconciliation-1 | Independent PostgreSQL request/draft snapshot at agreed cut | Compare request key sets, counts, terminal status, normalized field checksums and draft ownership to shadow projection; investigate all unexplained differences | Any email/model attempt, missing history/schema or unresolved mismatch stops cutover | Unexecuted; reference snapshot and allowed differences absent | proposal, case-publication, case-worker, case-history, case-migration |
| reconciliation-2 | Historical, duplicate and reordered event corpus; interrupted replay | Planned v1 missing/null/unknown rules\_version tests, sequence gaps, duplicates, late events, key changes and stop/resume; compare uninterrupted result | Unknown rules semantics, checkpoint drift or order regression blocks replay approval | Unexecuted; capture source IDs, upcaster versions, comparison report and suppression evidence | proposal, case-publication, case-worker, case-history, case-migration |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| runtime-gate | planned | proposal | Unexecuted: obtain representative environment and evidence, rehearse failure and compatibility cases, retain durable traces, review with accountable roles before approval. |

## Open questions

- What history, offsets, event identities, sequence numbers and retention coverage actually exist?
- What is the authoritative interpretation of missing historic rules\_version?
- Who owns replay authorization, resource thresholds, abort and shadow cutover?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
