# serverless-architecture-fit-assessment — generation decision

Status: proposed, unapproved.

ADR: retain the existing runtime as the initial worker option; serverless suitability remains conditional rather than rejected universally. The teacher can review later if drafts remain findable, which supports asynchronous work but does not prove bursty traffic or a FaaS cost advantage.

| Criterion | Evidence | Consequence |
|---|---|---|
| Traffic | Actual arrival rate/burst shape unknown | Cannot classify low utilization or calculate savings |
| Duration | Three synthetic latencies 6–9.5 seconds; separate unmeasured report of 90-second calls | Measure distribution, tail and total retry envelope before comparing provider limits |
| Latency | No accepted receipt/completion target | Separate durable receipt from eventual generation; cold-start tolerance unagreed |
| State | Durable request/draft and deduplication required | FaaS cannot rely on warm memory; external state and connection limits matter |
| Limits | No platform selected | Execution, memory, payload, concurrency, network and event visibility limits unknown |

Compare monthly cost at N, 3N and 10N logical requests: existing runtime = incremental fixed capacity + N·attempts·(model cost + worker marginal cost) + state/operations; FaaS = N·attempts·(invocation + billed duration·memory rate + model cost) + event source, state, network, logging and operations. Inputs and prices are absent; no numerical estimate or crossover is defensible. Existing spare capacity is also unverified, so retaining it does not mean zero cost.

Both options need bounded concurrency, durable states, backpressure, retries and unclear-outcome reconciliation. Provider idempotency is unknown. A 30-second lease/visibility setting cannot be accepted against potential 90-second calls without renewal and fencing; even fencing cannot prevent external double charges. FaaS event retries can amplify billing. Existing-runtime workers add shutdown, polling/claim and recovery ownership; FaaS adds platform identity, observability, quota and local-debugging responsibilities.

Unassigned application/operations roles must measure load, duration/resources and provider semantics, then run an authorized representative pilot including cold starts, DB connection spikes, timeouts, worker death and recovery. No provider limits were guessed, platform chosen, pilot executed or deployment approved.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
