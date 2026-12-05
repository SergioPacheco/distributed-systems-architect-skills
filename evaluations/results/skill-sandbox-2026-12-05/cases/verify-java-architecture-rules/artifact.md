# Java Architecture Rule Verification Plan

Artifact: `verify-java-architecture-rules`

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

## Architecture rule catalog

| id | rule_id | invariant | scope | verification | evidence_ids |
|---|---|---|---|---|---|
| R1 | JAVA-01 | Proposed presentation must use application boundary rather than persistence adapter | Actual packages, compiled outputs, generated-code filters and JUnit/ArchUnit versions absent | Import scoped application classes, assert presentation count &gt; 0, then dependency rule; source incomplete | F1, F2, F3, P1 |
| R2 | JAVA-02 | Email must reflect committed durable outcome | PlanService.java source ordering; transaction configuration absent | Runtime failure/commit integration test, not a bytecode dependency assertion | F1, F2, F3, P1 |

## Positive and negative fixtures

| id | rule_id | conforming | violating | execution_status | evidence_ids |
|---|---|---|---|---|---|
| R3 | JAVA-01 | Proposed controller → application port | Proposed controller → repository adapter | Both planned; no Java build or class count available | F1, F2, F3, P1 |
| R4 | JAVA-02 | Committed save then one notification intent | Save failure produces no notification | Planned; no runtime test executed | F1, F2, F3, P1 |

## Legacy exception controls

| id | rule_id | exception | owner | expiry_or_exit | evidence_ids |
|---|---|---|---|---|---|
| R5 | JAVA-01 | No approved baseline or exceptions; do not ignore all packages to pass | Module and architecture decision owners unknown | Require scoped ticket, review date and exit evidence for any future exception | F1, F2, F3, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | F1, F2, F3, P1 | Responsible owner must validate proposed invariants with real configuration, positive/negative cases and failure-boundary evidence; artifact script checks only document structure. |

## Open questions

- Which approved boundary, real Java packages, build outputs, dependency versions and test discovery establish a nonempty architecture scope?
- Who owns operational execution and rollback? No ownership transfer is approved.
- Which deployed versions, retention horizon and transaction/provider behavior can be evidenced?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
