# Reliable event publication: decision and failure boundaries

## Choose the boundary first

Identify the business invariant and actual stores. If one database can hold the durable request and work intent in the same transaction, compare that baseline before adding a broker. Use outbox polling or CDC when committed business changes must produce downstream events despite publisher crashes. XA/transaction coordination needs verified participant support and operational ownership; its cost is context-dependent.

| Mechanism | Benefit | Cost/limitation | Evidence that could change the choice |
|---|---|---|---|
| Durable job in existing database | Local acceptance and work intent can commit together | Polling/claim contention, retention, recovery and local capacity | Representative contention/recovery test |
| Transactional outbox plus polling | Business mutation and event intent commit atomically | Repeated publication, publisher concurrency and cleanup | Commit/send/mark crash tests and measured oldest-event age |
| Transactional outbox plus CDC | Change stream can feed publication without application polling | Connector operation, offsets, schema evolution and recovery | Connector restart/retention/rebootstrap rehearsal |
| Direct database update then send | Fewer components | Crash after commit can permanently omit event | Accept only if loss is explicitly acceptable or a proven reconciliation mechanism exists |

## Analyze every crash interval

| Interval/failure | Possible outcome | Required design response |
|---|---|---|
| Before transaction commit | No durable business result or outbox intent | Never publish an uncommitted event |
| Commit succeeds; publisher unavailable | Event intent remains pending | Observable backlog, retry/admission policy and capacity owner |
| Broker accepts; publisher loses acknowledgment | Outcome unknown, repeated send possible | Stable event ID and downstream effect deduplication/reconciliation |
| Send succeeds; marking sent fails | Event published more than once | Same event identity on retry; do not generate a fresh logical event |
| Concurrent publishers or expired claim | Overlapping sends and possible reordering | Claim/fencing policy; distinguish local bookkeeping from broker effects |
| Poison event or expired retention | Backlog, quarantine or unrecoverable history | Explicit repair owner, retention policy and replay/reconciliation procedure |

Ordering must state its scope (entity/partition/global) and how parallel publishers preserve it. A database sequence alone does not ensure send order. A broker confirmation means acceptance under its configured durability contract, not consumer completion. A unique inbox row protects a local transaction only if committed with its local effect; it cannot make remote email/billing atomic.

## Decision-changing POC

Use the candidate implementation and real configured persistence/broker in an isolated environment when available. Predefine invariants: every committed intent remains recoverable, rolled-back intent is not published, duplicates preserve identity, consumers tolerate repeats, and backlog recovers within an agreed criterion. Inject crash after commit, after send and before mark; restart and inspect both durable records and consumer outcomes. Include concurrent publisher ownership and an unavailable broker. Record workload, configuration, commands, IDs, raw evidence and residual ambiguity. A fake broker verifies only the fake contract; no test here is claimed to have run.

Assess whether the team can operate polling/CDC, repair poison events, restore offsets and reconcile consumers. More throughput is not a benefit if database contention, support coverage or provider quotas violate requirements. Set review triggers for workload, ordering needs, retention and ownership changes.

## Artifact review

Populate the local schema's boundaries, failure matrix and verification sections with evidence references. Review semantic invariants manually: structural completeness does not verify them. Reject unsupported approval/execution, erased unknown outcomes, missing recovery ownership and exactly-once external-effect claims inferred from a local row.

## Primary technical reference

https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html

Consult version-specific database, broker and connector documentation before implementation. This procedure is repository-authored; the link does not certify the proposed design.
