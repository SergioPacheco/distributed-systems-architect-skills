# Conditional analytics architecture

Status: proposed discovery decision; no platform procurement or deployment.

Annual curriculum/outcome reports are requested from operational records and unstructured attachments (`fixture/WORKSPACE.md`). Data volume, retention, privacy constraints, schema stability and actual analyst queries are absent. PostgreSQL exists; no warehouse, lake or analytical SLA is evidenced. Four developers face proposed three-week delivery without higher infrastructure cost.

| Approach | Fit | Trade-off and disposition |
|---|---|---|
| Scheduled PostgreSQL reporting/export | Curated annual aggregates, modest volume, stable definitions | Lowest additional operational burden; protect transactional workload. Provisional first choice. |
| Warehouse | Repeated governed SQL and joined historical dimensions | Useful if query concurrency/history justify ETL and compute cost; defer pending measurements. |
| Lake | Raw attachments and exploratory, changing-schema analysis | Flexible ingestion but catalog, privacy, access and quality work remain; attachments alone do not justify a platform. |
| Lakehouse/hybrid | Both raw exploration and governed repeated BI | Extra components and expertise; no demonstrated need now. |

Propose equivalent logical layers without mandating new infrastructure: restricted source snapshot (raw, minimal authorized fields) → validated/deduplicated records with versioned curriculum/outcome definitions → annual curated aggregates. ETL into reporting tables/export is appropriate for known reports. Keep attachment originals in their authorized source store; extract only needed metadata or reviewed features. Do not copy all text to analytics by default. Schema-on-write governs report contracts; raw exploratory access would require a separately approved purpose.

Governance proposal: business owner defines outcome meaning and permitted population; data owner approves field classification, lineage, access and retention; engineering records source revision, extraction time and transformation version. Roles are suggestions, not assignments. Deletion must propagate to derived records and account for backups and re-runs.

Cost comparison must include storage GB-month, query CPU/time and concurrency, extraction/egress, attachment processing, catalog/access work and developer/on-call effort. No prices or savings are inferred. Obtain representative annual queries and snapshots; benchmark with a capped reporting workload and reconcile totals to operational records before choosing a separate platform. Isolate/report schedules if operational latency suffers. Reconsider warehouse/lake when measured volume, exploration, freshness or governance requirements exceed the simpler design.

Confidence: Medium; data and query characterization is incomplete.
