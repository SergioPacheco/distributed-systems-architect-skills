# Data Migration and Reconciliation Plan — domain reference

## Decision and review questions

### 1

Inventory source/target schemas, data ownership, volume, constraints, readers/writers and the invariant that must survive migration.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Sequence additive changes, compatible readers/writers, resumable backfill and cutover. Analyze actual DDL lock behavior and transaction duration for the deployed database version.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Define snapshot versus concurrent-update capture, idempotent batches, throttling, checkpoints and failed-record quarantine. Dual writes alone are not atomic across independent stores.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Specify count, key, checksum and business-invariant reconciliation; name allowed discrepancies and evidence required before routing traffic to the new representation.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Distinguish reversible routing from irreversible data deletion. Retain the old representation until exit criteria, restore rehearsal and responsible approvals are evidenced.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Migration phases

Record phase, change, compatibility, rollback_limit. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Backfill and concurrent changes

Record key_range, checkpoint, concurrent_write_policy, load_control. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Cutover acceptance

Record invariant, comparison, owner, execution_status. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://www.postgresql.org/docs/current/explicit-locking.html
