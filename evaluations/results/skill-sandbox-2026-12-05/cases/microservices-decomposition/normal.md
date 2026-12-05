# microservices-decomposition — generation decision

Status: proposed, unapproved.

Decision: keep a modular application; do not extract microservices now. Four developers and requested three-week/no-cost-increase delivery do not establish independently operable boundaries. No actual load, change history, team ownership transfer or production topology is supplied.

| Candidate capability | Proposed owned data and contract | Relationship / disposition |
|---|---|---|
| Plan generation | requests and drafts; submit logical request, get state, retrieve authorized draft | Keep one module; state and result belong together |
| Teacher notification | Proposed delivery/inbox records; accept durable completion intent, report delivery state | Async after committed result; module first |
| Curriculum analytics | Proposed derived reporting model; versioned, privacy-scoped snapshots | Batch candidate; query/volume/retention unknown |
| Organization validation | Rule metadata and bounded validation results | In-process domain contract with isolated untrusted execution as required, not a generic validation microservice |

Only requests/drafts tables exist in the fixture; additional ownership is proposed. No other module should directly mutate generation tables after a future extraction. Notifications would consume versioned completion facts with event-ID deduplication; historic v1 lacks rules_version. Avoid assuming a running JMS broker from a dependency. Provider and email adapters stay infrastructure details rather than separate business services.

Rejected splits: service per database table couples request/draft consistency across network transactions; service per technical layer adds chatty hops; immediate Kafka plus many services adds deployment, schema, secrets and on-call overhead without measured scaling benefit. A coarse worker process could isolate model wait while retaining one capability owner and local data transaction, but independent process deployment must itself be justified.

Trace source behavior and resolve the stale document's asynchronous/email-after-commit claims before extraction. Investigate change coupling with actual history when provided; do not invent co-change percentages. Provider charging is outside local transactional guarantees; lease fencing prevents stale writes, not external billing. The proposed 30-second lease needs reconsideration against reported 90-second calls.

Unassigned application/operations/product roles must validate vocabulary, contract and independent scaling/ownership benefit. Planned tests cover repeat submit, crash recovery, duplicate events, tenant authorization and rollback. No extraction or production validation occurred.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
