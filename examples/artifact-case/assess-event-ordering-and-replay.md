# Event Ordering and Replay Plan — fictional teaching-plan case

Artifact: `assess-event-ordering-and-replay`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Define ordering scope, replay safety, offsets, schema history and side-effect boundaries for event consumers.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Ordering contract

| id | stream | key | guarantee | gap_policy | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | Plan request events | request\_id | Required order per request; actual broker configuration unverified | Detect unexpected version and quarantine for reconciliation | P1 |

## Replay side-effect policy

| id | consumer | replay_action | side_effect_control | checkpoint | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | Plan status projection | Rebuild into isolated projection | Disable teacher email and model calls | Persist last processed offset/version with projection update where possible | P1 |

## Replay verification

| id | reference | comparison | stop_condition | execution_status | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | Fixture event history | Compare terminal state and event counts against expected fixtures | Stop on version gap or unintended external call | Planned rehearsal; not executed | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
