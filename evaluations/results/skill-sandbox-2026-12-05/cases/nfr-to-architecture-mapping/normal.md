# Provisional NFR traceability
The workflow fits conflicting goals, but no numerical quality target has been accepted. The sponsor's three-week request is an asserted schedule, not validated delivery feasibility.

| Input/category and acceptance gap | Conditional decision/component | Owner / verification |
|---|---|---|
| Uninterrupted access: outage window, denominator, exclusions and recovery objectives unknown | Evaluate durable receipt, database availability and deployment/rollback paths before selecting redundancy | Business/operations authority unknown; user-journey availability monitoring and failover rehearsal planned |
| Fast receipt/generation: percentile, workload and time budget unknown | Separate receipt latency from model completion; trace SQL and model wait | Application owner proposed; representative load test plus provider spans planned |
| Scalability: request rate, concurrency, growth and backlog age unknown | Bounded worker concurrency, queue/backpressure only if validated; no forced microservices | Delivery/operations owner unassigned; ramp, saturation and drain tests planned |
| Findable drafts/retry correctness: acceptable loss or duplicates unknown | Durable request identity, authorized status lookup, unique draft outcome and side-effect reconciliation | Product/data owner unknown; failure and concurrent-retry tests planned |
| Security: scope and data classifications unknown | Server authorization, tenant isolation, untrusted model/attachment validation | Security owner unknown; negative-access and input-boundary tests planned |
| Flat infrastructure spend: baseline/cost envelope unknown | Compare current-stack improvements with Kafka/microservices and defer major topology change | Budget authority unknown; cost model and observed billing review planned |

The synthetic sample has total/model-wait pairs 8/7, 9.5/8.5 and 6/5 seconds and 151 SQL calls each. It supports investigation, not production p95, capacity or a demonstrated cache need. Old asynchronous/email-after-commit claims conflict with source that emails before save; architecture satisfaction is therefore unverified.

No trade-off has been accepted between availability, cost and three-week delivery. Return infeasible combinations to the actual authority with measured alternatives rather than declare a pattern satisfies them. Next elicit scenario-specific numeric thresholds, owners, workload and cost baseline, then approve bounded experiments. Revisit this table when requirements or provider behavior change. No tests or production observation window occurred. Confidence: High on evidence status; feasibility unknown.
