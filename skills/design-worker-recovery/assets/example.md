# Worker Recovery and Concurrency Protocol — fictional teaching-plan case

Artifact: `design-worker-recovery`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Specify durable job ownership, lease expiry, retry budgets and stale-worker protection without assuming external calls execute once.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Durable execution transitions

| id | from_state | event | atomic_condition | to_state | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | RECEIVED | Worker claims job | Compare current state and increment execution token in one transaction | PROCESSING | P1 |

## Lease and execution ownership

| id | claim | expiry_policy | completion_guard | external_limit | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | One current execution token per request | Heartbeat plus recovery sweep; durations require measurement | Persist result only if supplied token equals current token | An old provider call can continue and incur cost | P1 |

## Recovery and retry cases

| id | failure | action | budget | verification | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | Worker returns after lease was reclaimed | Reject stale token completion; preserve current result | Persist maximum attempts and deadline; values proposed later | Planned concurrent-attempt test; not executed | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
