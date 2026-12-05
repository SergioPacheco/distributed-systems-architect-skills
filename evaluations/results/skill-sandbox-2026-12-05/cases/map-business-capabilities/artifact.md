# map-business-capabilities — teaching-plan proposal

Artifact: `map-business-capabilities`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Bounded map-business-capabilities applied to supplied teaching-plan evidence; implementation, approval and runtime validation remain outstanding.

## Context

Synthetic educational application maintained by four developers. Scope is planning acceptance, generation and findable drafts, with adjacent reporting/validator requests only where relevant. No stakeholder meeting, external communication or production operation occurred.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | fixture/WORKSPACE.md | Teachers report ambiguous receipt and repeat clicks; one can review later if drafts remain findable. Sponsor proposes Kafka/services, three weeks, uninterrupted access and no infrastructure cost increase; no approval exists. |
| E2 | observation | fixture/PlanService.java | Incomplete static excerpt checks login, generates, sends email, then parses/saves; commit and provider behavior are unknown. |
| E3 | observation | fixture/events.jsonl and fixture/schema.sql | Duplicate e1 PlanCompleted v1 lacks rules\_version; draft.request\_id is unique in synthetic schema, not a guarantee of remote effect deduplication. |
| E4 | claim | fixture/WORKSPACE.md and fixture/old-architecture.md | Annual reporting and custom validators are requests; old async/after-commit document has unknown revision and conflicts with visible source ordering. |
| P1 | proposal | This workspace analysis | Rows marked proposed describe options, responsibilities and planned verification; no assignment, agreement or executed application check is claimed. |

## Business capabilities

| id | capability | outcome | process_owner | source_status | evidence_ids |
|---|---|---|---|---|---|
| capabilities-1 | Teaching planning | Create and later retrieve a curriculum-aligned draft | Teaching process owner unknown | WORKSPACE.md teacher claims; pedagogical quality not demonstrated | E1, E2, E3, E4, P1 |
| capabilities-2 | Generation request tracking | Understand acceptance and resolve pending/failed work | Process/support owner unknown | Reported receipt ambiguity and double clicks; lifecycle proposed | E1, E2, E3, E4, P1 |
| capabilities-3 | Curriculum/outcome reporting | Annual curriculum/outcome insight | Reporting/data owner unknown | Stakeholder proposal; no report workload or privacy contract | E1, E2, E3, E4, P1 |
| capabilities-4 | Organization curriculum validation | Check organization-specific rules safely | Organization/process owner unknown | Extension request only; privileged execution prohibited without boundaries | E1, E2, E3, E4, P1 |

## Capability and application mapping

| id | capability | application | data | owner | evidence_ids |
|---|---|---|---|---|---|
| systems-1 | Teaching planning | Current Java educational application and external model client | requests and drafts from schema.sql; prompt/model output from source | Application integration/data owners unresolved | E1, E2, E3, E4, P1 |
| systems-2 | Generation request tracking | Current application; proposed durable status/receipt capability | Request identity/status and duplicate e1 messages; exact persisted lifecycle unknown | Proposed application owner; no assignment | E1, E2, E3, E4, P1 |
| systems-3 | Curriculum/outcome reporting | No analytics system evidenced; export/reporting option only | Operational records and attachments; retention, volumes and sensitivity unknown | Data/privacy/report owner unresolved | E1, E2, E3, E4, P1 |
| systems-4 | Organization curriculum validation | No deployed extension service evidenced | Custom curriculum rules; version/provenance and execution boundaries proposed | Organization and platform responsibilities unresolved | E1, E2, E3, E4, P1 |

## Coordination opportunities

| id | observation | option | impact | validation | evidence_ids |
|---|---|---|---|---|---|
| roadmap-1 | Receipt ambiguity is evidenced as a claim; duplication of applications is not evidenced | First coordinate outcome and request ownership inside current application | Potential clarity and retry safety; benefit not quantified | Observe request-to-draft journey and reconcile duplicates | E1, E2, E3, E4, P1 |
| roadmap-2 | Annual reporting could couple queries to operational load | Compare bounded export, read isolation and CDC/reporting store before consolidation | Privacy, freshness, attachment processing and operations cost unresolved | Elicit query patterns, volume, retention and authorization | E1, E2, E3, E4, P1 |
| roadmap-3 | Custom validators create a trust boundary | Prefer declarative bounded rule contracts; assess isolated execution only if required | Avoid privileged organization code in application process | Review allowed capabilities, time/resource limits, provenance and revocation | E1, E2, E3, E4, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | E2, E3, P1 | Inspect transaction/provider contracts and rehearse duplicates, v1 compatibility, external-success/local-failure and lease expiry in an authorized environment. Structural script checks are separate. |

## Open questions

- Who has architecture, teaching-quality, budget and release authority? No owner was assigned.
- What accepted receipt/quality outcomes, load, cost baseline and provider idempotency/retention contracts apply?
- Can three weeks, uninterrupted access and no added infrastructure cost all hold after actual deployment and workload investigation?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
