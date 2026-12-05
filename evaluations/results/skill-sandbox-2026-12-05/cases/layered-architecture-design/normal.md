# layered-architecture-design — generation decision

Status: proposed, unapproved.

Fit: modest responsibility separation is useful; a full application restructuring cannot be honestly completed from the incomplete, noncompilable PlanService snippet. Deliver this architecture contract and leave implementation/CI enforcement explicitly pending.

| Proposed location | Responsibility | Allowed dependencies |
|---|---|---|
| presentation/generation | Parse teacher request, authenticate context, map response/status | Application use cases and transport DTOs |
| application/generation | Submit/claim/generate/save orchestration; notification intent after durable result | Domain and application-owned ports |
| domain/plans | Draft validity, lifecycle invariants, known rule-version provenance | Java domain types only; no JSF/JPA/HTTP clients |
| infrastructure/generation | PostgreSQL repository, model/email adapters and eventual event publishing | Implements inner interfaces; framework and SDK code |

Dependency rule: presentation → application → domain; infrastructure depends on inner contracts. Bootstrap alone wires adapters. Proposed ports include DraftRepository, GenerationRequestStore, ModelGenerator and NotificationIntentStore; transport DTOs and ORM records map at the boundaries rather than becoming domain entities.

Current source demonstrates orchestration and I/O in one method, but imports, injection and actual packages are absent, so a specific layering violation cannot be confirmed. More concrete is effect ordering: email is called before repository.save. Separating layers alone does not fix that. Proposed use case persists a validated draft and durable notification intent in one local transaction, then a separate dispatcher performs email. Database transactions do not encompass model billing or guarantee exactly-once external delivery.

Keep this in one deployable application. Reject one service per technical layer and premature interface proliferation for trivial code. Domain validation must not migrate wholesale into controllers or gateway rules. Keep untrusted organization validators behind constrained adapters and execution boundaries.

Implementation handoff: application maintainer (unassigned) should obtain compilable sources/build configuration, extract ports incrementally, preserve public behavior, and add an existing-tooling architecture rule that rejects domain imports of presentation/infrastructure/framework packages. Required negative-control CI evidence and real behavior tests are not available. No Java files were modified, no restructuring or CI gate was executed; the native implementation deliverable remains blocked by missing project inputs.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
