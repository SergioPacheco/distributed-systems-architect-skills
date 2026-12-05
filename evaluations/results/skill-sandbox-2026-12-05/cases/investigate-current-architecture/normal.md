# Current-state report

Readiness: partial discovery, sufficient to expose a source/document discrepancy; insufficient to certify production architecture. Observation: local synthetic files on 2026-12-05; revision and deployment version unknown.

| Evidence | Supports | Does not establish |
|---|---|---|
| PlanService.java / generate | checkLoggedIn → model.generate → emailTeacher → save(parse(response)) | Transaction/commit, retry, provider or controller behavior |
| schema.sql | requests, drafts; unique draft.request_id | Executed schema, FK, isolation, credentials |
| events.jsonl | Duplicate v1 event e1 without rules_version | Broker topology, consumer delivery guarantee |
| old-architecture.md | Undated async/after-commit claim | Current implementation truth |
| telemetry.csv | Three synthetic totals 6–9.5s, model waits 5–8.5s | Production percentiles, bottleneck attribution |

Supported static flow:

```mermaid
sequenceDiagram
 participant S as PlanService
 participant A as Access
 participant M as Model client
 participant N as Notification client
 participant R as Repository
 S->>A: checkLoggedIn()
 A-->>S: normal return assumed
 S->>M: generate(input.prompt())
 M-->>S: response
 S->>N: emailTeacher(teacherId, Draft ready)
 N-->>S: return
 S->>R: save(parse(response))
 R-->>S: Draft
```

This shows invocation order, not measured blocking duration or remote protocol. Commit is deliberately absent. Parsing happens after notification and before save invocation.

| Boundary | Transaction / owner | Partial failure |
|---|---|---|
| Login check | Unknown implementation | Does not demonstrate teacher-object access policy |
| Model call | External; owner/contract unknown | May complete or bill before later failure |
| Notification call | External; owner/contract unknown | May send before parse/save fails |
| Parse/save | Local persistence abstraction; owner unknown | Parse error means save not invoked; save invocation is not commit proof |

No recovery, deduplication, timeout or tracing configuration is supplied. The Java excerpt has no visible queue boundary; this does not prove the entire deployed application is synchronous. JMS presence is not a running broker. Reconcile old-document claims by inspecting deployed version, caller path, client implementations and transaction configuration next, then capture authorized traces through model, notification and persistence. Separately measure failure and duplicate paths. Target outbox/async designs belong to a future proposal, not this current-state model. No runtime tests or production observations occurred.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
