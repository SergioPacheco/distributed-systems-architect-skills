[Proposed ADR](docs/adr/0001-proposed-database-generation-jobs.md)

# ADR candidate: Use database-backed generation jobs before a broker

## Status
Proposed. Candidate number 0001 in this isolated workspace only; repository ADR sequence and reviewers are unavailable. No acceptance or implementation is implied.

## Context
Four developers maintain Java/PostgreSQL. Teachers report uncertain receipt and repeat clicks; later review is acceptable if drafts remain findable. A sponsor requests Kafka/microservices, three-week delivery, uninterrupted access and no infrastructure cost increase; these competing goals are unapproved. Source emails before save, conflicting with an undated architecture note. JMS dependency does not establish a deployed broker.

## Options Considered

| Option | Benefit | Cost / reason for current disposition |
|---|---|---|
| Synchronous generation | Least new machinery; immediate result when successful | Holds request during model wait; ambiguous timeout encourages repeated work. Retain as baseline; reject as proposed target unless measured UX proves adequate. |
| PostgreSQL job plus worker in Java application | Durable receipt, existing datastore, recoverable review workflow | Requires claiming, fencing, retries, status UI and cleanup; chosen provisionally. |
| Broker-backed generation | Independent consumers and throughput isolation; potential replay | Deployment and operating cost unknown; schema/replay/email safety additional work. Defer until requirements justify it. |

## Decision
Propose implementing database-backed generation jobs within the existing application. Persist a logical request key and status before returning its receipt; persist a draft and notification intent atomically where supported. Do not treat this proposal as approved work.

## Consequences
Positive: teachers can locate pending and completed drafts; notification failures need not repeat generation. Negative: database scheduling adds operational responsibility and eventual completion semantics. A proposed 30-second lease is unsafe to accept against reported 90-second calls without measurement; use bounded calls, renewable claims and fencing after testing. Local unique draft/request constraints do not prevent repeated provider billing or duplicate email after an ambiguous acknowledgement.

Review authority and ownership remain unresolved. Planned validation: concurrent clicks, worker death, expired claims, provider timeout and save/notification failure. Revisit if queue lag, DB contention, independent consumers or mandated replay exceed agreed budgets, or provider semantics invalidate retry design. Link this candidate from the future architecture index and retain rejected options when superseding. No tests or review performed.

Confidence: Medium; deployed topology and workload are unknown.
