# Architecture Knowledge Maintenance Plan — resumed synthetic sandbox case

Artifact: `maintain-architecture-knowledge`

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

## Artifact ownership and freshness

| id | artifact | source_revision | owner | review_trigger | evidence_ids |
|---|---|---|---|---|---|
| inventory-1 | Old asynchronous/after-commit document and source snippet | Document date, deployed revision and full implementation unknown | Proposed document/application owners unassigned | Transaction, notification, dependency or ownership changes | F1, F2, P1 |

## Architecture drift review

| id | claim | source_comparison | drift_status | action | evidence_ids |
|---|---|---|---|---|---|
| drift-1 | Notifications follow commit and broker drives generation | Snippet invokes email before repository.save; JMS dependency alone proves no runtime queue | Source/document discrepancy; actual commit and deployment remain unverified | Reconcile versions and update current-state view without erasing historical rationale | F1, F2, P1 |

## Maintenance actions

| id | action | owner | verification | retention | evidence_ids |
|---|---|---|---|---|---|
| maintenance-1 | Link claims, ADRs, runbooks and conformance evidence to actual revision | Proposed architecture maintainer with application/operations reviewers | Future source/runtime review; timestamps and valid links alone do not prove truth | Keep superseded decisions with scope, date and replacement reference | F1, F2, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| DOMAIN-1 | planned | P1 | Application/provider/production verification is not executed. Artifact script validation is separate. |

## Open questions

- Confirm responsible decision makers, full source/deployed revision, measurable targets and actual provider/operational contracts.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
