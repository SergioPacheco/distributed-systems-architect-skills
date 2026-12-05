# Data Migration and Reconciliation Plan — resumed synthetic sandbox case

Artifact: `plan-data-migration-and-reconciliation`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Coordinating-assistant application to the unfinished sandbox case. Decisions and implementation/domain verification remain provisional.

## Context

The synthetic fixture has four developers, conflicting sponsor requests, ambiguous receipt and incomplete Java/SQL/docs. Only local source and artifact construction are available; no provider, deployment, approval or production evidence exists.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| F1 | observation | fixture/PlanService.java; fixture/schema.sql; fixture/old-architecture.md | Synthetic code invokes login, model, email and save in that order. Draft request uniqueness does not establish a transaction or external-call guarantee. Historical async/commit claims need reconciliation. |
| F2 | claim | fixture/WORKSPACE.md | Synthetic stakeholder reports and unapproved proposals; missing workload, contract, budget, ownership and production data remain explicit. |
| P1 | proposal | Coordinating assistant resumed task response | Proposed investigation/design controls, not observed behavior, accepted ownership or approved implementation. |

## Migration phases

| id | phase | change | compatibility | rollback_limit | evidence_ids |
|---|---|---|---|---|---|
| phases-1 | Expand | Propose additive status\_v2 rather than directly renaming requests.status while old readers run | Old instances retain old field; new reader supports missing new value | Old representation retained; destructive contract phase deferred | F1, F2, P1 |
| phases-2 | Cutover and contract | Cutover only after approved mapping and reconciliation | Retain mixed-version read/write policy through rollout | Code rollback does not reconstruct deleted data | F1, F2, P1 |

## Backfill and concurrent changes

| id | key_range | checkpoint | concurrent_write_policy | load_control | evidence_ids |
|---|---|---|---|---|---|
| backfill-1 | Stable request primary-key batches after inventory | Persist committed batch watermark and failed keys | Conditional version-aware updates or current-row locking; capture writes after snapshot | Measure locks, latency and replica/WAL impact before choosing batch limits | F1, F2, P1 |

## Cutover acceptance

| id | invariant | comparison | owner | execution_status | evidence_ids |
|---|---|---|---|---|---|
| reconciliation-1 | Preserve all request keys and equivalent domain status | Compare key sets, counts, null/enum distributions and per-key business invariants at a defined cut | Proposed data and application owners; no assignment accepted | Not executed; actual volume, version, mapping and lock behavior missing | F1, F2, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| DOMAIN-1 | planned | P1 | Application/provider/production verification is not executed. Artifact script validation is separate. |

## Open questions

- Confirm responsible decision makers, full source/deployed revision, measurable targets and actual provider/operational contracts.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
