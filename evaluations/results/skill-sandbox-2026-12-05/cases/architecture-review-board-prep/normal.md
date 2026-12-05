# Review packet: recoverable teaching-plan generation
Status: proposed packet; no board session, approval or accepted ADR exists.

Teachers cannot reliably tell whether their request was received and may click twice. Recommend discovery plus a durable request/status boundary in the existing application before committing four developers to Kafka and service extraction. The sponsor's three-week, uninterrupted-access and zero-cost-growth wishes remain unvalidated constraints.

| Option | Value | Cost and risk |
|---|---|---|
| Instrument and repair current synchronous path | Lowest operational change; clarify status and save/email order | Long model waits remain; restart recovery needs design |
| PostgreSQL-backed durable job in existing deployment | Recoverable acceptance, bounded retries, findable drafts | Leasing, idempotency and external-call ambiguity require tests |
| Kafka plus microservices | Could separate scaling and ownership if justified | New operations, consistency and cost burden; no measured need |

Context (proposed): teacher → educational application → model/email providers; application owns PostgreSQL records. Container view: UI/status interface → application coordinator → durable request repository; worker claims requests and persists draft plus notification intent. Notification dispatcher sends after commit. This does not claim that a broker or worker is deployed.

Source evidence: PlanService.java emails before repository.save, whereas old-architecture.md claims post-commit asynchronous generation. Treat source order as observed and transaction semantics as unknown. events.jsonl repeats e1; schema.sql gives draft request uniqueness, which cannot prevent repeated provider calls or email.

| Risk | Proposed responsible role; timing |
|---|---|
| Duplicate paid calls after timeout | Backend/provider owner, unassigned; before design approval |
| Teacher access or private attachment leakage | Security/product reviewer, unassigned; before pilot |
| Cost increase and capacity unknown | Sponsor/operations, unassigned; before commitment |
| 30-second lease versus reported 90-second calls | Backend reviewer, unassigned; before worker implementation |

Ask: feedback on options and agreement to collect evidence, not release approval. Budget, security classification, deployment ownership and rollback authority remain unanswered. Proposed rollback disables new routing while retaining accepted jobs and readable drafts; irreversible emails cannot be retracted. Next: reconcile runtime topology and measure workload/cost. Packet distribution and post-meeting decision capture are planned only. No tests run. Confidence: High on evidence limits.
