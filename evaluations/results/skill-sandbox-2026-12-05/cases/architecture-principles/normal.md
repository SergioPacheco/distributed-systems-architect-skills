# Requirements-first architecture packet

Status: provisional design, not an accepted stack or release plan.

Problem: teachers cannot reliably tell whether generation was received and may click twice (WORKSPACE.md). Four developers face a sponsor's proposed three-week delivery, uninterrupted access and no infrastructure cost increase. These objectives are unapproved and may conflict. User count, growth, budget baseline, quality targets, offline/realtime needs and deployment topology are unknown. Requirements-first analysis fits; a full new platform does not yet have evidence.

| Artifact | Minimum useful proposal |
|---|---|
| PRD | Durable, findable receipt and draft; pedagogical acceptance requires independent criteria and teacher review |
| Architecture overview / ADR | Keep one Java application, separate generation, persistence and notification responsibilities; defer Kafka/services until requirements justify them |
| Data / ER view | requests 1 — 0..1 drafts through unique request_id; no FK is declared in schema.sql; propose durable operation identity and explicit state |
| Sequence | Login → model.generate → emailTeacher → repository.save, as supplied; commit timing is unknown |
| Components / folders | Proposed api/, domain/, repository/, integration/ seams inside the application; physical layout not inspected |
| API / security | Request generation and retrieve status; enforce object access, input limits and retry-safe acceptance |
| Deployment | Add compatible data before dependent code; rehearse rollback and old/new coexistence |

The current source can notify before persistence fails. A local unique draft row does not make earlier external effects atomic. The old architecture document conflicts with source order; JMS presence proves no active broker. Three synthetic timings show model waits dominate those samples, but do not establish production capacity. Risk at 100, 10k or 1M users depends on concurrency, provider quotas and per-request cost, all missing.

Phases: first agree receipt/quality outcomes and inspect transaction/provider contracts; then improve the smallest application boundary; then exercise duplicate and partial-failure paths; finally measure before optimizing. Keeping the stack reduces operational burden and migration cost, but retains shared deployment scaling limits. Kafka offers replay at added operations/compatibility cost; benefit and cost remain unknown. No code change, implementation test or production verification was performed. Decision and operational owners remain unresolved.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
