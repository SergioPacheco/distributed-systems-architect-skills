# System Boundaries and Team Ownership Assessment — synthetic draft generation

Artifact: `assess-boundary-and-team-alignment`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Proposed system boundaries and team ownership assessment. Fits the identified concern; no service extraction, approval or production verification established.

## Context

Synthetic four-developer Java application. Teachers report ambiguous receipt; implementation, runtime configuration and transaction behavior are incomplete. Sponsor constraints are proposals, not accepted targets.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | fixture/WORKSPACE.md | Synthetic stakeholder reports and constraints; missing approvals, provider terms and production measurements. |
| E2 | observation | fixture/PlanService.java | Incomplete source calls model, email, then repository.save; transaction configuration absent. |
| E3 | observation | fixture/events.jsonl; fixture/schema.sql; fixture/telemetry.csv | Duplicate e1 v1 event lacks rules\_version; draft request\_id unique in synthetic schema; three samples each have 151 SQL statements. |
| P1 | proposal | This artifact | Rows describe proposed mechanisms, roles and tests; none is approval or executed domain verification. |

## Responsibility map

| id | domain | module | data_owner | operational_owner | evidence_ids |
|---|---|---|---|---|---|
| ownership-1 | Draft generation | Proposed application module | Unknown accountable data role; current Java team has four developers | Unassigned on-call; do not infer ownership transfer | E1, E2, E3, P1 |
| ownership-2 | Notification | Proposed delivery module dependent on committed completion | Unknown notification intent/data owner | Unassigned recovery and escalation authority | E1, E2, E3, P1 |

## Change and coordination evidence

| id | boundary | observation | impact | alternative | evidence_ids |
|---|---|---|---|---|---|
| coupling-1 | Generation to persistence/notification | PlanService.java invokes model, email, then save; old document contradicts ordering | Early email can precede durable draft; transaction/client code absent | Internal use-case contract and committed delivery intent | E1, E2, E3, P1 |
| coupling-2 | Deployment/team boundaries | Sponsor proposes microservices; no change history or independent team evidence supplied | Cannot demonstrate change coupling or independent deployment benefit | Inspect authorized change history and support capability before extraction | E1, E2, E3, P1 |

## Boundary recommendation

| id | option | reason | reversibility | validation | evidence_ids |
|---|---|---|---|---|---|
| decision-1 | Strengthen internal boundaries; retain one deployment | Small team; no independent scale/ownership proof; clear receipt needs | Introduce contracts one use case at a time; rollback wiring without deleting accepted jobs | Planned: inspect dependency direction and ownership; concurrent receipt and after-commit failure cases | E1, E2, E3, P1 |
| decision-2 | Defer service extraction | Potential isolation benefits do not establish need; custom validators may need a security boundary | Reconsider an isolated validator process if privileged-code threat requires it | Planned: establish validator execution threat model, sandbox authority and operational owner | E1, E2, E3, P1 |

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
