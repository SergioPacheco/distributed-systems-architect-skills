# Capacity model with explicit unknowns

Status: provisional model; no load test or production capacity claim.

This skill fits because headroom is unknown. telemetry.csv has only three synthetic observations: total 6–9.5 seconds, model wait 5–8.5 seconds, 151 SQL statements each. Model waiting represents about 83–89% of these totals. Remaining time is 1 second per row, but overlapping timing semantics and SQL attribution are unknown. These are not a week's baseline, a p99, or a breaking-point test.

| Tier | Candidate constraint | Baseline / limit | Proposed action and trigger |
|---|---|---|---|
| Java request handling | Waiting threads, heap, connection retention | Unknown | Cap concurrency before measured saturation; scale only if DB/provider headroom remains |
| PostgreSQL | Pool, SQL amplification, I/O | 151 SQL/sample; pool/QPS unknown | Profile query count and transaction duration; throttle when tested safe capacity minus provisioning lead-time margin is reached |
| Model provider | Quota, tail latency, cost | Three waits only; quotas unknown | Bound calls and backlog; reconcile ambiguous outcomes rather than retry billing blindly |
| Future worker/queue | Service rate versus arrivals | No deployed queue established | Observe oldest job age and arrival/completion rates before sizing |

Let arrival rate be λ, mean service time W, measured safe throughput μ, worker count c. Stable demand requires λ < μ; a preliminary waiting concurrency estimate is λW under steady-state assumptions. Queue growth over time T is approximately max(0, λ−μ)T. These formulas are a model, not measured capacity. Headroom requires a tested limit; it cannot be computed here.

Scenarios to elicit: organic monthly growth, a named enrollment/term-start event, and a stress burst with agreed degraded service. Scenario cost = compute-hours × rate + model attempts × price + storage/telemetry; every price and volume is unknown. No-cost-growth is a sponsor request, not proof this can be achieved.

Planned runbook: measure a representative peak week, test each bottleneck through degradation in an authorized environment, record scale lead time, pre-provision before a confirmed event, throttle at agreed safe capacity and scale down after reconciliation. No event date or on-call assignment is committed. Review after workload changes. Related testing/autoscaling skills are not installed locally; no dependency was fetched.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
