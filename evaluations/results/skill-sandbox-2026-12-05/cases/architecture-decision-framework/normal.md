# architecture-decision-framework

Status: proposed analysis of synthetic local evidence.

Decision proposal: retain one Java deployment with clearer internal modules; investigate durable asynchronous draft generation before considering service extraction. The framework fits the sponsor's architectural choice, but Kafka and microservices do not yet have evidence of independent scale, deployment or ownership needs.

The business problem is ambiguous receipt and duplicate submissions, not an established throughput ceiling. Teachers need a durable receipt and findable draft; one teacher explicitly tolerates delayed review. Four developers, a claimed three-week deadline, uninterrupted access and flat infrastructure cost favor a small reversible increment. None is an approved architecture or quantified quality target.

| Option | Benefits | Costs and limits |
|---|---|---|
| Keep current synchronous flow | Lowest change cost | Model wait blocks caller; email precedes save in source |
| Modular application plus durable jobs | Durable receipt, bounded work, easier recovery | State machine, retry ownership, outbox and reconciliation complexity |
| Kafka and separate services | Potential independent scaling | Added deployment/on-call/network cost; benefit unmeasured |

Propose accepting a request with an idempotency key and returning its persisted identity/status. Complete a draft before scheduling notification, using a local transaction plus outbox if event publication is required. An outbox does not make email or provider billing exactly once. PostgreSQL exists; JMS dependency alone proves neither broker topology nor semantics. The old asynchronous/after-commit document conflicts with current source; resolve implementation configuration before migration.

Keep provider access behind a narrow replaceable port. First measure duplicate submissions, SQL behavior, workload, provider tail latency and monthly cost. The three synthetic samples show 151 SQL statements each and 5–8.5 seconds of model wait; they cannot establish production percentiles. Scale workers only after measuring provider quotas and database capacity. Roll back entry routing while preserving accepted jobs; never discard queued work. Authority and operational ownership remain unresolved. Planned validation: concurrent submission, crash/ack gaps, stale worker completion and notification-after-commit. No tests or approval claimed.

Confidence: Medium; incomplete source/configuration and no production evidence.
