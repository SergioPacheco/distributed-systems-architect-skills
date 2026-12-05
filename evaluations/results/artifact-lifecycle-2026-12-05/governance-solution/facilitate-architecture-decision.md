# Architecture Decision Facilitation Record

Artifact: `facilitate-architecture-decision`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Prepared decision proposal, not a held meeting or accepted ADR: choose initial topology and evidence gates under a requested three-week schedule.

## Context

Fictional governance-solution case. Version 1 local proposal only; no decisions, authority assignments, stakeholder acceptance, runtime verification or implementation are asserted. Scope: one educational application, two reported validation implementations and a proposed vendor boundary; their precise relationship is unknown. All costs and workload metrics remain unknown. Proposed accountable roles must accept responsibilities before execution. Related local artifacts: assess-boundary-and-team-alignment.md, prioritize-architecture-debt.md, communicate-architecture.md, manage-architecture-exceptions.md, map-business-capabilities.md, coordinate-cross-system-solution.md.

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

## Alternative comparison

| id | option | benefit | tradeoff | evidence_needed | evidence_ids |
|---|---|---|---|---|---|
| options-1 | No architecture change | Avoids immediate restructuring and runtime additions | Leaves reported shared-rule friction and uncertain duplication | Baseline change effort, incident impact and whether deadline requires architecture work | E1, E2, E3, E4, E5, E6, E7, P1 |
| options-2 | Proposed internal modularity; one runtime | Supports coordinated rules and reversible interfaces without new runtime commitment | Does not provide independent service scaling or deployment; effort and cost unknown | Representative change history, workload, characterization test scope and existing support model | E1, E2, E3, E4, E5, E6, E7, P1 |
| options-3 | Microservices with Kafka | Potential independent operation and asynchronous decoupling if requirements justify it | Additional runtime and delivery complexity; no operational owner or incremental budget accepted | Isolation requirements, capacity, whole-life costs, on-call acceptance and interface/data ownership | E1, E2, E3, E4, E5, E6, E7, P1 |

## Decision rights and positions

| id | decision | authority | position | agreement_status | evidence_ids |
|---|---|---|---|---|---|
| rights-1 | Topology and architecture risk | Formal authority unknown; propose sponsor identify accountable architecture decision maker | Sponsor requests Kafka and microservices; developer coupling and operations support concerns are case claims | No consensus or approval supplied; schedule approval confers no architecture authority | E1, E2, E3, E4, E5, E6, E7, P1 |
| rights-2 | Scope, deadline and budget | Sponsor requests constraints; binding authority and milestone details unverified | Three-week request and no additional infrastructure budget; feasibility unknown | Request only; vendor date and team commitments absent | E1, E2, E3, E4, E5, E6, E7, P1 |
| rights-3 | Exception and security risk acceptance | Architecture authority and security/data risk authority must be identified separately | Delivery manager approved milestone schedule only | No exception or security approval | E1, E2, E3, E4, E5, E6, E7, P1 |

## Decision and review conditions

| id | recommendation | condition | dissent | review_trigger | evidence_ids |
|---|---|---|---|---|---|
| followup-1 | Prepare ADR recommending internal contracts first | Before commitment: confirm scope, decision authority, existing support and whether mandatory isolation contradicts recommendation | No actual meeting dissent recorded; sponsor technology preference differs from proposal | New change/workload/isolation evidence, accepted on-call, funding change or rule divergence; proposed architect maintains revision history | E1, E2, E3, E4, E5, E6, E7, P1 |
| followup-2 | Use common criteria without invented scores | Proposed agenda: required outcome → three-week scope → coupling evidence → operational capability → cost uncertainty → alternatives → authority and bounded decision | Weights and thresholds have not been agreed; trade-off remains unresolved | Decision owner to record explicit acceptance/rejection and rationale; no delivery guarantee until dependencies are accepted | E1, E2, E3, E4, E5, E6, E7, P1 |
| followup-3 | Bound ADR scope to initial application topology | Proposed handoff: link boundary assessment, exception request and vendor dependency plan; do not authorize deployment or consolidation | Unknown risk tolerance and absent vendor commitment remain open | Review before any data split, external contract commitment or exception expiry | E1, E2, E3, E4, E5, E6, E7, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| review-1 | planned | P1 | Responsible reviewers must validate case claims, ownership and acceptance conditions; no meeting or technical execution has occurred. Structure-only validation is recorded separately in validation report and construction log. |
| review-2 | planned | E4, P1 | Obtain missing evidence and record decision/revision rationale before implementing any recommendation; revisit on new workload, rule, ownership or contract evidence. |

## Open questions

- Who may decide topology, approve exceptions and accept security risk?
- Which business outcome is required in three weeks, and what may be deferred?
- What evidence would justify Kafka independently of technology preference?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
