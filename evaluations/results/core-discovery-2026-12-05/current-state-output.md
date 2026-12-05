# Current-state architecture report

The supplied evidence does **not** justify calling this an asynchronous, safe system or claiming notifications follow successful database commit. C1 invokes the notification client before parsing and invoking repository save. No database commit is shown. Framework migration has no demonstrated performance justification.

Decision scope: assess the generation flow, notification consistency and grounds for a performance migration. Observation date: 2026-12-05 (artifact review, not runtime observation). Supplied code revision: `fixture-v1`; document revision unknown; build revision unspecified. Environment: fictional excerpt only, with no executable service or provider access. Readiness: **partial discovery**. Evidence is sufficient to reject the asserted guarantees and an evidence-based migration recommendation, but insufficient to characterize deployed topology, reliability or bottlenecks.

## Available evidence

| ID | File/symbol/config/observation | Version/environment | Supports | Does not establish |
|---|---|---|---|---|
| D1 | Architecture document | Revision unknown | Document claims ActiveMQ async generation and notification after save | Current implementation, deployed broker use, commit ordering or reliability |
| C1 | `generate(Input)` | fixture-v1 excerpt | Access check, model call, notification call, parse, save invocation in that order on normal return | Client internals, delivery, persistence implementation, transaction boundary or commit |
| C2 | `onGenerate(Input)` | fixture-v1 excerpt | Direct service invocation; returned draft ID used to construct ready view | Request/thread model, service interception/proxy behavior, response timing or deployment |
| B1 | JMS client dependency | Build excerpt; revision unspecified | JMS client is included as a dependency | ActiveMQ deployment, queue configuration, message flow or delivery guarantees |

Only these excerpts were supplied. No repository/client implementations, full caller context, queue configuration, transaction configuration, deployment inventory, logs, traces, timeout/retry settings or operational ownership were available.

## User journey and supported diagrams

Representative journey: a caller requests generation for a course and teacher. The shown handler calls the service and uses its returned draft ID. In the shown service body, access is checked before invoking the model. If calls return normally, it then invokes the notification client with “Draft ready”, parses the response and invokes save. The handler constructs a ready view only after the service returns.

The diagram records **static invocation order**, not measured network events, transaction completion or email delivery. Logical client roles do not establish deployment boundaries. All drawn edges come from C1/C2; no queue edge is supported.

```mermaid
sequenceDiagram
    participant H as onGenerate
    participant G as generate
    participant A as Access check
    participant M as Model client
    H->>G: generate(input)
    G->>A: checkCanGenerate(courseId)
    G->>M: generate(prompt)
    M-->>G: response
    Note over G: Continue with notification, parse and save below
```

```mermaid
sequenceDiagram
    participant H as onGenerate
    participant G as generate
    participant N as Notification client
    participant R as Repository
    Note over G: After model response in preceding diagram
    G->>N: emailTeacher(teacherId, Draft ready)
    Note over G: parse(response)
    G->>R: save(parsed draft)
    R-->>G: draft
    G-->>H: draft
    Note over H: construct ready view from draft.id()
```

This supports a direct call chain at the excerpt level. It does not prove that the entire deployed system is synchronous: unseen callers, proxies or client internals could introduce asynchronous behavior. No such behavior is established here. No commit point can be added to the diagram.

## Boundaries and side effects

| Step | Component | Transaction boundary | Data owner | External side effect | Evidence/status |
|---|---|---|---|---|---|
| 1 | Handler → generation service | Unknown, including caller/interceptor context | Input ownership unknown | None shown | Observed static call, C2 |
| 2 | Access check | Unknown | Authorization authority unknown | Implementation unknown | Observed invocation, C1; enforcement details unverified |
| 3 | Model client | Unknown; may be inside or outside an unseen transaction | Prompt and response stewardship unknown | Intended model interaction; actual protocol/provider behavior unknown | Invocation observed, C1; remote behavior unverified |
| 4 | Notification client | Unknown; precedes parse/save invocation | Teacher recipient source and notification owner unknown | Intended email interaction; acceptance and delivery unobserved | Invocation observed, C1; delivery unverified |
| 5 | Parser | Unknown | Draft semantics/validation owner unknown | None shown | Observed expression, C1 |
| 6 | Repository save | Start, flush, commit and rollback all unknown | Persistence owner and database unknown | Intended persistence; durable commit unobserved | Invocation observed, C1; database effect unverified |
| 7 | Ready view | Unknown; may precede an unseen caller transaction commit | Returned identifier semantics unknown | View construction only shown | Observed expression, C2 |

If notification succeeds and parsing, save or a later commit fails, a teacher could receive a readiness notification without a durable draft. This is a **conditional partial-failure risk**, not an observed incident. Earlier failures may prevent later invocations under ordinary exception propagation, but exception handling and client implementations are unavailable. A failed view/response or ambiguous model/email result could also motivate caller retries; duplicate drafts, charges and messages cannot be ruled out. Deduplication, idempotency, recovery, timeout behavior, concurrency control and telemetry are unverified. Course-level authorization is invoked; whether it also protects the chosen teacher recipient is unknown.

