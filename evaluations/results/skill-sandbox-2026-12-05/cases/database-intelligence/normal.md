# Data-first persistence proposal
The workflow fits data modeling; a new database does not follow from annual reports or unstructured attachments. Retain PostgreSQL as the conditional operational source of truth and defer additional stores until access patterns justify them.

| Entity / relationship | Required access and consistency | Proposed model / evidence gap |
|---|---|---|
| Request → draft | Find receipt and resulting draft; prevent multiple drafts for one request | Existing unique drafts.request_id supports one draft per request; synthetic schema lacks FK and teacher/tenant fields |
| Teacher/organization → requests | Authorized recent-request/status lookup | Ownership and tenant enforcement must be explicit; proposed (tenant_id,teacher_id,created_at) index only after query-plan evidence |
| Curriculum/rule version → draft | Preserve which policy produced a draft | Proposed immutable policy reference; historic v1 events lack rules_version |
| Attachment → curriculum/report evidence | Object retrieval with authorized metadata | Proposed object storage plus PostgreSQL metadata; size, retention, residency and deletion rules unknown |
| Annual outcomes projection | Aggregation across operational records | Start scoped SQL/reporting projection; eventual consistency requires agreement on report freshness |

A unique constraint must be used atomically; it does not make a prior email or model call atomic with the database. Proposed local transaction groups accepted request, draft and outbox intent. Schema.sql has neither a deployed outbox nor proof of transaction boundaries. SQL count 151 suggests investigating N+1 or fetch shape, but no SQL/query plan is supplied to establish root cause.

Reject speculative ClickHouse, document, vector and Redis primary stores: volume, search semantics, growth and availability needs are missing. Normalize ownership and policy metadata first; denormalize a reporting projection only with measured query cost and a rebuild/reconciliation plan.

Handoff: elicit report dimensions, joins, peak writes, retention/privacy and recovery objectives; inspect representative plans with realistic cardinality. Draft versioned expand/backfill/validate migrations, verify tenant isolation and restore from backups in an authorized environment. Rollback must preserve new data and respect irreversible effects. No schema or backup test ran. Confidence: Medium; selection remains conditional on workload.
