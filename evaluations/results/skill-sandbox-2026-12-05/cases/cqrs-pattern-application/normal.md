# CQRS decision: defer separate projections
Status: provisional no-go for system-wide CQRS.

The fixture shows three synthetic generation calls with 151 SQL statements each and 5–8.5 seconds of model wait, but no read-query plans, lock contention or diverse live query workloads. Those rows cannot establish a read/write model mismatch. Four developers and unapproved cost constraints favor measuring queries and fixing straightforward access patterns first.

| Context/query | Source/model | Decision and consistency |
|---|---|---|
| Submit generation | PostgreSQL request/draft write model | Validate authorization; stable request identity; one draft per request as supplied schema constraint |
| Teacher receipt/status | Query authoritative request record | No separate projection; require read-your-writes after accepted submission |
| Find completed draft | Indexed request/teacher lookup, proposed | No separate store; authorization scope still requires design |
| Annual curriculum/outcome report | Versioned snapshot/batch aggregation, proposed | Investigate batch reporting first; freshness and completeness are unknown |

The existing schema is only a fragment: it does not establish organization ownership, valid status transitions or idempotent submission. These must become explicit command invariants before implementation. SQL count suggests investigation of repeated access; it does not prove N+1 or justify Elasticsearch.

If reporting contention is demonstrated, scope a read model to annual reports only: one row per authorized organization/year/outcome/rule revision, owned by a proposed reporting role, not an assigned team. Prefer a batch snapshot when annual freshness allows it. For near-real-time requirements, compare a same-transaction outbox plus idempotent projector; avoid uncoordinated dual writes. Event sourcing is a separate decision and is not required.

Define allowed lag with stakeholders before choosing either projector or SLA. Show snapshot time and incomplete-state indicators to consumers. Persist checkpoint and event identity, build a new projection version alongside the old, reconcile counts, atomically switch readers, and retain an authorized rollback/rebuild source within agreed retention. Alert on lag, failures and reconciliation differences.

No projection exists or test ran. Next obtain query shapes, query plans, latency/lock baselines and freshness policy; compare indexed queries/materialized views against projection complexity. Reopen the ADR only if a measured benefit outweighs replay and operational costs. Confidence: High that current evidence does not justify broad CQRS.
