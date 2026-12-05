# Business Capability and System Map

Artifact: `map-business-capabilities`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Partial candidate capability map of the supplied educational context, not an enterprise inventory. Curriculum validation overlap and all business ownership require confirmation.

## Context

Fictional governance-solution case. Version 1 local proposal only; no decisions, authority assignments, stakeholder acceptance, runtime verification or implementation are asserted. Scope: one educational application, two reported validation implementations and a proposed vendor boundary; their precise relationship is unknown. All costs and workload metrics remain unknown. Proposed accountable roles must accept responsibilities before execution. Related local artifacts: assess-boundary-and-team-alignment.md, facilitate-architecture-decision.md, prioritize-architecture-debt.md, communicate-architecture.md, manage-architecture-exceptions.md, coordinate-cross-system-solution.md.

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

## Business capabilities

| id | capability | outcome | process_owner | source_status | evidence_ids |
|---|---|---|---|---|---|
| capabilities-1 | Educational generation | Produce educational outputs; precise business output unknown | Not identified; propose generation process steward | Inferred capability from reported generation rules; terminology unconfirmed | E1, E2, E3, E4, E5, E6, E7, P1 |
| capabilities-2 | Educational approval | Apply approval rules; precise authorization/outcome unknown | Not identified; propose approval process steward | Inferred capability from reported approval rules | E1, E2, E3, E4, E5, E6, E7, P1 |
| capabilities-3 | Curriculum validation | Assess curriculum against applicable versioned rules | Not identified in either application | Reported in two applications; semantics and equivalence unverified | E1, E2, E3, E4, E5, E6, E7, P1 |

## Capability and application mapping

| id | capability | application | data | owner | evidence_ids |
|---|---|---|---|---|---|
| systems-1 | Generation and approval | One educational application maintained by four developers | Generation/approval rules and related records inferred; schema and authority unknown | Maintainers reported; business/data authority not supplied | E1, E2, E3, E4, E5, E6, E7, P1 |
| systems-2 | Curriculum validation | Reported application A (descriptive placeholder, actual name unknown) | Rule catalog/version, effective dates and curriculum input unknown | Application representative and rule steward unverified | E1, E2, E3, E4, E5, E6, E7, P1 |
| systems-3 | Curriculum validation | Reported application B (descriptive placeholder, actual name unknown) | Same conceptual area; actual duplicate data or policy not established | Business and technical ownership unverified | E1, E2, E3, E4, E5, E6, E7, P1 |
| systems-4 | Vendor-supported process: capability not yet specified | Proposed vendor integration; relation to validation/generation unconfirmed | Payload, identity and data ownership unknown | Vendor and internal integration owners unaccepted | E1, E2, E3, E4, E5, E6, E7, P1 |

## Coordination opportunities

| id | observation | option | impact | validation | evidence_ids |
|---|---|---|---|---|---|
| roadmap-1 | Shared generation/approval changes may reflect one business policy | Coordinate rule stewardship and internal interfaces rather than force separate services | Preserves joint evolution; could constrain independent releases if later needed | Planned process-owner terminology review and representative change analysis | E1, E2, E3, E4, E5, E6, E7, P1 |
| roadmap-2 | Two applications reportedly validate curriculum | Compare catalogs, versions, outcomes and legitimate variants; coexist under shared governance first | Potential to reduce drift; actual savings and duplication unknown | Planned business scenario comparison; no assumption one application is authoritative | E1, E2, E3, E4, E5, E6, E7, P1 |
| roadmap-3 | Consolidation is conditional, not a default | Choose common module/service only for established equivalence and accepted ownership; preserve explicit variants otherwise | Common module coordinates releases; service adds runtime dependency; coexistence retains maintenance burden | Decision after owner identification, rule comparison, workload and support assessment | E1, E2, E3, E4, E5, E6, E7, P1 |
| roadmap-4 | Vendor dependency not committed | Bound roadmap: clarify business need → establish interface and ownership → rehearse → consider cutover | Avoids presenting unaccepted external work as part of firm delivery | Ask leadership which outcome is required and which dependencies may be deferred; requests prepared locally only | E1, E2, E3, E4, E5, E6, E7, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| review-1 | planned | P1 | Responsible reviewers must validate case claims, ownership and acceptance conditions; no meeting or technical execution has occurred. Structure-only validation is recorded separately in validation report and construction log. |
| review-2 | planned | E4, P1 | Obtain missing evidence and record decision/revision rationale before implementing any recommendation; revisit on new workload, rule, ownership or contract evidence. |

## Open questions

- What do generation and approval mean to process owners?
- Are curriculum rules equivalent, intentionally different, or simply different versions?
- Are the two validation applications related to the educational application, and what vendor capability is required?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
