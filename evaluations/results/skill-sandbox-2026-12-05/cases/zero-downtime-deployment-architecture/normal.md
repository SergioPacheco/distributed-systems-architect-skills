# Compatible rollout design

Status: proposed, untested. Uninterrupted access is a sponsor request, not an approved SLO or demonstrated capability. This workflow fits release risk, but current topology, spare capacity, readiness checks and orchestration are unknown. A single-instance deployment may require extra capacity that conflicts with the no-cost-growth request.

| Stage | Compatible change and gate | Rollback limit |
|---|---|---|
| 1: Expand | Proposed nullable request/attempt metadata and optional rules_version; retain old fields/contracts; deploy schema separately | Old code ignores additions; locks and migration duration must be tested |
| 2: Tolerant readers | New consumers accept v1 missing rules_version as unknown; old producers remain usable | Preserve old event parsing; unknown provenance must not become current validation |
| 3: New writers | Emit additive fields only after every consumer is compatible; persist durable work identity | Reverting producer does not retract already emitted events |
| 4: Backfill/cutover | Backfill known provenance from evidence only; reconcile request/draft counts; switch reads gradually | Do not invent historical rule versions; retain fallbacks during rollback window |
| 5: Contract | Remove old fields only after old binaries, consumers and replay requirements are retired | Destructive cleanup may make old binaries unsafe; separate approval/recovery plan required |

Stage numbering is a proposal, not executed releases. The supplied schema does not yet contain these fields. Compatibility tests must cover old/new application and producer/consumer combinations, missing fields, duplicates and historic replay. v1 consumers can send email; replay must not become an uncontrolled notification campaign.

Readiness should verify required dependencies before routing, then pause rollout on agreed acceptance/error/backlog symptoms. Drain new requests before termination; measure maximum permitted grace time. The 30-second lease proposal is unsafe to accept without measuring reported 90-second calls. Durable jobs need renewable ownership, fencing and restart recovery; fencing local writes cannot undo an external charge. During uncertain model outcomes, reconcile instead of blindly resubmitting.

Keep both schemas and old event handling through the rollback window; rehearse rollback while versions coexist. Model billing and sent email are irreversible external effects requiring separate recovery. Decision, operations and provider ownership remain unresolved. No simultaneous-version test, rollout, rollback or production observation occurred. Related blue/green, canary and migration skills are not installed locally; this self-contained plan does not infer their implementation.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
