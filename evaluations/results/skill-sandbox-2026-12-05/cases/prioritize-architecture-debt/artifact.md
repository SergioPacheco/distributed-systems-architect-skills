# Architecture Debt and Evolution Roadmap — synthetic draft generation

Artifact: `prioritize-architecture-debt`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Proposed architecture debt and evolution roadmap. Fits the identified concern; no service extraction, approval or production verification established.

## Context

Synthetic four-developer Java application. Teachers report ambiguous receipt; implementation, runtime configuration and transaction behavior are incomplete. Sponsor constraints are proposals, not accepted targets.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | fixture/WORKSPACE.md | Synthetic stakeholder reports and constraints; missing approvals, provider terms and production measurements. |
| E2 | observation | fixture/PlanService.java | Incomplete source calls model, email, then repository.save; transaction configuration absent. |
| E3 | observation | fixture/events.jsonl; fixture/schema.sql; fixture/telemetry.csv | Duplicate e1 v1 event lacks rules\_version; draft request\_id unique in synthetic schema; three samples each have 151 SQL statements. |
| P1 | proposal | This artifact | Rows describe proposed mechanisms, roles and tests; none is approval or executed domain verification. |

## Debt inventory

| id | item | observed_impact | deferral_risk | evidence_gap | evidence_ids |
|---|---|---|---|---|---|
| debt-1 | Completion/email ordering | Source emails before save; old doc says after commit | False ready notice on save failure; exposure plausible, not measured incident rate | Client/transaction behavior unknown | E1, E2, E3, P1 |
| debt-2 | Request/worker recovery ambiguity | Double-click reports, duplicate e1; 30s lease proposal versus reported 90s calls | Duplicate work/cost and stale completion risk | Provider idempotency, billing, tail latency and deployed broker unknown | E1, E2, E3, P1 |
| debt-3 | SQL behavior | 151 SQL statements per synthetic request | May add database pressure; no proven production bottleneck | Query shapes and load absent; not proof of N+1 | E1, E2, E3, P1 |
| debt-4 | Kafka/microservices proposal | Desired architecture, not observed debt | New operating cost without established benefit | Independent scaling/ownership evidence absent | E1, E2, E3, P1 |

## Remediation alternatives

| id | item | option | effort_and_uncertainty | exit_condition | evidence_ids |
|---|---|---|---|---|---|
| options-1 | Ordering | Reduce: commit draft plus intent; contain: label status honestly; accept only after explicit risk review | Estimate unknown until transaction/client discovery; small local change may hide migration work | Failure before commit cannot send ready intent; observed failures checked later | E1, E2, E3, P1 |
| options-2 | Recovery | Reduce: durable key/token/retry protocol; replace with supported workflow only after comparison | Broad uncertainty: provider outcomes, event compatibility and support costs unresolved | Concurrent submissions map to one request; stale completion rejected; remaining external duplicate risk documented | E1, E2, E3, P1 |
| options-3 | SQL | Investigate first, then reduce measured query waste; defer cache | Unknown effort; sampling traces prerequisite | Agreed workload meets latency and database budget, not merely fewer queries | E1, E2, E3, P1 |

## Evolution sequence

| id | increment | prerequisite | owner | review_trigger | evidence_ids |
|---|---|---|---|---|---|
| roadmap-1 | 1: establish contracts and ownership | Receipt semantics, transactions, model outcome behavior and current config | Proposed application lead and support role; identities unassigned | Review when source/config conflict resolved | E1, E2, E3, P1 |
| roadmap-2 | 2: durable acceptance/completion and recovery | Step 1; versioned v1 compatibility and rollback/drain plan | Proposed application team; accountability unapproved | Review planned concurrency/failure evidence before release | E1, E2, E3, P1 |
| roadmap-3 | 3: targeted performance; defer architecture replacement | Representative workload, query traces, cost and support baseline | Performance and operational reviewers unassigned | Reprioritize if measured bottleneck, isolation requirement or deadline evidence changes | E1, E2, E3, P1 |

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
