# hexagonal-architecture-design

Status: proposed analysis of synthetic local evidence.

Proposed module boundary: use ports and adapters narrowly around I/O and policy enforcement in the existing application. This fits model, persistence and notification substitution/testing; a new service and interfaces for every helper are unnecessary.

| Package / boundary | Contract and responsibility | Adapter / fake proposal |
|---|---|---|
| core/usecases | AcceptDraftRequest, GenerateDraft, FindDraft; plain domain types, zero framework imports | Invoked by UI and optional worker |
| core/ports/AccessPolicy | Authorize teacher for the specific request/organization | Framework principal adapter; allow/deny fake |
| core/ports/ModelGenerator | Generate untrusted candidate with attempt identity; explicit timeout/unknown outcome | Provider adapter; scripted response/failure fake |
| core/ports/DraftStore | Atomically persist draft + completion intent with expected version | PostgreSQL adapter; in-memory versioned store fake |
| core/ports/Clock | Obtain time for retry/lease policy | System clock; fixed/advancing fake |
| core/ports/NotificationDelivery | Deliver committed notification intent and report known/unknown result | Email adapter; recording/failing fake |
| adapters/driving | UI input validation and authenticated context translation; message-envelope translation | UI handler and future worker entry point |
| composition | Startup injects real adapters; test composition injects fakes | Core never constructs SDK/database objects |

Business rules stay in core: request ownership, permissible transitions, content validation and whether a candidate may become a draft. Do not expose JDBC connections, JMS envelopes or vendor response structures through ports. Custom validators need a restricted declarative or isolated execution boundary; an interface alone does not sandbox privileged code.

The existing source logs in, calls the model, emails and saves; client implementations and transaction configuration are missing. This artifact specifies a module design, not a completed restructuring of a compilable application. Model-generated text remains untrusted. Save the draft and notification intent atomically; email delivery is an asynchronous effect with possible duplicate/unknown results.

Planned contract checks compare real and fake semantics for persistence/version conflicts, provider failure and notification retry; planned core cases cover authorization, malformed candidates and save failure without premature email. No such tests ran. Retain one deployment and migrate one use case behind the new ports at a time; rollback wiring without abandoning accepted work. Owners and release approval remain unresolved.

Confidence: Medium; incomplete source/configuration and no production evidence.
