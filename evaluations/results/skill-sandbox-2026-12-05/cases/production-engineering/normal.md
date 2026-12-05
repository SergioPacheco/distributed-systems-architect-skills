# Production readiness gap assessment

Status: proposed readiness plan; release readiness is not established. The fixture has no approved release, incident or production observation window. Four developers and a proposed three-week schedule do not prove operating capacity.

Correctness comes first: source emails before saving the draft; duplicate clicks and repeated completion event e1 create repeat-effect risks. Unique draft request_id in synthetic DDL does not make model billing or email atomic. Preserve a findable receipt and durable draft; persist notification intent with completion where transaction support is confirmed. Timeout ambiguity needs explicit reconciliation rather than blind retry.

| Area | Evidence / gap | Proposed acceptance evidence |
|---|---|---|
| User journey | Ambiguous receipt; later review acceptable | Duplicate submissions return same logical receipt; persisted drafts remain retrievable. |
| External calls | Model/email implementations missing | Bounded connection/read/overall timeouts; retry temporary failures with backoff; uncertain effects tracked. |
| Worker recovery | Proposed 30s lease versus reported 90s calls | Measured duration, renewal/fencing and crash recovery without stale completion. |
| Observability | Three synthetic timings; 151 SQL calls each | Redacted request/attempt traces; queue age, failure, cost and notification metrics. |
| Operations | No deployment/restore evidence | Versioned rollback and compatible data migration; backup restore drill and named responder acceptance. |

Define availability, completion latency, error rate and cost SLOs with product/operations rather than importing category defaults. Separate accepted receipts from completed drafts. Use error-budget policy after target/window approval. Synthetic model waits dominate these examples, but SQL count merits profiling; neither establishes production percentiles or a scaling requirement.

Propose readiness for safe database-backed access, startup checks for initialization, and liveness for process health without tying restart to every temporary provider outage. Isolate model and notification pools, cap queues/concurrency, reject excess predictably and offer pending status during dependency failures. Notifications may degrade while saved-draft access continues.

Release proposal: gated feature flag, restricted trial, observed metrics against agreed criteria and documented rollback triggers/owner. Durable in-flight jobs must survive rollback or be drained safely. Plan restore, node loss, model outage, duplicate delivery and cost-cap exercises only in an authorized environment. None ran. No real incident exists to justify a fabricated postmortem.

Confidence: Medium; operational configuration, ownership and production evidence are unavailable.
