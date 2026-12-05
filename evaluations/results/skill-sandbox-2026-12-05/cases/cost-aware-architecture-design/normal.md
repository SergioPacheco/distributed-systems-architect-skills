# cost-aware-architecture-design — generation decision

Status: proposed, unapproved.

Fit: yes as a provisional cost model; actual savings and a crossover cannot be numerically established. Use cost per durably persisted, teacher-findable draft, and separately track attempts and accepted logical requests so failures do not disappear from the denominator.

Let N be monthly logical requests, a mean billed attempts per request, d runtime seconds, m allocated memory, p provider cost per attempt, s retained storage, and o operational effort valued consistently. All input values are unknown.

| Option | Monthly model | N, 3N and 10N sensitivity |
|---|---|---|
| Existing-runtime bounded worker | F_existing_increment + N·a·p + database/storage/egress/logging + o_worker | Fixed increment plus variable terms; spare capacity must be measured |
| FaaS worker | N·a·(invocation + d·m·compute_rate + p) + queue/state/network/logging + o_faas | Invocation and duration costs scale; quotas and DB connections can create step costs |
| Kafka/services | F_broker + F_services + N·a·p + storage/replication/egress + o_distributed | Adds fixed capacity and ownership burden; no free broker assumed |

Crossover solves F_existing_increment + N·v_existing = F_faas + N·v_faas when comparable resource and reliability terms are known; no numerical crossover is justified. Evaluate both low bursts and steady utilization at N, 3N and 10N after obtaining counts and rate cards. Include engineering/on-call effort, backup, data retention, certificates and migration costs, not just compute.

The synthetic sample has model waits of 5–8.5 seconds and 151 SQL calls per request, suggesting measurement priorities rather than a bill estimate. Duplicate clicks and repeated e1 show retry amplification risk. Bound admission, attempts and concurrency; reconcile uncertain provider outcomes before retry. Provider idempotency and billing are unknown, so local deduplication cannot promise one billed attempt.

Prefer measuring an existing-runtime worker before adopting additional infrastructure. Sponsor's no-cost-increase is an unapproved constraint requiring total-cost definition and baseline. Proposed finance/application roles must set budget B and acceptable unit-cost drift δ before launch; alert against B and baseline·(1+δ), with values unresolved. No spending, deployment or cost test occurred.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
