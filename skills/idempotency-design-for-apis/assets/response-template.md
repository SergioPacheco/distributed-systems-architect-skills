# idempotency-design-for-apis: <task title>

Status: provisional / proposed / evidence-backed result (state scope).

## Task and intended outcome

## Evidence and assumptions

| Claim | Type | Source | Limitation |
|---|---|---|---|

## Native output

An idempotency design note per write endpoint or message handler (often embedded in the API's OpenAPI spec or a dedicated `docs/architecture/idempotency.md`) specifying: whether the operation is idempotent by construction or requires an explicit key, the dedup store schema and TTL, the atomic claim mechanism, the conflict behavior on key reuse with a differing body, and the documented client contract for generating and reusing keys — feeding directly into API documentation for integrators and into the saga/message-consumer retry design.

## Alternatives, trade-offs and decision status

## Verification and next action

Record actual commands/results only if executed; otherwise mark planned. Identify owner or unresolved authority. Do not imply approval from a filled template.
