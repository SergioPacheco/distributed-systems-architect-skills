# Provisional availability design

Status: proposal and failure analysis; no approved SLO or production verification. “Uninterrupted access” is a sponsor aspiration, not a measurable availability contract. Distinguish access to saved drafts, accepted job receipts and successful generation as separate user journeys.

The fixture's code path is teacher → Java application → model → email → repository save. Candidate failure dependencies include identity checks, app capacity, model latency, notification and PostgreSQL. Instance count, zones, load balancer, replication and provider behavior are unknown, so none can be declared redundant. A JMS dependency does not establish a live broker.

| Boundary | Proposed response | Alternative / limitation |
|---|---|---|
| Model timeout | Persist findable pending/uncertain state; bounded call and isolated worker pool | Unbounded synchronous wait risks pool exhaustion; retry can duplicate billing. |
| Email outage | Persist draft first and retry notification separately | Current email-before-save order can announce nonexistent draft. |
| App node loss | Recover durable jobs with fenced claims; size spare capacity from load | N+1 cannot be sized from three synthetic timings. |
| Database failure | Evaluate managed/operated primary-standby and automatic fenced promotion | Async replica can lose recent writes; backups address recovery, not continuous serving. |

No numerical target or composed availability can be honestly calculated. For a future time-based target A over window W, permitted downtime is W×(1−A); serial dependency multiplication requires applicable measurements and independence assumptions. Correlated zone failures defeat naïve redundancy arithmetic. Readiness should reflect safe receipt/read capability; model downtime may degrade generation without taking saved drafts offline. Liveness should avoid restart storms.

Multi-region active-active is deferred: no residency, regional survival requirement, cost model or consistency design supports it. Even multi-zone capacity must be costed against the proposed no-increase constraint. Obtain journey SLOs, peak demand, failure domains, RTO/RPO and budget from accountable roles before selecting redundancy.

Planned validation in a future authorized environment: stop an app node, interrupt model/email, exhaust worker connections, fail database primary and verify receipt/draft durability and recovery time under load. Restore testing is separate. Define rollback to prior application behavior with durable-job compatibility; no game day, restore or production window exists here.

Confidence: Medium; topology and failure measurements are unavailable.
