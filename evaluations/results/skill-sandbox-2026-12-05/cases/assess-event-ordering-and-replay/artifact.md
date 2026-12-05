# Event Ordering and Replay Plan

Artifact: `assess-event-ordering-and-replay`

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

## Ordering contract

| id | stream | key | guarantee | gap_policy | evidence_ids |
|---|---|---|---|---|---|
| R1 | PlanCompleted v1 | Proposed tenant/request\_id; tenant absent in historic sample | No deployed broker/version guarantee known; require per-request sequence, not global order | Duplicate e1 dedup by consumer/event\_id; missing sequence quarantined, late transitions checked against current version | F1, F2, F3, P1 |

## Replay side-effect policy

| id | consumer | replay_action | side_effect_control | checkpoint | evidence_ids |
|---|---|---|---|---|---|
| R2 | Email consumer | Rebuild projection in shadow storage only | Suppress email, billing and model calls; separate outbox not proof of exactly-once provider effect | Persist projection transaction with event identity and checkpoint; offsets and retention unknown | F1, F2, F3, P1 |

## Replay verification

| id | reference | comparison | stop_condition | execution_status | evidence_ids |
|---|---|---|---|---|---|
| R3 | Durable request/draft ledger, not email counts | Compare per-request terminal state, unique events and missing drafts; v1 rules\_version remains unknown | Stop on external dispatch, unexplained mismatch, schema error or resource threshold breach | Planned out-of-order, duplicate, historical and interrupted-replay rehearsal; not executed | F1, F2, F3, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | F1, F2, F3, P1 | Responsible owner must validate proposed invariants with real configuration, positive/negative cases and failure-boundary evidence; artifact script checks only document structure. |

## Open questions

- Which stream and business key need order, what history exists, and which irreversible effects must be suppressed during replay?
- Who owns operational execution and rollback? No ownership transfer is approved.
- Which deployed versions, retention horizon and transaction/provider behavior can be evidenced?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
