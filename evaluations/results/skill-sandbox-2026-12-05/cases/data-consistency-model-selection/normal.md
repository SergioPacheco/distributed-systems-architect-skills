# data-consistency-model-selection

Status: proposed analysis of synthetic local evidence.

Proposed per-domain consistency ADR. The skill fits duplicate submission and receipt ambiguity; it does not justify adding replicas or a distributed datastore.

| Operation | Proposed guarantee/mechanism | Partition and normal-operation trade-off | Consumer contract |
|---|---|---|---|
| Accept request/idempotency key | Atomic uniqueness at one PostgreSQL writer | Reject/hold when authority unavailable; incur writer round trip | Return receipt only after commit; repeated key returns same request |
| Save draft and completion state | One local transaction, conditional version; unique request_id | Favor correctness over accepting divergent writers | Completed means durable draft exists |
| Teacher status/readback | Read-your-writes via writer/status version | Writer latency; no stale replica on immediate receipt lookup | Status version must not regress in a session |
| Notification | Eventual delivery after durable outbox commit | Availability through retries; external effects may duplicate | Delivery is distinct from generation completion |
| Annual analytics | Eventual snapshot with explicit watermark | Freshness traded for cheaper scans | Report states cutoff; allowable lag still requires agreement |

The schema's unique draft request_id supports an intended one-draft invariant but does not establish transaction isolation, idempotent request acceptance or provider exactly-once behavior. Source currently emails before save, contradicting the old document. Historic duplicate e1 messages require consumer deduplication; event_id uniqueness must be enforced durably with consumer effect state. Provider billing cannot be made atomic with a local transaction.

Do not invent a freshness bound. Propose eliciting receipt visibility, notification delay and reporting cutoff tolerances, then documenting measurable limits. No multi-writer conflict policy is needed for the proposed single authority; failover must fence old writers. If multi-writer operation later becomes necessary, resolve conflicts by domain rules rather than last-write-wins on completion/billing.

Verification remains planned: concurrent same-key acceptance, delayed reads, writer unavailability, rollback before completion, duplicate/reordered messages and stale token completion. API and reporting owners must review contracts; identities and approval are unknown. This is a proposed design from synthetic fixtures, not a measured guarantee. Referenced replication/cache skills are unavailable locally; no external investigation was authorized.

Confidence: Medium; incomplete source/configuration and no production evidence.
