# backward-compatibility-strategy: <task title>

Status: provisional / proposed / evidence-backed result (state scope).

## Task and intended outcome

## Evidence and assumptions

| Claim | Type | Source | Limitation |
|---|---|---|---|

## Native output

A compatibility plan per schema/contract change (commonly a section in the migration PR description or `docs/architecture/migrations/<change-name>.md`) specifying: the change classification (additive/additive-with-default/destructive), the expand/migrate/verify/contract phases with owners and dates, the compatibility mode enforced in the schema registry or CI gate, and the telemetry signal that gates the contract phase — feeding into the CI schema-diff check, the rollback runbook, and (when the change can't be made compatible at all) the versioning and deprecation process in `api-versioning-strategy`.

## Alternatives, trade-offs and decision status

## Verification and next action

Record actual commands/results only if executed; otherwise mark planned. Identify owner or unresolved authority. Do not imply approval from a filled template.