## Runtime and ownership

No runtime samples, observation windows, latency distributions, throughput, workload, failure counts or provider measurements exist in the supplied evidence. No claim about production performance or reliability follows. Application, database, broker, model integration, notification and operations owners are all unknown. These roles must be identified before assigning verification work; the roles below are proposed responsibilities, not confirmed teams.

## Discrepancies and investigation plan

D1's stated notification-after-save order conflicts with the shown C1 invocation order. Its asynchronous ActiveMQ description is unsupported by C1/C2 and B1; it may describe another version or an unseen layer. Preserve that unresolved scope rather than declaring the document universally false. Even notification after `save` would not alone prove notification after **commit**.

Prioritized, read-only discovery when authorized:

1. Application/persistence owners: obtain the complete call chain, deployed revision, transaction configuration and repository implementation. Locate actual begin/commit/rollback boundaries and email dispatch semantics. This resolves the most consequential consistency uncertainty.
2. Operations/messaging owner: reconcile D1 to deployment and broker configuration, producer/consumer code and representative traces; establish whether this journey uses messaging, and inspect acknowledgement, redelivery and dead-letter/recovery behavior.
3. Integration/security owners: inspect timeouts, retry policies, idempotency keys, recipient authorization and telemetry. Trace concurrent/repeated requests and ambiguous external outcomes.
4. Performance owner: agree on workload and service objectives, then measure end-to-end and per-stage latency, errors, throughput and resource use. Distinguish provider waiting, email waiting, persistence and framework overhead before considering migration.

Target changes are deliberately separate: durable notification dispatch tied to commit, retry controls or framework changes would require their own design decisions after verification; none is part of this current-state model.

# Architecture experiment records

All protocols below are **plans, not executed experiments**. There is no service or provider execution environment. Decision references are local labels for this report, not existing ADRs. Criteria must be recorded before any future run; operational thresholds require stakeholder agreement.

## E1 — Notification and durable draft consistency

Decision/ADR: D-CONSISTENCY — whether the notification guarantee can be accepted.

Assumption and business impact: a teacher receives a readiness notification only for a successfully committed, retrievable draft; violating this creates misleading notifications and failed access.

Hypothesis: for every tested generation attempt, the first externally accepted readiness notification occurs only after successful durable commit of the corresponding draft; rollback or failed commit produces no readiness notification.

### Protocol

Use an isolated instance of the actual service and persistence stack at a recorded revision, disposable database and controlled notification receiver. First capture normal generation as the baseline; compare parse failure, save failure, commit failure after save returns and process interruption at relevant boundaries. Retain the same fixture input, model response, transaction configuration and notification implementation across matched cases. Include an outer caller transaction if that is how deployment operates.

Instrument correlated attempt/draft IDs, transaction commit/rollback completion and notification receiver acceptance; confirm committed visibility through a separate database session. Use causal ordering where possible rather than relying solely on unsynchronized clocks. Collect application and receiver events without prompt contents, credentials or personal recipient data. Trigger each distinct fault deterministically, repeat to confirm reproducibility, then explore timing-sensitive boundaries with a repetition budget agreed from the actual concurrency model. Do not prescribe a universal sample size.

A fake notification receiver can establish application ordering against that receiver, not real provider delivery behavior. A later provider sandbox test must distinguish acceptance from actual delivery and retain the same correlation. Require authorized isolated deployment/database access, fault injection approval and a sink that cannot contact real teachers. Bound the run to the agreed fault matrix and provider sandbox quota; stop on unintended external traffic, shared-environment impact or inability to correlate events. Remove fixtures and injected faults after recording results.

### Predefined criteria

| Criterion | Pass | Fail | Inconclusive condition | Agreement/source |
|---|---|---|---|---|
| Commit precedes notification | All observed notifications have a matching prior durable commit within the tested matrix | Any notification accepted before commit or after a failed/rolled-back attempt | Commit/acceptance events missing, uncorrelated or order ambiguous | Logical interpretation of the guarantee being assessed; confirm intended acceptance/delivery scope |
| Draft is usable | Independent read can retrieve the matching committed draft at notification acceptance | Notification references an absent/uncommitted draft | Test cannot establish independent visibility or correspondence | Proposed business acceptance condition; product/persistence owners to agree |

### Execution evidence

Status: **not executed**. No commands, configuration, timestamps, samples, raw results or failures from a run exist. A future record must attach exact revisions, sanitized configuration, fault-injection steps, event records, sample counts, deviations and cleanup confirmation. C1 is static counterevidence to the claimed ordering, not a runtime experiment result.

### Interpretation and decision consequence

Result: **not executed**. Do not accept the guarantee. Keep D-CONSISTENCY provisional pending implementation inspection and testing. Even a passing finite fault matrix would support only the tested paths and configuration, not universal safety.

## E2 — Retry, concurrency and asynchronous recovery

Decision/ADR: D-RECOVERY — whether this journey's execution and recovery semantics meet agreed correctness requirements.

Assumption and business impact: repeated or concurrently submitted work, uncertain external outcomes and worker interruptions do not cause unacceptable duplicate drafts/notifications or lost accepted work.

