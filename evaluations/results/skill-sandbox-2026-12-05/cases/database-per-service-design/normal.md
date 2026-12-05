# Data ownership without a premature database split

Status: proposed ownership map; physical separation is not currently justified.

Four developers, an unapproved three-week request and unknown load/cost do not establish a need for microservices. Apply ownership discipline inside the Java application first. schema.sql supplies exactly two tables; transactions, credentials and actual consumers are unavailable. A database per service would add independent migrations, backups, restore testing and access administration before validated bounded contexts exist.

| Supplied entity | Proposed single owner | Access and invariant |
|---|---|---|
| requests(id,status) | Planning module; accountable person unknown | Generation/status capability, not direct writes by notification/reporting code |
| drafts(id,request_id,content) | Same planning module | UNIQUE request_id permits at most one draft per request; no declared foreign key or non-null constraint proves a complete request relationship |
| PlanCompleted v1 messages | Producer/contract owner unresolved | Consumers use documented payload, not producer tables; historic rules_version remains unknown |

Model invocation and email are external effects, not tables protected by the unique draft constraint. Keep request/draft transitions in one local transaction where appropriate; an outbox could couple durable completion and notification intent. It cannot atomically guarantee a remote email send or model charge.

Potential boundary replacements, if extraction becomes justified: authorized API for current plan status; consumer-owned projection for notification status; CDC/export into a reporting store for annual outcomes. Privacy, retention, attachments and report freshness must be elicited before choosing warehouse/lake. A replica can isolate some read load but still couples reporting to operational schema; it is not an autonomous service contract. No cross-service table access is actually evidenced here.

Migration proposal: inventory readers/writers and invariants, introduce a module-owned interface, migrate consumers, validate domain boundaries, then consider separate credentials/databases. Cross-database references would need existence checks plus change/reconciliation contracts; no existing FK should be invented. Extraction sacrifices local atomicity and demands compensation/recovery for multi-owner workflows. Delay physical split until workload and ownership benefit outweigh operations cost. Next verify actual privileges, SQL use and transaction behavior; rehearse data reconciliation and rollback before any migration. No database command, runtime test or approval occurred. Related decomposition/saga/analytics skills are not installed in this isolated workspace.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
