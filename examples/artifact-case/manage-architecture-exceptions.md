# Architecture Exception Register — fictional teaching-plan case

Artifact: `manage-architecture-exceptions`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Control departures from architecture rules with bounded scope, compensating controls, accountable authority and expiry.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Exception requests

| id | rule | deviation | reason | scope | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | No presentation-to-repository dependency | Legacy screen still calls adapter | Proposed staged migration constraint | Named legacy controller only; exact class to inspect | P1 |

## Compensating controls and exit

| id | control | owner | verification | expiry | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | Restrict new callers to application service | Proposed module owner | Architecture test flags new violations | Review date and migration exit criteria require agreement | P1 |

## Exception decision record

| id | authority | evidence | decision | status | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | Not supplied | No approval evidence | No exception accepted by this document | Requested; review pending | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

1 structural completeness issue(s). This count is not an architecture quality score.
- Row ROW-3 has unresolved authority
