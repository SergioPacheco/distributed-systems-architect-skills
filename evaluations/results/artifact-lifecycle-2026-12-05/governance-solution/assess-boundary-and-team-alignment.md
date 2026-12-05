# System Boundaries and Team Ownership Assessment

Artifact: `assess-boundary-and-team-alignment`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Propose retaining one deployable application while testing internal boundaries. Shared rule changes are reported coupling, not measured proof of a service boundary.

## Context

Fictional governance-solution case. Version 1 local proposal only; no decisions, authority assignments, stakeholder acceptance, runtime verification or implementation are asserted. Scope: one educational application, two reported validation implementations and a proposed vendor boundary; their precise relationship is unknown. All costs and workload metrics remain unknown. Proposed accountable roles must accept responsibilities before execution. Related local artifacts: facilitate-architecture-decision.md, prioritize-architecture-debt.md, communicate-architecture.md, manage-architecture-exceptions.md, map-business-capabilities.md, coordinate-cross-system-solution.md.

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

## Responsibility map

| id | domain | module | data_owner | operational_owner | evidence_ids |
|---|---|---|---|---|---|
| ownership-1 | Generation and approval | Existing application; candidate internal modules | Business rule/data authority unidentified; propose process owner review | Existing runtime ownership not supplied; four developers are maintainers, not proven on-call owners | E1, E2, E3, E4, E5, E6, E7, P1 |
| ownership-2 | Curriculum validation | Two unnamed applications reported | Unverified; propose naming one rule steward and each application data custodian | Each runtime owner unknown; no new runtime owner accepted | E1, E2, E3, E4, E5, E6, E7, P1 |
| ownership-3 | Vendor exchange | Proposed adapter within existing application | Propose application owner for outbound data; vendor responsibilities unresolved | Propose existing support escalation only if accepted; vendor support path absent | E1, E2, E3, E4, E5, E6, E7, P1 |

## Change and coordination evidence

| id | boundary | observation | impact | alternative | evidence_ids |
|---|---|---|---|---|---|
| coupling-1 | Generation ↔ approval | Developers report frequent shared rule changes; no commit history available | Possible joint-change cost; frequency and incident impact unknown | Inspect representative change history before splitting; keep coordinated changes local | E1, E2, E3, E4, E5, E6, E7, P1 |
| coupling-2 | Application ↔ new services | Sponsor preference for microservices conflicts with absent operational acceptance | A new runtime would introduce unowned support obligations | Strengthen internal contracts before separate deployment | E1, E2, E3, E4, E5, E6, E7, P1 |
| coupling-3 | Two validation implementations | Reported overlap; semantics and versions not inspected | Consolidation could remove intentional policy differences | Compare rule catalogs and representative business outcomes first | E1, E2, E3, E4, E5, E6, E7, P1 |

## Boundary recommendation

| id | option | reason | reversibility | validation | evidence_ids |
|---|---|---|---|---|---|
| decision-1 | Keep current organization unchanged | Lowest immediate structural change; preserves reported shared-change friction | High reversibility; preserves existing boundaries | Planned baseline of change paths, workload and support responsibilities | E1, E2, E3, E4, E5, E6, E7, P1 |
| decision-2 | Recommended proposal: internal contracts in one deployable | Four developers can change generation and approval together while exposing explicit dependency direction: UI → application services → persistence | Introduce narrow seams incrementally; revert a seam through normal release rollback; data changes require separate analysis | Planned characterization tests and change-history review; propose maintainers review interfaces and process owner review semantics | E1, E2, E3, E4, E5, E6, E7, P1 |
| decision-3 | Conditional extraction; defer Kafka adoption | Independent scaling or isolation benefit unproven; costs unknown and new on-call unaccepted | Harder after data split or external consumers; avoid that commitment now | Revisit with isolation/workload evidence, support acceptance, total cost and budget decision; escalate ownership gap to identified decision authority before authorization | E1, E2, E3, E4, E5, E6, E7, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| review-1 | planned | P1 | Responsible reviewers must validate case claims, ownership and acceptance conditions; no meeting or technical execution has occurred. Structure-only validation is recorded separately in validation report and construction log. |
| review-2 | planned | E4, P1 | Obtain missing evidence and record decision/revision rationale before implementing any recommendation; revisit on new workload, rule, ownership or contract evidence. |

## Open questions

- Who has existing runtime support and escalation responsibility?
- Which representative changes demonstrate independent deployment or isolation needs?
- Who owns generation, approval and curriculum data and interface review?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