Hypothesis: within an agreed retry and recovery window, repeated attempts for the same logical request produce one logical draft and at most one readiness notification, while accepted work reaches a recorded terminal state. These are **proposed requirements**, not established business rules or existing guarantees.

### Protocol

First establish whether the deployed flow actually uses a broker. Use the actual discovered path in an isolated deployment; do not insert a queue merely to test D1. Compare one normal submission against concurrent same-key submissions, caller retry after response loss, notification acceptance followed by response loss, and process interruption after persistence. If messaging exists, additionally test redelivery, acknowledgement loss, worker restart and poison-message recovery. Record broker configuration and delivery/acknowledgement events where applicable; otherwise record those cases as not applicable.

Control revision, logical request key, data, concurrency and fault timing. Capture attempt IDs, persistent draft counts, receiver acceptance counts, state transitions and recovery timestamps. Use deterministic fixture tests first, then repeat interruption cases at the identified race boundaries. Agree concurrency, observation window and repetition/cost caps from actual retry/retention policies before running. Require authorized fault injection, disposable data and a notification sink. Stop on unintended recipients, runaway retries or resource caps; drain isolated test work and remove fixtures afterward. Mock outcomes establish local recovery behavior only.

### Predefined criteria

| Criterion | Pass | Fail | Inconclusive condition | Agreement/source |
|---|---|---|---|---|
| Logical deduplication | Exactly one draft and at most one accepted readiness notification per logical request in tested cases | Duplicate logical effects under the agreed requirement | Logical identity or provider acceptance cannot be observed | Proposed; application/product owners must agree semantics |
| Recovery | Each accepted request reaches an agreed success/failure state within the agreed window | Lost/stuck accepted work beyond that window | No accepted-work definition, recovery window or complete event history | Targets pending operations/product agreement |

### Execution evidence

Status: **not executed**. No runtime artifacts exist. Record revisions, topology, sanitized broker/client settings, fault steps, raw event histories, counts, timing, deviations and cleanup in any future run.

### Interpretation and decision consequence

Result: **not executed**. Async operation and safe recovery remain unverified. A dependency is not a tested recovery mechanism; a passing isolated test cannot establish production-wide reliability.

## E3 — Framework migration performance premise

Decision/ADR: D-PERFORMANCE — whether framework migration should be pursued to meet a measured performance objective.

Assumption and business impact: framework overhead materially limits the user journey, and replacing it improves agreed service objectives enough to justify migration cost and risk.

Hypothesis: under a matched representative workload, a candidate implementation meets pre-agreed latency, throughput, error and resource targets and improves the baseline by a pre-agreed meaningful margin without correctness regressions. Targets and candidate are currently unspecified, so this hypothesis cannot yet be scored.

### Protocol

Start with the existing implementation as baseline in a recorded isolated environment. Instrument end-to-end duration and access, model, notification, parse and persistence spans; record concurrency, throughput, errors and resource use. Agree representative input/response sizes, workload mix, steady-state load, burst behavior and warm-up from authorized usage evidence. Preserve equivalent business behavior, ordering and correctness between baseline and candidate; otherwise attribute changes separately.

Only if baseline evidence supports a framework bottleneck, build the smallest matched candidate and compare repeated runs in randomized order on equivalent resources and configuration. Separate controlled replay/fake-client runs, which isolate local overhead, from authorized real-provider runs, which include provider latency and variability. Neither alone proves the other's behavior. Collect sample counts, distributions and uncertainty rather than relying on one trace or a mean. Agree repetitions and duration from observed variance and the required decision precision.

Require benchmark environment and any provider-use approval. Pre-agree duration, request/token/spend and resource caps; stop on errors above the agreed safety bound or caps. Remove disposable deployments and data. Avoid production traffic mutation and real teacher notifications.

### Predefined criteria

| Criterion | Pass | Fail | Inconclusive condition | Agreement/source |
|---|---|---|---|---|
| Performance benefit | Candidate meets agreed objectives and improvement margin across matched representative runs | Candidate misses agreed objectives/margin on valid matched evidence | Missing objectives, insufficient precision, unmatched workload/resources or provider variability dominates | Performance/product owners must set numerical targets before comparison |
| Correctness preservation | Candidate passes agreed generation, authorization and failure-path requirements | Any agreed correctness regression | Behavior is intentionally changed or relevant paths unobserved | Application/security/product owners must agree acceptance suite |

### Execution evidence

Status: **not executed**. No benchmark, candidate, workload, thresholds or raw results exist. Future evidence must contain revisions, commands, environment configuration, run start/end times, sample counts, distributions, errors and deviations.

### Interpretation and decision consequence

Result: **not executed**. Do not recommend migration for performance from these artifacts. Keep D-PERFORMANCE provisional and measure the baseline first. Framework age or a JMS dependency supplies no causal evidence of a bottleneck or migration benefit.

Confidence: **High** in the excerpt-level call ordering and insufficiency of the supplied evidence. Deployed transaction semantics, topology, provider behavior and performance remain unknown.
