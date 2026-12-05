# scalability-distributed-systems

Status: proposed analysis of synthetic local evidence.

Proposed survivability design: keep one application and database while making accepted generation durable and observable. The skill fits slow external calls and failure recovery; the fixture does not establish a vertical capacity limit, horizontal scale need, Kafka requirement or multi-region justification.

Three synthetic requests take 6–9.5 seconds, with 5–8.5 seconds model wait and 151 SQL statements each. These are investigation signals, not production percentiles or proof of N+1 queries. Capture traces and query shape before cache or ORM tuning. Establish workload, concurrency, provider quotas and accepted service targets before capacity sizing.

| Boundary | Proposed mechanism | Failure/limit |
|---|---|---|
| Submission | Atomic durable request and idempotency key; immediate receipt after commit | Cannot accept durably when database unavailable |
| Generation | Bounded worker concurrency, persisted retry/deadline state, backoff+jitter | Provider outage/unknown response can incur duplicate cost |
| Completion | Version/fencing check; save draft and outbox intent atomically | Stale workers cannot overwrite winner; external calls remain outside transaction |
| Delivery | Retry durable intent, inbox/effect deduplication, quarantine | Email exactly-once not established by deduplication |
| Status | Authorized lookup of durable state | Never promise completed from an uncommitted event |

Choose a broker only after confirming existing JMS deployment/support. A database-backed dispatcher may be enough initially; workflow engines have operational costs and are alternatives if durable orchestration grows complex. Protect interactive status access with separate concurrency budgets from model workers. Configure timeouts, breaker recovery and retry limits from measured tails and provider behavior; do not adopt the proposed 30-second lease blindly.

If later horizontally scaled, move job/session ownership out of process memory and retain a single state authority. Avoid cache until repeated expensive reads justify it; any future cache needs owner, TTL, invalidation and safe fallback. No saga or event sourcing is required by present facts.

Plan health/readiness checks, queue-age/error/cost metrics, backup restore verification and reversible deployment routing. Uninterrupted access and unchanged cost remain unverified sponsor wishes. Planned crash/partition/concurrency tests and budget estimates need owners and authorization; no runtime validation occurred.

Confidence: Medium; incomplete source/configuration and no production evidence.
