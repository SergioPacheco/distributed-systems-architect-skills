# Reliable Event Publication Design — resumed synthetic sandbox case

Artifact: `design-reliable-event-publication`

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

## Transaction and publication boundaries

| id | component | atomic_scope | external_effect | confirmation | evidence_ids |
|---|---|---|---|---|---|
| boundaries-1 | Request acceptance | Propose one PostgreSQL transaction for durable request plus outbox or job record | Broker send and model charge remain external | Commit establishes local durability; broker acknowledgement is not completion | F1, F2, P1 |

## Failure and recovery matrix

| id | failure | outcome | recovery | owner | evidence_ids |
|---|---|---|---|---|---|
| failures-1 | Crash after state commit before send | Current write/send/mark proposal can strand work | Atomic local outbox and bounded sweeper/reconciliation; tolerate stable-ID republication | Application and operations roles unassigned | F1, F2, P1 |
| failures-2 | Provider accepted call; worker loses response | A unique draft constraint does not prevent another paid call | Use provider idempotency/status lookup if actually supported; record residual duplicate cost | Provider integration owner and cost authority unresolved | F1, F2, P1 |

## Verification protocol

| id | scenario | invariant | method | execution_status | evidence_ids |
|---|---|---|---|---|---|
| verification-1 | Rollback, publish acknowledgement loss and consumer redelivery | Accepted work remains recoverable and repeated delivery does not repeat local transitions | Isolated fault matrix and correlated request/event/result ledger | Planned only; no database, broker or provider test executed | F1, F2, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| DOMAIN-1 | planned | P1 | Application/provider/production verification is not executed. Artifact script validation is separate. |

## Open questions

- Confirm responsible decision makers, full source/deployed revision, measurable targets and actual provider/operational contracts.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
