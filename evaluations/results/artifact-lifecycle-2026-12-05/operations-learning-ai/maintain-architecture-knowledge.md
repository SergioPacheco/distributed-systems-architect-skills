# AI Pilot Architecture Document Maintenance Plan

Artifact: `maintain-architecture-knowledge`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

The historical statement that notifications occur after commit remains an unverified claim about current behavior. Maintain provenance and reconcile against authorized code/deployment evidence before describing the system as current.

## Context

Fictional AI teaching-plan pilot. Scope is local artifact construction only. No provider calls, application inspection, recovery rehearsal, training or stakeholder contact. Proposed accountable roles require confirmation; dates remain unresolved. Version 1; retain revision history when evidence changes.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| C1 | claim | operations-learning-ai.md (fictional supplied case; no production evidence) | Pilot proposed for AI teaching-plan generation; availability/usability targets, baseline and production observation window are absent. |
| C2 | claim | operations-learning-ai.md (fictional supplied case; no production evidence) | One demo returned readable text; no pedagogy specialist evaluated it. Team suggests model self-rating proves quality. |
| C3 | claim | operations-learning-ai.md (fictional supplied case; no production evidence) | Model, prompt and rule versions, privacy-safe test set and costs are not supplied. |
| C4 | claim | operations-learning-ai.md (fictional supplied case; no production evidence) | Tabletop scenario: worker stops after model accepts a call. This is not a real incident; no incident timeline or production telemetry is supplied. |
| C5 | claim | operations-learning-ai.md (fictional supplied case; no production evidence) | One engineer reportedly understands recovery; no training or ownership handover has occurred. |
| C6 | claim | operations-learning-ai.md (fictional supplied case; no production evidence) | Old architecture document states notifications occur after commit; actual current code and deployment have not been inspected. |
| P1 | proposal | This planning exercise | All procedures, roles and gates below are proposed; no runtime test, training, stakeholder approval or production operation was executed. |

## Artifact ownership and freshness

| id | artifact | source_revision | owner | review_trigger | evidence_ids |
|---|---|---|---|---|---|
| I1 | Old architecture document: notification ordering; audience is implementers and operations. Actual location/title and linked decisions not supplied. | Historical revision, author date and relevant deployment are unknown. | Proposed architecture/document owner; not assigned. | Worker or transaction boundary changes, notification failures, deployment change or discovery of contradictory evidence. | C1, C2, C3, C4, C5, C6, P1 |
| I2 | Proposed recovery runbook and tabletop: ambiguous model-call outcomes; audience is responders and learners. | This output set is planning revision 1; runtime/source revision not inspected. | Proposed worker owner with recovery lead; not assigned. | Provider semantics, retries, persistence, alerting or ownership change; incident or rehearsal finding. | C1, C2, C3, C4, C5, C6, P1 |
| I3 | AI protocol and outcome/autonomy plans: human quality gates, targets and teach-back responsibilities | This output set is planning revision 1; candidate model/prompt/rule and dataset revisions absent. | Proposed evaluation lead with pedagogy reviewer and team lead; confirmation unresolved. | Any model/prompt/rule/dataset change, new human review, target decision, privacy finding or ownership handover. | C1, C2, C3, C4, C5, C6, P1 |

## Architecture drift review

| id | claim | source_comparison | drift_status | action | evidence_ids |
|---|---|---|---|---|---|
| D1 | Notifications occur after commit. | No actual source or deployment inspected; no production observation or current sequence diagram supplied. | Undetermined; do not mark as false or current. After-commit alone does not establish atomicity with provider or notification effect. | P0 annotate as historical/unverified; later compare exact commit and deployed configuration, transaction callback and notification dispatch evidence. | C1, C2, C3, C4, C5, C6, P1 |
| D2 | Reported recovery understanding implies team readiness. | Only reported single-engineer knowledge; no teach-back or accepted handover. | Team readiness unestablished; this is a learning gap, not proof of individual inability. | P1 link autonomy plan; update capability claims only with recorded demonstrations and explicit ownership acceptance. | C1, C2, C3, C4, C5, C6, P1 |
| D3 | Readable demo or self-rating proves AI teaching-plan quality. | No pedagogy evaluation, baseline, versioned dataset or cost measurements. | Unsupported quality inference; keep demo observation bounded to readability. | P0 link evaluation protocol and outcome plan; retain open quality conclusion until human-reviewed comparative evidence exists. | C1, C2, C3, C4, C5, C6, P1 |

## Maintenance actions

| id | action | owner | verification | retention | evidence_ids |
|---|---|---|---|---|---|
| M1 | Capture artifact identifiers, source commit, deployment version, reviewers and claim-to-evidence links after authorized inspection; reconcile observed sequence with historical rationale. | Proposed architecture owner and worker reviewer; not assigned. | Planned review record must cite inspected evidence and unresolved contradictions; link checks and timestamps alone do not prove semantic accuracy. | Preserve historical document/ADR as dated rationale. Supersede with explicit old/new links and reason; avoid silent overwrite. | C1, C2, C3, C4, C5, C6, P1 |
| M2 | On trigger, update current-state diagrams/runbooks and check links to evaluation, outcome and autonomy artifacts. | Proposed document owner; assign backup and acceptance before pilot. | Planned semantic peer review plus link integrity check; record scope, date, exact revisions and approval separately. Review frequency remains unresolved. | Archive obsolete operational instructions with prominent obsolete status; preserve provenance and decisions under an agreed access/retention policy. | C1, C2, C3, C4, C5, C6, P1 |
| M3 | Carry tabletop findings and human evaluation limitations into risks, runbooks and future decisions; do not label planning records as incidents or successful tests. | Proposed recovery and evaluation owners with document maintainer; unresolved. | Planned evidence of accepted change and reviewer confirmation; next verification is owner review of this inventory and authorized evidence-gathering plan. | Keep revision history and unresolved questions. Restrict/redact evaluation records and define deletion policy for personal/sensitive data before collection. | C1, C2, C3, C4, C5, C6, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| V1 | planned | P1 | Responsible reviewers must assess the proposed procedure and supply the domain evidence specified in rows. Local schema validation is not this check and does not establish approval or successful execution. |

## Open questions

- Where is the historical document and which source/deployment versions should it describe?
- Who accepts document ownership and trigger-based review responsibility?
- What authorized inspection evidence, review cadence and retention/access policy will maintain current-state claims?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
