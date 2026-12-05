# Architecture Knowledge Maintenance Plan — fictional teaching-plan case

Artifact: `maintain-architecture-knowledge`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Keep diagrams, decisions, dependencies, risks and runbooks aligned with code and runtime changes through ownership and review triggers.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Artifact ownership and freshness

| id | artifact | source_revision | owner | review_trigger | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | Worker recovery diagram | Current deployed revision not supplied | Proposed application owner | Lease or retry-policy change, incident or ownership transfer | P1 |

## Architecture drift review

| id | claim | source_comparison | drift_status | action | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | Notification is sent after commit | Inspect actual call order and transaction implementation | Unverified until code/runtime evidence reviewed | Update current-state diagram and preserve old ADR rationale | P1 |

## Maintenance actions

| id | action | owner | verification | retention | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | Link ADR to recovery runbook and conformance checks | Proposed architecture maintainer | Review changed diagrams against deployed revision | Keep superseded decisions with replacement links | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
