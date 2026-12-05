# Data Migration and Reconciliation Plan

Artifact: `plan-data-migration-and-reconciliation`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Reject a direct populated-column rename during mixed versions as the deployment plan. Propose expand/backfill/cutover/contract with old representation retained; no SQL or lock safety claim is made.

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

## Migration phases

| id | phase | change | compatibility | rollback_limit | evidence_ids |
|---|---|---|---|---|---|
| phases-1 | Inventory and rehearse | Obtain PostgreSQL version, actual old/new names, type/default/null/enum constraints, dependencies, indexes, key and volume; map all readers/writers | Old instances need old name; mapping and business status invariant must be approved | No DDL until version-specific lock/rewrite behavior, timeouts and restore rehearsal evidenced | proposal, case-publication, case-worker, case-history, case-migration |
| phases-2 | Expand | Add proposed new status representation without removing old column; deploy readers capable of both | New name is unspecified; choose defaults/null handling after schema review; do not assume instant lock-free add | Abort lock wait using reviewed timeout; retain original read/write path | proposal, case-publication, case-worker, case-history, case-migration |
| phases-3 | Compatible writes | Maintain old and new representations atomically in same DB transaction; for untouched old writers evaluate DB synchronization bridge or prevent mixed writes | New code alone dual-writing cannot capture old-instance writes; rehearse trigger/bridge semantics and recursion if selected | Revert new reads while bridge retains both; avoid drift and audit every mapping | proposal, case-publication, case-worker, case-history, case-migration |
| phases-4 | Backfill and verify | Resumable small conditional batches plus concurrent update capture | Do not overwrite newer live status with stale snapshot; all old writers remain supported | Pause/resume from checkpoint; no destructive conversion without archive and mapping | proposal, case-publication, case-worker, case-history, case-migration |
| phases-5 | Cutover | Switch new readers after complete reconciliation and workload/lock evidence; observe old-writer usage | Old instances continue via old column until retired; prove all readers/writers migrated | Reversible routing to old representation only while synchronized and compatible | proposal, case-publication, case-worker, case-history, case-migration |
| phases-6 | Contract | Remove old column/bridge only after measured zero usage, approved retention and successful restore rehearsal | No supplied evidence permits deletion today | Deletion is not ordinary rollback; restore may lose later writes unless capture and recovery verified | proposal, case-publication, case-worker, case-history, case-migration |

## Backfill and concurrent changes

| id | key_range | checkpoint | concurrent_write_policy | load_control | evidence_ids |
|---|---|---|---|---|---|
| backfill-1 | Discover stable ordered primary key; record bounded high-water mark | Persist last committed key, batch manifest, mapping version, counts and failed keys; advance only with batch commit | Conditional version compare/update or lock current row; capture writes after snapshot including inserts; retry conflicts; proposed same-transaction synchronization | Measure batch duration, WAL/replica lag, lock wait and service latency in representative environment; thresholds and sizes unapproved | proposal, case-publication, case-worker, case-history, case-migration |
| backfill-2 | Failed/malformed status and post-snapshot keys | Quarantine failed keys with cause; keyset rather than offset pagination; checkpoint restart must be idempotent | Reconcile repeatedly until captured delta drains at defined cut; preserve current authoritative value | Throttle/pause on approved limits; no runtime execution occurred | proposal, case-publication, case-worker, case-history, case-migration |

## Cutover acceptance

| id | invariant | comparison | owner | execution_status | evidence_ids |
|---|---|---|---|---|---|
| reconciliation-1 | Every original request preserved and status mapping equivalent | Compare full key sets both directions, counts, null/enum distributions, normalized per-key checksums and business transitions at consistent cut plus concurrent deltas; no unexplained discrepancies allowed | Proposed application/data owner; assignment unresolved | Unexecuted; schemas, mapping and snapshots missing | proposal, case-publication, case-worker, case-history, case-migration |
| reconciliation-2 | Mixed-version behavior and operational safety | Planned old/new read/write races, restart/resume, lock contention, defaults/constraints, backfill conflicts and restore; retain raw reports and audit | Proposed database/application/operations roles; assignments unresolved | Unexecuted; no test environment, DB version or measurements | proposal, case-publication, case-worker, case-history, case-migration |
| reconciliation-3 | Safe cutover and contraction | Evidence of zero old usage for agreed window, no unresolved quarantine, accepted reconciliation, tested routing rollback and separately approved destructive step | Proposed release/data owner; assignment unresolved | Unexecuted; duration and approvals absent | proposal, case-publication, case-worker, case-history, case-migration |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| runtime-gate | planned | proposal | Unexecuted: obtain representative environment and evidence, rehearse failure and compatibility cases, retain durable traces, review with accountable roles before approval. |

## Open questions

- What are deployed database version, actual schema, mapping, volume and dependent queries/jobs?
- Which old writers remain and can a synchronization bridge be implemented safely?
- What lock, lag and latency budgets govern batches and DDL?
- What retention, usage window, restore objectives and accountable approvals apply?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
