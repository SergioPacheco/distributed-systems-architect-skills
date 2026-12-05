# PlanCompleted messaging design

Status: proposed; deployed broker, transaction boundaries and delivery semantics are unknown.

Messaging design fits the duplicate events and delayed-review scenario; Kafka specifically is not justified. WORKSPACE.md reports findable drafts may be reviewed later; events.jsonl repeats event_id e1. PlanService.java calls model, email and save in that order. The old asynchronous/after-commit document is a conflicting claim, not current runtime evidence.

| Concern | Proposed contract |
|---|---|
| Delivery | At-least-once durable dispatch after a committed draft plus outbox record; dispatcher acknowledgements alone cannot guarantee an external email outcome |
| Ordering | Per request_id if lifecycle events require sequence; reject stale state/version transitions. No global ordering requirement |
| Ack | After the local effect and processed-message identity commit; crash after commit before ack must be harmless on redelivery |
| Duplicates | Unique consumer/message identity; persistent request identity. Provider-side email/model idempotency or reconciliation remains necessary |
| Retry | Bounded exponential backoff with jitter for transient failures; validation failures go to quarantine; attempt count and delays require measured retry budget |
| Poison messages | Dead-letter with original schema, reason and attempt history; authorized, audited replay must reuse dedup identity |
| Backpressure | Bound in-flight work to measured DB/provider capacity; reject new work with explicit retry guidance when accepted wait budget cannot be met |

Do not start a 30-second lease on the assumption every call completes within it: reported 90-second calls are unmeasured but reveal a risk. Measure tails, renew ownership and fence stale workers; lease renewal does not undo a billed external call. Partition count, autoscaling trigger, queue-age limit and retry counts remain sizing decisions rather than defaults.

For v1 without rules_version, preserve unknown provenance; do not relabel historic drafts as validated against today's rules. Test tolerant old/new consumers before publishing additive fields. Compare a DB-backed job/outbox within the current application, an actually available JMS broker, and Kafka only if replay/fan-out requirements emerge. Track oldest pending age, processing duration, duplicate suppression and DLQ growth separately; proposed support owner must define response and recovery. Replay/crash/poison-message rehearsals are planned, not executed. Referenced idempotency/compatibility skills are unavailable within this isolated workspace; mechanisms above are self-contained proposals.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
