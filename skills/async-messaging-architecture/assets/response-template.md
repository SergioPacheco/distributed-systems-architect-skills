# async-messaging-architecture: <task title>

Status: provisional / proposed / evidence-backed result (state scope).

## Task and intended outcome

## Evidence and assumptions

| Claim | Type | Source | Limitation |
|---|---|---|---|

## Native output

A messaging design doc (commonly `docs/architecture/messaging/<topic-name>.md`) specifying: the delivery guarantee and its scope (broker-internal vs. end-to-end with idempotency), the partition/shard key and ordering scope, the ack-point and retry/backoff policy, the backpressure mechanism (bounded prefetch, autoscaling trigger, load-shedding threshold), and the dead-letter and alerting policy — feeding into the consumer's idempotency design (`idempotency-design-for-apis`), the message schema's compatibility rules (`backward-compatibility-strategy`), and the observability dashboards tracking consumer lag and DLQ depth.

## Alternatives, trade-offs and decision status

## Verification and next action

Record actual commands/results only if executed; otherwise mark planned. Identify owner or unresolved authority. Do not imply approval from a filled template.
