# Architecture Decision Facilitation Record — fictional teaching-plan case

Artifact: `facilitate-architecture-decision`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Lead a reviewable choice by connecting evidence, alternatives, trade-offs, decision rights and actual approval conditions.

## Context

Synthetic teaching-plan generation example. All rows are proposals or scenario assumptions; no runtime test, approval or organizational assignment occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| P1 | proposal | Repository-authored fictional exercise | Illustrative architecture proposal for a teaching-plan generation system; not an observation or approved design. |

## Alternative comparison

| id | option | benefit | tradeoff | evidence_needed | evidence_ids |
|---|---|---|---|---|---|
| ROW-1 | Database-backed job worker | Uses existing durable store | Polling load and recovery semantics require design | Measure queue demand and worker recovery behavior | P1 |

## Decision rights and positions

| id | decision | authority | position | agreement_status | evidence_ids |
|---|---|---|---|---|---|
| ROW-2 | Generation execution approach | Architecture/product owner not supplied | Operations requests recovery evidence | No approval recorded | P1 |

## Decision and review conditions

| id | recommendation | condition | dissent | review_trigger | evidence_ids |
|---|---|---|---|---|---|
| ROW-3 | Evaluate durable async alternatives | Complete workload and fault experiments before commitment | Kafka request remains a sponsor preference | Revisit when latency, scale or ownership evidence changes | P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| CHECK-1 | planned | P1 | Responsible reviewers must validate domain-specific assumptions; no application or infrastructure experiment was executed. |

## Open questions

- Confirm actual requirements, decision authority, system version and workload before accepting the proposal.

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
