# Data Exposure and Retention Assessment — resumed synthetic sandbox case

Artifact: `assess-data-exposure`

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

## Data flow inventory

| id | category | purpose | destination | classification | evidence_ids |
|---|---|---|---|---|---|
| inventory-1 | Teacher/course identifiers and prompt | Prepare requested draft | Application/model boundary in fixture source | Possible linkable data; actual classification and content not supplied | F1, F2, P1 |

## Exposure and retention controls

| id | surface | minimization | access_rule | retention | evidence_ids |
|---|---|---|---|---|---|
| controls-1 | Model request and response | Allowlist necessary curriculum fields; avoid direct identifiers where unnecessary | Authorize authenticated actor against requested resource before dispatch | Provider retention/deletion obligations require actual contract review | F1, F2, P1 |
| controls-2 | Telemetry and support logs | Prefer correlation ID and sanitized categories over raw prompts | Restrict authorized support access | Actual logging and backup policy absent; proposed review required | F1, F2, P1 |

## Disclosure verification

| id | scenario | method | limitation | owner | evidence_ids |
|---|---|---|---|---|---|
| verification-1 | Synthetic canary identifier in prompt and error path | Planned redaction, authorization and leakage fixtures | No local artifact check proves provider retention, deletion or universal absence of leakage | Proposed data/security/application owners unassigned | F1, F2, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| DOMAIN-1 | planned | P1 | Application/provider/production verification is not executed. Artifact script validation is separate. |

## Open questions

- Confirm responsible decision makers, full source/deployed revision, measurable targets and actual provider/operational contracts.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
