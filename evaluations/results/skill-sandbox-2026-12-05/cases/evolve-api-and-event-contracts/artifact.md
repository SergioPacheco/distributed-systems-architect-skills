# API and Event Contract Evolution Plan

Artifact: `evolve-api-and-event-contracts`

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

## Contract changes

| id | contract | change | semantic_risk | strategy | evidence_ids |
|---|---|---|---|---|---|
| R1 | PlanCompleted v1 → proposed v2 | Add rules\_version without assuming historic meaning | Missing policy version is unknown, not current rules; explicit null differs from absent | Consumer-first dual reader, quarantine unsupported semantics; retain original historical payload | F1, F2, F3, P1 |

## Producer and consumer matrix

| id | producer_version | consumer_version | expected_behavior | test_status | evidence_ids |
|---|---|---|---|---|---|
| R2 | v1 historical | v1 existing email consumer | Current behavior claimed, duplicate e1 may repeat email | Not executed | F1, F2, F3, P1 |
| R3 | v1 historical | v2 proposed reader | Accept envelope, preserve unknown policy; replay side effects disabled | Not executed | F1, F2, F3, P1 |
| R4 | v2 proposed | v1 existing reader | Forward compatibility unknown: test extra fields/enums and semantic handling | Not executed | F1, F2, F3, P1 |
| R5 | v2 proposed | v2 proposed reader | Validate explicit policy identity and consumer deduplication | Not executed | F1, F2, F3, P1 |

## Deprecation and rollback

| id | old_version | usage_evidence | exit_condition | rollback | evidence_ids |
|---|---|---|---|---|---|
| R6 | v1 | Historic duplicate sample only; consumer inventory and usage unknown | No retirement until owners, replay horizon and zero-old-client telemetry support agreed window | Retain v1 reader/upcaster; pause v2 producer on incompatibility; rollback cannot unsend mail or infer historic policy | F1, F2, F3, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | F1, F2, F3, P1 | Responsible owner must validate proposed invariants with real configuration, positive/negative cases and failure-boundary evidence; artifact script checks only document structure. |

## Open questions

- Which producer/consumer versions exist, what semantics change, and what historical/long-lived clients constrain retirement?
- Who owns operational execution and rollback? No ownership transfer is approved.
- Which deployed versions, retention horizon and transaction/provider behavior can be evidenced?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
