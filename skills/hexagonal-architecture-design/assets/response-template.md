# hexagonal-architecture-design: <task title>

Status: provisional / proposed / evidence-backed result (state scope).

## Task and intended outcome

## Evidence and assumptions

| Claim | Type | Source | Limitation |
|---|---|---|---|

## Native output

A restructured core/adapters codebase (or module boundary) with: a `core/` package containing use cases and port interfaces with zero framework imports; `adapters/driving/` and `adapters/driven/` packages implementing those ports; at least one in-memory fake per driven port; a composition root wiring real adapters in production and fakes in tests; and a documented list of ports with what each represents.

## Alternatives, trade-offs and decision status

## Verification and next action

Record actual commands/results only if executed; otherwise mark planned. Identify owner or unresolved authority. Do not imply approval from a filled template.
