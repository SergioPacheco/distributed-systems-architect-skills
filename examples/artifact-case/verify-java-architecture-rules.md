# Java Architecture Rule Verification Plan — fictional teaching-plan case

Artifact: `verify-java-architecture-rules`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Turn Java module and dependency decisions into meaningful architecture checks with explicit import scope and non-vacuous test evidence.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Architecture rule catalog

| id | rule_id | invariant | scope | verification | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | JAVA-01 | Presentation classes must not depend directly on persistence adapters | Actual package prefixes and build outputs to inspect | Proposed ArchUnit dependency rule with nonempty scope assertion | P1 |

## Positive and negative fixtures

| id | rule_id | conforming | violating | execution_status | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | JAVA-01 | Controller calls application service | Controller calls repository adapter | Planned fixtures; Java tests not executed | P1 |

## Legacy exception controls

| id | rule_id | exception | owner | expiry_or_exit | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | JAVA-01 | None approved; legacy violations require explicit review | Architecture and module owners to be assigned | Remove baseline only when migration evidence supports it | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
