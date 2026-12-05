# Conditional migration roadmap
Status: defer extraction commitment. Leadership approval, service boundaries and operational ownership are absent, so the skill's normal execution prerequisites are not met.

WORKSPACE.md describes a four-developer Java application and sponsor interest in Kafka/microservices, not an approved decomposition. The current method invokes model, emails and saves; old documentation contradicts it. Fix evidence and reliability boundaries before adding distributed transactions. Three weeks is an aspiration, not a validated delivery estimate.

| Phase / timing | Demonstrable milestone | Entry / rollback gate |
|---|---|---|
| 0: discovery, proposed first week | Reconciled call/transaction map, workload/cost baseline, consumer inventory | No production change; unresolved topology blocks extraction commitment |
| 1: modular reliability, proposed next increment | Durable receipt/status and post-commit notification design inside application | Approved design and recovery/access evidence required; disable new submission path while preserving accepted jobs |
| 2: conditional pathfinder, duration unknown | Shadow annual reporting read path against a snapshot | Only after measured isolation value and staffing agreement; route reads back to existing path |
| 3: conditional expansion, unscheduled | Owned services with deployment/runbook/access evidence | Review each extraction independently; keep old route/data source until reconciliation passes |

Provisional risk/value order: reporting reads first (less critical path, value unmeasured), notifications next (external irreversible side effects, higher risk), generation last (provider ambiguity, latency, request-state coupling). This ranks candidates for investigation rather than asserting finalized bounded contexts.

Keep PostgreSQL authoritative initially. If reporting is extracted, snapshot from a documented cutoff with lineage; avoid permanent dual writes. Any future ownership transfer needs change capture or replay, verified reconciliation, explicit writer cutover and a retirement deadline. Routing rollback after writer transfer cannot safely rely on stale monolith data.

Before traffic ramp, agree error, latency, cost and data-consistency limits and observation window; no invented percentage thresholds. Track routes/tables actually transferred and independent deployment readiness, baseline unknown. Reserve capacity only through actual team agreement. Done means either intentionally retained modular core or fully owned extracted boundaries with old paths removed after recovery evidence; not merely lower lines of code. No migration or tests executed. Missing companion skills are not assumed. Confidence: High that immediate migration is unjustified.
