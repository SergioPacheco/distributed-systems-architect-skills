# Conditional organization isolation model

Status: proposal; organizations requesting custom validators suggest a possible tenant boundary, but tenant count, identity, size distribution and contracts are unknown. This skill fits isolation discovery and extension boundaries; it cannot establish that the current application is safely multi-tenant.

`schema.sql` has no tenant columns. `PlanService.java` checks login only; resource/organization authorization is not shown. These are incomplete excerpts, so cross-tenant exposure is a risk hypothesis, not a demonstrated exploit.

| Candidate model | Conditional fit | Cost / current decision |
|---|---|---|
| Pool with enforced tenant context | Many comparable organizations without dedicated-residency obligations | Provisional baseline for evaluation; requires schema and authorization work. |
| Silo database/compute | Confirmed dedicated isolation, residency or heavy tenant requirements | Stronger containment, more migrations and operating cost; no qualifying tenants established. |
| Hybrid | Evidence of both populations | Keep migration option; do not invent customer tiers. |

Propose resolving authenticated organization membership before access and binding immutable tenant context through requests, jobs, events, provider calls, caches and audit logs. Reject caller-supplied tenant identifiers without membership checks. Add tenant-scoped uniqueness/foreign keys and resource authorization near repository access. Evaluate PostgreSQL RLS with a non-bypass application role, transaction-local context and pool reset tests; table ownership/privileged roles must not defeat policies. RLS is proposed, not installed.

Apply per-organization concurrency, model spend, query timeouts and worker fairness after measuring demand. Custom validators are untrusted: prefer declarative rules; if executable extensions become necessary, use restricted isolated execution, no application credentials/network by default, resource/time limits and explicit input/output contracts. A tenant flag or LLM instruction is not an execution boundary.

Lifecycle design must include authorized provisioning, export, retention/deletion across drafts, attachments, logs and backups, and credential revocation. A future pool-to-silo move requires consistent snapshot plus captured changes, verified tenant-scoped reconciliation, fenced cutover and rollback; uninterrupted migration is unproven.

Planned verification: forged tenant IDs, reused pooled connections, background jobs without context, cross-tenant draft references, malicious validators and noisy neighbors. Confirm owners, privacy contracts and migration budgets before implementation. No production action or security test occurred; referenced companion workflows are unavailable locally, so this is self-contained.

Confidence: Medium; tenant requirements and enforcement implementation are absent.
