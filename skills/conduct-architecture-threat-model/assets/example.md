# Architecture Threat Model — fictional teaching-plan case

Artifact: `conduct-architecture-threat-model`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Construct an evidence-based threat model with assets, data flows, trust boundaries, abuse cases and verifiable mitigations.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Assets and trust boundaries

| id | asset | flow | trust_boundary | protection | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | Teaching draft | Teacher requests draft by ID | Browser to backend and organizational-unit scope | Backend authorization on every read; implementation to verify | P1 |

## Abuse cases and controls

| id | abuse | impact | mitigation | verification | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | Teacher guesses another unit request ID | Unauthorized draft disclosure | Enforce object-level authorization before returning content | Planned cross-unit negative test | P1 |

## Residual risk decisions

| id | risk | uncertainty | authority | decision_status | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | External provider retains prompt content | Retention contract unavailable | Data/security approval role to be assigned | Proposed assessment; no acceptance recorded | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
