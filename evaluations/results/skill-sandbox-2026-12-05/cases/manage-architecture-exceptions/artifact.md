# Architecture Exception Register

Artifact: `manage-architecture-exceptions`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

The workflow fits a bounded proposal for this synthetic case; no production mechanism, approval or executed domain verification is established.

## Context

Four developers; sponsor requests Kafka/microservices, three weeks, uninterrupted access and flat infrastructure cost. Source emails before save; historical document differs. Actual topology, transaction configuration and authority are unknown.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| F1 | observation | fixture/WORKSPACE.md | Synthetic brief: no architecture, quality target, exception or release approved; provider semantics, retention and topology unknown. |
| F2 | observation | fixture/PlanService.java and fixture/schema.sql | Incomplete source calls model, email then save; synthetic schema has unique drafts.request\_id; neither proves deployed transaction behavior. |
| F3 | observation | fixture/events.jsonl and fixture/old-architecture.md | e1 PlanCompleted v1 appears twice without rules\_version; historical revision-unknown document claims ActiveMQ and email after commit. |
| P1 | proposal | This local task analysis | All suggested controls and reviewers are proposed, with no organizational approval or runtime test. |

## Exception requests

| id | rule | deviation | reason | scope | evidence_ids |
|---|---|---|---|---|---|
| R1 | No accepted architecture rule supplied; proposed invariant: notify only durable successful drafts | Source emails before repository.save, while old document claims after commit | Existing implementation mismatch; no formal exception request or approval | Only synthetic generation workflow; no organization-wide waiver | F1, F2, F3, P1 |

## Compensating controls and exit

| id | control | owner | verification | expiry | evidence_ids |
|---|---|---|---|---|---|
| R2 | Prefer remediation with durable outcome/outbox; until validated, do not assert notification reliability | Application/operations authority unknown; proposed reviewer roles only | Plan save-failure and crash-after-send checks; local outbox cannot prove provider atomicity | No approved expiry; propose review before any release decision and close only with execution evidence | F1, F2, F3, P1 |

## Exception decision record

| id | authority | evidence | decision | status | evidence_ids |
|---|---|---|---|---|---|
| R3 | Risk acceptance authority unknown | WORKSPACE.md explicitly says no approved exception; no approval source supplied | Record candidate deviation for review, not accepted exception; compare remediation, defer release and bounded temporary waiver | Proposed; no waiver granted | F1, F2, F3, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | F1, F2, F3, P1 | Responsible owner must validate proposed invariants with real configuration, positive/negative cases and failure-boundary evidence; artifact script checks only document structure. |

## Open questions

- Which accepted rule would be violated, why, for how long, and who has evidenced authority to accept the bounded residual risk?
- Who owns operational execution and rollback? No ownership transfer is approved.
- Which deployed versions, retention horizon and transaction/provider behavior can be evidenced?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
