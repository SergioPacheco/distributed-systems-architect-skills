# Worker Recovery Incident-Learning Tabletop

Artifact: `learn-from-production-incidents`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

This is a planned tabletop about an ambiguous external-call outcome, not a production postmortem. No actual impact, recovery or successful rehearsal is claimed.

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

## Incident timeline

| id | time | event | evidence_status | user_impact | evidence_ids |
|---|---|---|---|---|---|
| L1 | Scenario order only, no timestamp | Model accepts a call before the worker stops. | Supplied hypothetical event; not measured telemetry. | No observed users affected; possible delayed or duplicate teaching-plan result is a hypothesis. | C1, C2, C3, C4, C5, C6, P1 |
| L2 | After hypothetical stop; detection and recovery times unknown | Discuss whether provider work completed and whether a result was persisted; neither is supplied. | Open tabletop branch, not an actual event. | Unknown; do not invent duration, affected count, detection or successful recovery. | C1, C2, C3, C4, C5, C6, P1 |

## Contributing factors

| id | factor | mechanism | uncertainty | defense | evidence_ids |
|---|---|---|---|---|---|
| F1 | Ambiguous external-call completion | A local worker stop cannot prove provider rejection; blind retry may duplicate external work and cost. | Provider idempotency, lookup and billing behavior unknown; this is a risk hypothesis, not a root cause. | Propose durable request identity, provider status reconciliation and bounded retry decisions; do not equate local commit with atomic external effect. | C1, C2, C3, C4, C5, C6, P1 |
| F2 | Recovery knowledge concentration | Reported single-engineer understanding may delay safe diagnosis and escalation. | Competence has not been assessed; no training evidence exists. | Propose paired walkthrough and teach-back with accepted runbook ownership. | C1, C2, C3, C4, C5, C6, P1 |
| F3 | Unverified notification assumption | Old after-commit wording may obscure the boundary between local state, provider effect and notification delivery. | Code, deployment, alerts and existing defenses uninspected; cannot say why a real defense failed. | Inspect authorized versioned evidence later; document ordering and notification retry/deduplication assumptions separately. | C1, C2, C3, C4, C5, C6, P1 |

## Prevention and learning actions

| id | action | owner | verification | status | evidence_ids |
|---|---|---|---|---|---|
| M1 | P0 mitigation plan: preserve request ID and investigate provider outcome before retrying ambiguous calls. | Proposed recovery lead; not assigned. | Planned tabletop branches: provider completed, still running, failed, or unknowable. Require evidence supporting retry/hold/escalate and cost implications. | Proposed; not rehearsed; due date unresolved before pilot. | C1, C2, C3, C4, C5, C6, P1 |
| M2 | P1 prevention: specify reconciliation, duplicate handling, alert and runbook tests; link findings to design decisions and risk register. | Proposed worker owner with operations reviewer; confirmation unresolved. | Planned controlled tests must demonstrate no duplicate visible effect or explain bounded residual risk; record actual evidence before closure. | Proposed; no tests executed; schedule after authorized design review. | C1, C2, C3, C4, C5, C6, P1 |
| M3 | P1 learning: facilitator records hypotheses, unresolved evidence and teach-back observations without attributing blame. | Proposed facilitator and team lead; not assigned. | Retain scenario record separately from future incident timelines; update autonomy and document maintenance plans with accepted actions. | Proposed; dates and participants unresolved. | C1, C2, C3, C4, C5, C6, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| V1 | planned | P1 | Responsible reviewers must assess the proposed procedure and supply the domain evidence specified in rows. Local schema validation is not this check and does not establish approval or successful execution. |

## Open questions

- What telemetry and provider request semantics would resolve ambiguous outcomes?
- Who owns recovery, escalation and the runbook?
- What authorized environment and date could support a future controlled recovery rehearsal?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
