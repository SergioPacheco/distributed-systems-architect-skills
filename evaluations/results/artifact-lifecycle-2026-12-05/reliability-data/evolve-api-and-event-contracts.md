# API and Event Contract Evolution Plan

Artifact: `evolve-api-and-event-contracts`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Historic PlanCompleted v1 without rules\_version cannot be assumed compatible with a new required-field reader. Propose tolerant readers or explicit upcasting with truthful unknown semantics, then staged producer evolution and evidence-based retirement.

## Context

Fictional case only. Scope: local artifact construction. No application, provider, broker or database operations executed. All runtime checks are planned and unexecuted. Named roles below are proposed accountabilities, not assignments. No approval or production-readiness claim.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| case-goal | observation | reliability-data.md paragraph 1 | Fictional teacher submission and later draft review; no approved quality targets or architecture. |
| case-publication | claim | reliability-data.md paragraph 2 | Proposed PostgreSQL write/send/mark sequence; ActiveMQ reportedly operated; configuration and provider contract absent. |
| case-worker | claim | reliability-data.md paragraph 2 | Proposed 30-second lease, reported 90-second calls without measurements, stale return possible, sponsor claims unique draft ensures one charge. |
| case-history | observation | reliability-data.md paragraph 3 | Historic PlanCompleted v1 lacks rules\_version; new readers expect it; some consumers email teachers; replay requested. |
| case-migration | observation | reliability-data.md paragraph 3 | Populated status rename requested during mixed application versions; database version, volume, locks, schemas and test environment absent. |
| proposal | proposal | Local design analysis of reliability-data.md; not an approved decision | The following safeguards and investigations are proposed; no runtime validation or stakeholder approval has occurred. |

## Contract changes

| id | contract | change | semantic_risk | strategy | evidence_ids |
|---|---|---|---|---|---|
| changes-1 | PlanCompleted v1 to proposed version with rules\_version | Add field and preserve original event identity and schema version | Missing is not null or current rules; historic rules cannot be inferred merely from replay time | Inventory real schemas/consumers; recover historic value only from authoritative record, otherwise explicit legacy-unknown representation or quarantine under approved policy | proposal, case-publication, case-worker, case-history, case-migration |
| changes-2 | rules\_version semantics | Define identifier type, allowed values and policy provenance; distinguish absent, explicit null, unknown and unsupported version | A default can silently misrepresent the rules that generated a draft | Domain owner must choose semantics; new reader accepts historical form through audited adapter before producers require new form | proposal, case-publication, case-worker, case-history, case-migration |
| changes-3 | Status API and data coupling | Inventory API clients/events coupled to DB status name and enum; no actual API schema supplied | Database rename need not rename public contract; unknown enum and changed meaning can break clients | Keep stable API representation via mapping; stage DB migration independently; contract tests include errors and unknown enum behavior | proposal, case-publication, case-worker, case-history, case-migration |

## Producer and consumer matrix

| id | producer_version | consumer_version | expected_behavior | test_status | evidence_ids |
|---|---|---|---|---|---|
| matrix-1 | Historic v1 without rules\_version | Existing v1 consumer | Behavior unknown until actual consumer fixture tests; email consumers suppressed during replay | Unverified; planned original historical fixture and side-effect assertions | proposal, case-publication, case-worker, case-history, case-migration |
| matrix-2 | Historic v1 without rules\_version | New strict reader expecting field | Likely rejected or semantically incomplete based on stated expectation; exact behavior untested | Unverified; planned absent/null tests; deployment blocked without compatible policy | proposal, case-publication, case-worker, case-history, case-migration |
| matrix-3 | Historic v1 via proposed adapter | New tolerant reader | Accept only if approved legacy-unknown/recovered-version semantics; otherwise quarantine visibly | Unverified; planned golden historical corpus, provenance and business assertions | proposal, case-publication, case-worker, case-history, case-migration |
| matrix-4 | Proposed new producer with rules\_version | Old consumer | Forward compatibility unknown: additional-field tolerance and enum handling must be tested | Unverified; planned old-reader tests against new payloads including unknown values | proposal, case-publication, case-worker, case-history, case-migration |
| matrix-5 | Proposed new producer with rules\_version | New reader | Validate identifier and semantics; invalid/null fields follow explicit error/quarantine policy | Unverified; planned pairwise consumer contracts and replay tests | proposal, case-publication, case-worker, case-history, case-migration |

## Deprecation and rollback

| id | old_version | usage_evidence | exit_condition | rollback | evidence_ids |
|---|---|---|---|---|---|
| retirement-1 | PlanCompleted v1 | Historic presence established by case; no producer/client usage metrics or consumer registry supplied | Deploy tolerant readers first; verify v1/new payload pairs; then producers; retire active v1 emission only after measured zero use over agreed window, owner notifications and rollback rehearsal | Retain historical decoder/upcaster for replay horizon; rollback producer while readers remain tolerant; do not rewrite history | proposal, case-publication, case-worker, case-history, case-migration |
| retirement-2 | Old reader and status representation | Old instances reportedly running; actual versions, owners and usage absent | Inventory reader/client owners and notify through designated contract role (unassigned); separate deprecation date and migration gate require agreement | Keep both representations and compatibility reader during rollback window; removal after DB deletion needs restore rather than code-only rollback | proposal, case-publication, case-worker, case-history, case-migration |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| runtime-gate | planned | proposal | Unexecuted: obtain representative environment and evidence, rehearse failure and compatibility cases, retain durable traces, review with accountable roles before approval. |

## Open questions

- Who owns rules semantics and can historic policy provenance be reconstructed?
- What exact producer/consumer/client versions and schemas exist?
- What deprecation and replay retention windows are required, and who owns notifications?
- What executable pairwise contract tests and historical fixtures can be supplied?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
