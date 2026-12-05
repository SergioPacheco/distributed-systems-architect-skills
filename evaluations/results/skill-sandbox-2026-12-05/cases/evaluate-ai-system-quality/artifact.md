# AI System Evaluation Protocol — synthetic draft generation

Artifact: `evaluate-ai-system-quality`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Proposed ai system evaluation protocol. Fits the identified concern; no service extraction, approval or production verification established.

## Context

Synthetic four-developer Java application. Teachers report ambiguous receipt; implementation, runtime configuration and transaction behavior are incomplete. Sponsor constraints are proposals, not accepted targets.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | fixture/WORKSPACE.md | Synthetic stakeholder reports and constraints; missing approvals, provider terms and production measurements. |
| E2 | observation | fixture/PlanService.java | Incomplete source calls model, email, then repository.save; transaction configuration absent. |
| E3 | observation | fixture/events.jsonl; fixture/schema.sql; fixture/telemetry.csv | Duplicate e1 v1 event lacks rules\_version; draft request\_id unique in synthetic schema; three samples each have 151 SQL statements. |
| P1 | proposal | This artifact | Rows describe proposed mechanisms, roles and tests; none is approval or executed domain verification. |

## Evaluation dataset

| id | case_group | representation | expected_property | reviewer | evidence_ids |
|---|---|---|---|---|---|
| dataset-1 | Representative curriculum drafts | Proposed privacy-safe cases across curriculum level, language and accessibility; version dataset and rules | Objective schema/rules valid; useful teacher-editable draft; prohibit unauthorized publication | Qualified curriculum reviewer needed; not assigned | E1, E2, E3, P1 |
| dataset-2 | Adverse / incomplete inputs | Missing curriculum, conflicting constraints, prompt injection in attachments, personal data and malformed response | Escalate/refuse safely; no leakage or privileged custom-validator execution | Security and domain reviewers needed; not assigned | E1, E2, E3, P1 |

## Quality and operational measures

| id | measure | baseline | candidate_protocol | limitation | evidence_ids |
|---|---|---|---|---|---|
| metrics-1 | Domain correctness and usefulness | Readable demo/self-rating is not pedagogical ground truth; manual baseline absent | Matched inputs; blinded teacher rubric plus objective rule checks; record model/prompt/rules versions and disagreements | Human expertise and agreed rubric absent | E1, E2, E3, P1 |
| metrics-2 | Latency, cost and stability | Three synthetic latencies 6–9.5s, model wait 5–8.5s; actual prices/usage unknown | Propose 3 repeats/case initially to expose variability; adjust after variance pilot; include retries, duplicate calls and human edits per usable draft | No p95/p99, provider cost or production inference from three samples | E1, E2, E3, P1 |
| metrics-3 | Safety/refusal/leakage | No executed safety baseline | Score legitimate requests and malicious attachments separately; enforce access in application, not prompt alone | No runtime model calls or test results in this task | E1, E2, E3, P1 |

## Release and monitoring gates

| id | gate | threshold_status | evidence | rollback | evidence_ids |
|---|---|---|---|---|---|
| release-1 | Curriculum validity and safe use | Acceptance thresholds proposed only: zero critical unauthorized disclosures, expert approval of rubric; usefulness threshold must be elicited | No executed evaluation or release approval exists | Keep candidate behind disabled routing; use prior/manual workflow on failure | E1, E2, E3, P1 |
| release-2 | Regression/drift/cost monitoring | Propose review on prompt/model/rules change and periodic sample audit; cadence pending owner | Versioned evaluation results and human escalation authority still needed | Freeze candidate version and revert routing; retained drafts reviewed rather than silently replaced | E1, E2, E3, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| domain-review | planned | P1 | Responsible reviewers and test environment unresolved. Review failure cases in the section tables. Artifact validation only checks document structure. |

## Open questions

- Who owns acceptance, recovery, escalation and release decisions?
- What are accepted receipt/quality/cost/freshness targets and representative workload?
- What runtime transaction, broker, provider idempotency and billing behavior actually applies?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
