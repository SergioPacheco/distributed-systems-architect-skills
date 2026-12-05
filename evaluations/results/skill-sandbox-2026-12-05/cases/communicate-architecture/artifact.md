# Architecture Communication Package — synthetic draft generation

Artifact: `communicate-architecture`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Proposed architecture communication package. Fits the identified concern; no service extraction, approval or production verification established.

## Context

Synthetic four-developer Java application. Teachers report ambiguous receipt; implementation, runtime configuration and transaction behavior are incomplete. Sponsor constraints are proposals, not accepted targets.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | fixture/WORKSPACE.md | Synthetic stakeholder reports and constraints; missing approvals, provider terms and production measurements. |
| E2 | observation | fixture/PlanService.java | Incomplete source calls model, email, then repository.save; transaction configuration absent. |
| E3 | observation | fixture/events.jsonl; fixture/schema.sql; fixture/telemetry.csv | Duplicate e1 v1 event lacks rules\_version; draft request\_id unique in synthetic schema; three samples each have 151 SQL statements. |
| P1 | proposal | This artifact | Rows describe proposed mechanisms, roles and tests; none is approval or executed domain verification. |

## Audience and message

| id | audience | question | key_message | detail_level | evidence_ids |
|---|---|---|---|---|---|
| audiences-1 | Sponsor / business | Can three weeks, uninterrupted access and flat infra cost all be met? | Proposal: prioritize durable receipt/findable drafts; feasibility and dates unapproved | Brief problem, options and decision requests | E1, E2, E3, P1 |
| audiences-2 | Engineering | Why not Kafka now? | Source ordering and duplicate events need correctness work; JMS dependency proves no topology | Technical appendix: local state, outbox, fencing, event compatibility | E1, E2, E3, P1 |
| audiences-3 | Operations | Who recovers accepted work? | Owner, retry limits, provider unknown outcomes and backlog policy need agreement | Runbook outline and measurable failure cases | E1, E2, E3, P1 |

## Decision briefing

| id | problem | proposal | tradeoff | request | evidence_ids |
|---|---|---|---|---|---|
| briefing-1 | Teacher receipt ambiguity and double clicks | Persist idempotent request then expose status; generation behind durable job protocol | Faster receipt adds recovery state; no guarantee of lower provider latency | Request agreement on receipt meaning, quality targets, scope and accountable roles; not sent | E1, E2, E3, P1 |
| briefing-2 | Email occurs before repository.save in source | Commit draft and notification intent before dispatch | Outbox reduces local publish gap but external email/model may duplicate | Request implementation/configuration evidence to resolve old-document contradiction; not sent | E1, E2, E3, P1 |

## Feedback and decision status

| id | source | feedback | response | status | evidence_ids |
|---|---|---|---|---|---|
| feedback-1 | fixture/WORKSPACE.md teacher statement | One teacher can review later if drafts remain findable | Use as a limited asynchronous-UX input, not all-user consent | Claim recorded; no new feedback or approval | E1, E2, E3, P1 |
| feedback-2 | fixture/WORKSPACE.md sponsor proposal | Kafka, microservices, three-week delivery, unchanged cost | Keep alternatives open pending workload/cost/support evidence | Proposed; no decision meeting or external message occurred | E1, E2, E3, P1 |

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
