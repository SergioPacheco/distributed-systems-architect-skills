# Deployment and Connectivity Design — resumed synthetic sandbox case

Artifact: `design-deployment-and-connectivity`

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

## Deployment units

| id | unit | environment | dependencies | failure_domain | evidence_ids |
|---|---|---|---|---|---|
| units-1 | Existing application boundary and optional worker | Proposed isolated staging target; real deployment unknown | PostgreSQL and external model/email; JMS dependency is not deployed broker evidence | Failure domains and capacity must be discovered | F1, F2, P1 |

## Connectivity and identity matrix

| id | from | to | protocol | identity_and_controls | evidence_ids |
|---|---|---|---|---|---|
| connectivity-1 | Application or proposed worker | External model boundary | Proposed TLS HTTPS; actual endpoint/protocol configuration unknown | Scoped secret-store credential and egress policy to verify; no credentials requested | F1, F2, P1 |

## Operational readiness

| id | condition | behavior | verification | owner | evidence_ids |
|---|---|---|---|---|---|
| readiness-1 | Provider unavailable or request waiting | Bound retries and expose truthful state while retaining existing draft access where feasible | Planned health, dependency-outage, restart and reconciliation checks | Platform/application roles unresolved; no readiness approval | F1, F2, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| DOMAIN-1 | planned | P1 | Application/provider/production verification is not executed. Artifact script validation is separate. |

## Open questions

- Confirm responsible decision makers, full source/deployed revision, measurable targets and actual provider/operational contracts.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
