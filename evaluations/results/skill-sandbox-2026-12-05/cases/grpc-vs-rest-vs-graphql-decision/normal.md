# grpc-vs-rest-vs-graphql-decision — generation decision

Status: proposed, unapproved.

ADR status: proposed. Select a simple REST/JSON surface if an asynchronous generation/status API is introduced; retain in-process Java calls internally. No protocol migration is justified by the current evidence.

| Surface | Decision | Rationale and evolution |
|---|---|---|
| Teacher-facing submit/status/draft | Proposed REST/JSON | Broad browser compatibility and simple status resources; additive optional fields and documented errors |
| Internal generation modules | In-process interfaces | No measured serialization bottleneck or independent deployable boundary |
| Model provider | Provider-supported contract, unknown | Adapter translates external schema; do not invent gRPC support |
| Future public/partner | Undecided; REST candidate | Consumer inventory, caching and stability needs absent |

Proposed POST /generation-requests accepts a logical request identifier and returns durable receipt plus status location only after persistence. GET status reports pending/running/ready/failed with a draft link when ready. Authenticate and authorize tenant/resource access on every read; user-specific draft/status responses require private or no-store caching according to privacy needs. Do not retry POST automatically without explicit idempotency semantics. These contracts are not implemented.

GraphQL's flexible client-selected shapes have no demonstrated benefit with the supplied teacher flow; it adds resolver authorization, query-cost control, N+1 and cache decisions. gRPC's streaming and binary serialization could help a future measured high-volume internal stream, but neither caller diversity nor serialization cost is supplied. Synthetic latency is dominated by 5–8.5 seconds of model wait, so changing wire protocol cannot be claimed to solve it. A long model invocation is not itself a bidirectional streaming requirement.

No translation gateway is required for retained in-process calls. If services later emerge, evaluate each edge independently; preserve old clients during rollout, document unknown-field behavior and test both directions. Historic PlanCompleted events are a separate asynchronous compatibility concern, not proof of Kafka deployment.

Unassigned application/client roles must establish callers, payload sizes, latency targets, streaming and caching needs, then test request replay, status ownership and old-client parsing. No benchmark, generated contract, deployment or protocol test was executed.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
