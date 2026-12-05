# Reliable Event Publication Design — fictional teaching-plan case

Artifact: `design-reliable-event-publication`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Design the boundary between a durable business update and downstream event publication, including outbox alternatives, duplicates and recovery.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Transaction and publication boundaries

| id | component | atomic_scope | external_effect | confirmation | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | Plan service | Plan request and outbox row in one proposed PostgreSQL transaction | Broker publication occurs after commit | Broker acknowledgement confirms acceptance, not plan completion | P1 |

## Failure and recovery matrix

| id | failure | outcome | recovery | owner | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | Publisher crashes after broker confirmation | Event may be published twice | Re-publish with stable event ID; consumer deduplicates locally | Proposed messaging operations role | P1 |

## Verification protocol

| id | scenario | invariant | method | execution_status | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | Database rollback | No committed request or publishable outbox row remains | Inject rollback in an isolated database and inspect rows/events | Planned; no runtime test executed | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
