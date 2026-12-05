# Proposed request and event idempotency contract
The mechanism fits duplicate clicks and duplicate e1 delivery. Existing UNIQUE(drafts.request_id) prevents some duplicate rows, not duplicate model billing or email, and does not establish a deployed transactional boundary.

| Operation | Identity and atomic claim | Replay/conflict behavior |
|---|---|---|
| Proposed POST /generation-requests | Tenant + authenticated principal + operation + Idempotency-Key; PostgreSQL unique insert before work | Same canonical payload hash returns stored receipt/status; different payload gives proposed 409; pending work returns proposed 202 and authorized status URL |
| Draft persistence | Unique request_id in the same local transaction as successful outcome state | Return existing draft; do not generate a second logical request |
| PlanCompleted consumer | Consumer name + event_id; durable unique inbox claim | Repeated e1 suppressed; commit inbox only with local projection/outbox intent |
| Email/model call | Stable operation identity at provider if supported | External timeout enters unknown-outcome reconciliation; a local marker cannot prove external effect happened once |

Proposed dedup fields: scoped key, canonical request hash and API version, request_id, pending/completed/failed/unknown state, original response status/body, timestamps and expiry. Store authorization-neutral data carefully and reauthorize reads. TTL must exceed maximum client retry and message replay windows; retention is unknown, so no arbitrary duration is approved. Preserve original response representation across deployments rather than reconstructing with new schema logic.

Claim, durable request and initial outcome intent belong in one PostgreSQL transaction; only the winner schedules work. Other callers inspect status rather than check-then-act. Define retryable failures separately from terminal validation failures. Expired records need a documented old-key policy, not silent assurance of indefinite deduplication.

The proposed 30-second lease conflicts with reported 90-second calls: fencing protects local writes, not an already running provider charge. Renewals, timeout, provider query/idempotency and manual reconciliation need evidence before retries. Use an outbox for email intent after successful persistence, while acknowledging send-success/acknowledgment crash ambiguity.

Planned checks: simultaneous equal keys, differing payload, crash before/after provider success, stale worker, deploy-spanning retry and duplicated event. None ran. Confidence: High about the missing boundaries; provider guarantees unknown.
