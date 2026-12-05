# Proposed event and generation workflow

Status: design proposal, not a deployed broker topology. Asynchrony fits the teacher's later-review workflow; Kafka and service decomposition are not justified by current evidence. Prefer an application-owned PostgreSQL job workflow initially. PostgreSQL remains the record of requests/drafts; events are notifications, not the source of truth.

Source currently sends email before save; move proposed completion publication to durable draft plus outbox intent. A relay can deliver committed facts at least once. Historic `PlanCompleted` v1 messages repeat event_id e1 and omit rules_version. JMS dependency and an undated ActiveMQ document do not prove current delivery guarantees.

| Contract | Producer → consumer | Proposed handling |
|---|---|---|
| PlanCompleted v1 (historic) | Generation → email consumer | Retain legacy parser; missing rules_version stays unknown. Never infer current rules. |
| PlanCompleted v2 (proposed) | Durable completion/outbox → notification, later approved analytics | event_id, schema_version, request_id, draft_id, rules_version, occurred_at, correlation_id, causation_id; tenant scope only after authorization model is defined. |

Choose a minimal notification carrying authorized draft reference, not prompt/content. Consumer may retrieve details through resource authorization; this consciously retains read dependency while limiting disclosure. Validate v2 separately; additive optional fields must not break consumers, and incompatible semantics require new version. Historical messages cannot be upgraded by fabricating rules metadata.

Generation uses orchestration: receipt → claim → attempt → persisted draft → completion. Independent notification fan-out may use choreography; no cross-service saga is evidenced. Partition by request_id if a future log needs per-request ordering; do not assume global order. Broker selection waits for replay/retention/fan-out requirements and measured load.

Deduplicate events with a consumer inbox key and durable notification intent. Email acknowledgement ambiguity still permits duplicate external effects unless the provider supports idempotent sends; replay into analytics must suppress or isolate email. Retries need bounded backoff, poison-message quarantine, operator visibility and authorized redrive. A 30-second lease conflicts with reported 90-second calls: measure, renew/fence claims and never promise exactly-once model billing.

Planned checks: duplicate e1 delivery, old schema compatibility, save failure, relay crash and replay without email. Owners and retention budgets need confirmation; no checks ran.

Confidence: Medium; provider and transaction semantics are absent.
