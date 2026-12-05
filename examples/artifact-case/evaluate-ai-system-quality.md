# AI System Evaluation Protocol — fictional teaching-plan case

Artifact: `evaluate-ai-system-quality`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Evaluate AI usefulness, correctness, safety, latency and cost with representative cases, baselines and human review.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Evaluation dataset

| id | case_group | representation | expected_property | reviewer | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | Curriculum edge cases | Synthetic plan inputs with boundary hour allocations | Backend rules reject invalid structure regardless of prose quality | Teaching-domain reviewer required; not yet assigned | P1 |

## Quality and operational measures

| id | measure | baseline | candidate_protocol | limitation | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | Usable draft rate | Manual/current process evidence unavailable | Blind rubric review plus deterministic rule checks | No numerical quality result claimed before execution | P1 |

## Release and monitoring gates

| id | gate | threshold_status | evidence | rollback | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | Cross-unit disclosure and invalid tool use | Access properties required; exact acceptance suite to agree | Planned adverse tests and human review | Disable new generation while retaining existing drafts | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
