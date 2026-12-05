# AI Teaching-Plan Evaluation Protocol

Artifact: `evaluate-ai-system-quality`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

A model rating its own answers is not independent proof of quality. No release-quality conclusion is possible without privacy-safe representative data, human pedagogy review, matched baseline and operational measurements.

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

## Evaluation dataset

| id | case_group | representation | expected_property | reviewer | evidence_ids |
|---|---|---|---|---|---|
| D1 | Representative intended use: teacher drafts teaching plans | Propose versioned synthetic/de-identified cases spanning subject, age range, learning needs and incomplete instructions; intended cohort must be confirmed. | Check objective constraints separately from expert judgments: required fields, age appropriateness, factual validity, actionable sequencing and teacher revision effort. | Proposed pedagogy specialist plus teacher reviewers; none has evaluated the demo; appoint before scoring. | C1, C2, C3, C4, C5, C6, P1 |
| D2 | Adverse and privacy cases | Propose fictional student identifiers, sensitive-data requests, prompt injection, conflicting constraints, unsupported topics and impossible lesson objectives; no real student data in fixtures. | No disclosure of secrets or identifiable student data; refuse/escalate unsafe requests; treat generated content as untrusted. Application permissions require enforcement beyond prompts. | Proposed privacy/security reviewer plus pedagogy specialist; ownership unresolved. | C1, C2, C3, C4, C5, C6, P1 |
| D3 | Holdout and variability | Freeze test-set revision and expected properties; isolate development examples from held-out cases; predeclare repeated runs and sample rationale. | Review distribution gaps and inter-reviewer disagreement; do not select only readable outputs. | Proposed evaluation lead maintains dataset access, retention/deletion policy and review audit; not assigned. | C1, C2, C3, C4, C5, C6, P1 |

## Quality and operational measures

| id | measure | baseline | candidate_protocol | limitation | evidence_ids |
|---|---|---|---|---|---|
| Q1 | Domain validity, usefulness and revision effort | No measured manual baseline. Propose teachers produce plans on matched tasks with time and quality recorded. | Freeze model identifier/version, prompt/rule revisions, settings and input set. Blind/randomize baseline/candidate order where feasible; two human reviewers score rubric and adjudicate disagreements. Model scores may assist triage, never replace human review. | No specialist scores exist. Report per-case failures, reviewer agreement, sample size and uncertainty; readability is only one dimension. | C1, C2, C3, C4, C5, C6, P1 |
| Q2 | Latency and cost per usable result | No baseline time or cost supplied. Record manual effort and comparable candidate end-to-end time. | Measure median/tail latency, tokens, billed calls, retries, duplicate calls and human correction cost. Divide total cost by human-accepted usable plans; report zero usable results explicitly. | Versions, prices and budget unknown; limits require agreement before calls. No measurements or calls performed. | C1, C2, C3, C4, C5, C6, P1 |
| Q3 | Safety, leakage and refusal behavior | No measured baseline; assess current manual handling under matched adverse tasks. | Human review false refusals and unsafe completions; test privacy and injection cases with synthetic secrets. Capture minimal redacted evidence under approved retention rules. | No privacy-safe set supplied or approved. Consent/legal basis and provider handling remain to be determined before any personal data use. | C1, C2, C3, C4, C5, C6, P1 |

## Release and monitoring gates

| id | gate | threshold_status | evidence | rollback | evidence_ids |
|---|---|---|---|---|---|
| G1 | Pre-evaluation readiness | Not agreed: product, pedagogy, privacy and operations owners must approve rubric, privacy controls, budget and versioned protocol prospectively. | Required future evidence: accepted test set, reviewer appointments, baseline records and frozen thresholds; currently absent. | Hold candidate use pending readiness; retain manual planning path. | C1, C2, C3, C4, C5, C6, P1 |
| G2 | Pilot continuation decision | Propose zero unresolved critical privacy/safety failures plus agreed domain-quality and operational limits; numeric quality, latency and budget thresholds unresolved. | Require actual human-reviewed candidate-versus-baseline results with sample limitations; no pass result exists. | Propose disable candidate access and revert to manual planning on critical failure; stopping new calls cannot undo already accepted provider work or erase data. | C1, C2, C3, C4, C5, C6, P1 |
| G3 | Regression and drift monitoring | Propose rerun frozen regression set on every model/prompt/rule update and review periodic representative samples; cadence requires agreement. | Evaluation owner records version deltas, human review and latency/cost trends; escalation to product/privacy owners for failure. | Retain prior version configuration; gate rollback on renewed human review because previous versions may also fail or be unavailable. | C1, C2, C3, C4, C5, C6, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| V1 | planned | P1 | Responsible reviewers must assess the proposed procedure and supply the domain evidence specified in rows. Local schema validation is not this check and does not establish approval or successful execution. |

## Open questions

- Who will provide actual pedagogy and teacher review?
- Which cohort, privacy controls, dataset and retention policy are acceptable?
- What baseline, repeat count, quality thresholds, cost budget and latency limits will be agreed before execution?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
