# Data Exposure and Retention Assessment — fictional teaching-plan case

Artifact: `assess-data-exposure`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Trace sensitive data through services, models, logs and backups, and propose minimization, access and retention controls.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Data flow inventory

| id | category | purpose | destination | classification | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | Curriculum text | Generate draft activities | External model API | Proposed non-personal content; classification requires review | P1 |

## Exposure and retention controls

| id | surface | minimization | access_rule | retention | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | Application logs | Record request IDs and sanitized error category instead of full prompts | Restrict log access to authorized support roles | Policy and deletion window pending owner review | P1 |

## Disclosure verification

| id | scenario | method | limitation | owner | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | Prompt contains a synthetic student identifier | Run redaction and output-leakage tests with synthetic data | Passing cases do not prove absence of all leakage | Proposed security/data owner | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
