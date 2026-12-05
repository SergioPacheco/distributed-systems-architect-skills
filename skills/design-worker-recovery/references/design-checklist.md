# Worker Recovery and Concurrency Protocol — domain reference

## Decision and review questions

### 1

Define accepted work, persistent states, execution attempts and the terminal-state invariant. Distinguish broker delivery state from job state.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Choose an atomic claim mechanism and execution token or version. Bound external call time, lease duration and heartbeat; show what happens when heartbeat stops.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Require token-checked completion and recovery that invalidates stale tokens. A lease does not cancel an in-flight provider call.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Persist bounded retry/deadline state across restarts. Coordinate next-attempt scheduling with acknowledgement; include a sweeper for stranded work and quarantine for poison inputs.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Test claim races, lost responses, expiry during provider execution, commit-before-ack failure and stale completion. State remaining duplicate-call cost and recovery authority.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Durable execution transitions

Record from_state, event, atomic_condition, to_state. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Lease and execution ownership

Record claim, expiry_policy, completion_guard, external_limit. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Recovery and retry cases

Record failure, action, budget, verification. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
- https://www.postgresql.org/docs/current/explicit-locking.html
