# Architecture Implementation and Conformance Plan — resumed synthetic sandbox case

Artifact: `guide-architecture-implementation`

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

## Implementation slices

| id | slice | requirement | acceptance | owner | evidence_ids |
|---|---|---|---|---|---|
| slices-1 | Establish accepted request lifecycle | Teacher can distinguish receipt and return later | Define durable acceptance before claiming success; test planned | Proposed backend/product owners unassigned | F1, F2, P1 |
| slices-2 | Separate generation and notification boundaries | Avoid misleading ready notification before persistent draft | Inspect actual transaction and choose durable dispatch policy; tests planned | Application and integration owners not agreed | F1, F2, P1 |

## Architecture conformance

| id | rule | implementation_check | deviation | decision_reference | evidence_ids |
|---|---|---|---|---|---|
| conformance-1 | Presentation delegates to application policy; model cannot approve plans | Inspect full packages/build and add meaningful static plus runtime checks | Source snippet alone cannot establish whole-system conformance | All ADRs remain proposed; sponsor schedule is not design approval | F1, F2, P1 |

## Delivery and outcome gates

| id | stage | entry_criteria | rollback | outcome_review | evidence_ids |
|---|---|---|---|---|---|
| rollout-1 | Review then fixture rehearsal then bounded pilot | Obtain policy/contract/owner agreement and actual compatibility/recovery evidence | Disable new submissions while preserving accepted jobs; external calls may already have incurred costs | No production window or outcome result exists; agree measurement before pilot | F1, F2, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| DOMAIN-1 | planned | P1 | Application/provider/production verification is not executed. Artifact script validation is separate. |

## Open questions

- Confirm responsible decision makers, full source/deployed revision, measurable targets and actual provider/operational contracts.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
