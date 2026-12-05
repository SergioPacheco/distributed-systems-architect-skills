# API and Event Contract Evolution Plan — fictional teaching-plan case

Artifact: `evolve-api-and-event-contracts`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Evolve producer/consumer contracts with explicit compatibility direction, schema semantics and retirement evidence.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Contract changes

| id | contract | change | semantic_risk | strategy | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | PlanCompleted event | Add optional rules\_version | Old consumers may ignore it; new consumers must handle old events | Keep field optional during compatibility window | P1 |

## Producer and consumer matrix

| id | producer_version | consumer_version | expected_behavior | test_status | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | v1 | v2 | Missing rules\_version uses explicitly documented fallback | Planned compatibility test; not executed | P1 |

## Deprecation and rollback

| id | old_version | usage_evidence | exit_condition | rollback | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | v1 | Usage telemetry not supplied | Retire only after approved consumer migration and retained-event policy | Keep readers able to handle v1 events during rollback | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
