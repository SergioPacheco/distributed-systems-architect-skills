# circuit-breaker-pattern-design — generation decision

Status: proposed, unapproved.

Fit: a model-provider breaker is a reasonable proposed defense against plausible caller resource exhaustion; no actual cascading incident is demonstrated. Email should have separate isolation. Neither breaker creates exactly-once billing or fixes save-after-email ordering.

| Parameter | Proposed initial experiment, not calibrated policy |
|---|---|
| Scope | Per provider endpoint/region/credential quota; do not globally disable healthy endpoints |
| Closed → Open | At least 20 eligible calls in a rolling minute, with 50% transport/5xx/timeouts; explicit provider throttling handled with Retry-After policy |
| Exclusions | Invalid input, authorization and domain rejections; report credential misconfiguration separately |
| Open | Stop new calls for 30 seconds; durable request stays pending/deferred with findable status |
| Half-open | One in-flight probe; successful valid response closes; failure reopens, exponential cooldown capped at five minutes |
| Bulkhead | Proposed separate two-call model concurrency cap and bounded pending admission; size from measured quota, memory and throughput |

All numbers require a production-like experiment before reliance. A 30-second breaker cooldown is not a worker lease or provider timeout. The reported 90-second duration is unmeasured; the proposed 30-second lease may allow concurrent owners. Use renewal and fencing for persistence; cancellation or fencing cannot undo an already billable external call. On ambiguous timeout, retain unknown outcome for reconciliation; do not blindly retry when provider idempotency is unknown. Half-open probes themselves can cost money: use safe provider health checks when available or tightly controlled real work.

Reject fabricated fallback drafts and stale outputs presented as new success. Email failure should retain a persisted draft and retry separate notification intent, without regenerating the model output. Use bounded attempts and backoff only for classified retryable failures.

Instrument state transitions, rejected calls, queue age, dependency latency and in-flight counts; avoid prompt contents. Unassigned application/operations roles must agree thresholds and alerts. Fault-injection skill is absent here; self-contained planned checks cover slow/5xx dependency, closed/open/half-open transitions, probe limits, exhausted bulkhead and recovery. No fault injection or implementation was executed.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
