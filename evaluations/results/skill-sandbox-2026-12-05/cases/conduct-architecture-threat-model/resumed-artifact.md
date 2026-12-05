# Architecture Threat Model — resumed synthetic sandbox case

Artifact: `conduct-architecture-threat-model`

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

## Assets and trust boundaries

| id | asset | flow | trust_boundary | protection | evidence_ids |
|---|---|---|---|---|---|
| boundaries-1 | Teaching draft and course/teacher relationship | Browser IDs and prompt enter generation service | Untrusted browser to application authorization and external model boundary | Snippet shows login check; object authorization and provider policy remain unverified | F1, F2, P1 |

## Abuse cases and controls

| id | abuse | impact | mitigation | verification | evidence_ids |
|---|---|---|---|---|---|
| threats-1 | Authenticated user substitutes another teacher/course ID | Possible unauthorized disclosure or modification; exploitability not demonstrated | Propose server-side actor/resource/action policy and delayed-job recheck | Planned positive/negative cross-scope fixtures | F1, F2, P1 |
| threats-2 | Model output or custom validator supplies privileged instructions | Unsafe action if application grants authority to untrusted content | Treat output as data, escape rendering and isolate/allowlist validator capabilities | Planned hostile-content fixtures; no model/admin tools called | F1, F2, P1 |

## Residual risk decisions

| id | risk | uncertainty | authority | decision_status | evidence_ids |
|---|---|---|---|---|---|
| residual-1 | Provider receives prompt data | Classification, retention and terms absent | Qualified data/security owner must decide actual permitted disclosure | No risk acceptance or security approval recorded | F1, F2, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| DOMAIN-1 | planned | P1 | Application/provider/production verification is not executed. Artifact script validation is separate. |

## Open questions

- Confirm responsible decision makers, full source/deployed revision, measurable targets and actual provider/operational contracts.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
