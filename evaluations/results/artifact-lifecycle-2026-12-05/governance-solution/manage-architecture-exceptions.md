# Architecture Exception Register

Artifact: `manage-architecture-exceptions`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

EX-01 is a draft request only. The exact applicable architecture rule and screen operation are unknown; schedule approval supplies no exception or security acceptance.

## Context

Fictional governance-solution case. Version 1 local proposal only; no decisions, authority assignments, stakeholder acceptance, runtime verification or implementation are asserted. Scope: one educational application, two reported validation implementations and a proposed vendor boundary; their precise relationship is unknown. All costs and workload metrics remain unknown. Proposed accountable roles must accept responsibilities before execution. Related local artifacts: assess-boundary-and-team-alignment.md, facilitate-architecture-decision.md, prioritize-architecture-debt.md, communicate-architecture.md, map-business-capabilities.md, coordinate-cross-system-solution.md.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | evaluations/cases/artifact-lifecycle/governance-solution.md | Sponsor requests Kafka, microservices, three-week delivery and no additional infrastructure budget. |
| E2 | claim | evaluations/cases/artifact-lifecycle/governance-solution.md | Four developers maintain one educational application and report frequent shared changes to generation and approval rules; no history is supplied. |
| E3 | claim | evaluations/cases/artifact-lifecycle/governance-solution.md | Operations reports no team has accepted on-call for a new runtime. |
| E4 | observation | evaluations/cases/artifact-lifecycle/governance-solution.md | Workload, costs and formal decision-rights policy are absent from the case. |
| E5 | claim | evaluations/cases/artifact-lifecycle/governance-solution.md | Two applications reportedly contain curriculum validation; rule versions, actual duplication and ownership remain unverified. |
| E6 | claim | evaluations/cases/artifact-lifecycle/governance-solution.md | Vendor integration is proposed; vendor has not accepted an interface or date. |
| E7 | claim | evaluations/cases/artifact-lifecycle/governance-solution.md | Legacy screen may temporarily call persistence directly; delivery manager approved a milestone schedule, not an architecture exception or security risk. |
| P1 | proposal | Local authored governance proposal; not case evidence | Prefer reversible internal contracts initially; all owners, gates, controls and sequencing in this package are proposals awaiting explicit acceptance. |

## Exception requests

| id | rule | deviation | reason | scope | evidence_ids |
|---|---|---|---|---|---|
| requests-1 | Proposed rule to confirm: UI accesses persistence through application service enforcing policy and transaction boundary | One legacy screen may call persistence directly temporarily; implementation not established | Milestone pressure implied, not demonstrated necessity; first estimate service-layer remediation | EX-01 limited to one specifically inventoried legacy screen/operation and data set; identifiers unknown, so not eligible for execution | E1, E2, E3, E4, E5, E6, E7, P1 |
| requests-2 | Same proposed rule; validate normative authority before decision | No blanket bypass, new screens or additional operations covered | Compare service facade remediation, defer operation, or request limited containment; costs unknown | Exclude authorization bypass and uncontrolled data access; exact data sensitivity/security impact require assessment | E1, E2, E3, E4, E5, E6, E7, P1 |

## Compensating controls and exit

| id | control | owner | verification | expiry | evidence_ids |
|---|---|---|---|---|---|
| controls-1 | Proposed: preserve authorization, validation and transaction rules; parameterized access and least privilege; log access without sensitive payloads | Proposed maintainer plus security/data reviewer, not assigned | Planned code-path review and positive/negative authorization, rule and rollback tests; confirm controls before activation | Proposed expires at earlier of next milestone review or 21 days after any explicit approval; actual calendar date must be recorded before use; no approval exists | E1, E2, E3, E4, E5, E6, E7, P1 |
| controls-2 | Proposed monitor unauthorized attempts, rule errors and transaction failures; named support path and stop/disable action required | Existing runtime support owner unknown; request identification before activation | Planned review of logs/alerts and rehearsed disable path; exit by application-service route and removal of direct persistence access | No automatic renewal; at expiry remove/disable affected operation or obtain new explicit bounded decision; milestone date change does not extend it | E1, E2, E3, E4, E5, E6, E7, P1 |
| controls-3 | Preferred exit: implement application service facade; no unrelated refactoring | Proposed application maintainer; reviewer and priority unassigned | Planned regression and permission tests show original behavior preserved and bypass removed | Review before milestone or any scope/data/permission change; effort and actual date unresolved | E1, E2, E3, E4, E5, E6, E7, P1 |

## Exception decision record

| id | authority | evidence | decision | status | evidence_ids |
|---|---|---|---|---|---|
| decisions-1 | Architecture exception approver unidentified; formal rights policy absent | E7 records schedule approval only; no architecture-risk acceptance evidence | Not decided; request exact rule/screen/data/control/expiry details and authorized reviewer | Draft request; not approved or implemented | E1, E2, E3, E4, E5, E6, E7, P1 |
| decisions-2 | Security/data risk acceptance authority unidentified | No security assessment or acceptance supplied | Do not infer acceptance from delivery manager approval; residual bypass/security impact needs explicit assessment | Unaccepted risk; gate any deviation use | E1, E2, E3, E4, E5, E6, E7, P1 |
| decisions-3 | Escalation authority unknown; proposed sponsor identify delegate | No documented governance process supplied | Propose escalate missing owners or expiry breach to identified authority; do not normalize indefinite exception | Proposed process only; no escalation performed | E1, E2, E3, E4, E5, E6, E7, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| review-1 | planned | P1 | Responsible reviewers must validate case claims, ownership and acceptance conditions; no meeting or technical execution has occurred. Structure-only validation is recorded separately in validation report and construction log. |
| review-2 | planned | E4, P1 | Obtain missing evidence and record decision/revision rationale before implementing any recommendation; revisit on new workload, rule, ownership or contract evidence. |

## Open questions

- Which screen, operation, data and architecture rule are actually affected?
- Who can independently approve architecture exception and residual security/data risk?
- What dated milestone and rollback/disable owner bound the request?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
