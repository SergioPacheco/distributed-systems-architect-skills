# Reliable Event Publication Design — domain reference

## Decision and review questions

### 1

Trace database mutation, event recording, broker confirmation and publisher bookkeeping. Identify every interval where a crash creates ambiguity.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Compare an existing single-store job, transactional outbox with polling or CDC, and available transaction coordination against actual requirements; do not introduce a broker by default.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Specify stable event identity, publisher concurrency, commit order, retry budget, consumer deduplication scope, retention and reconciliation. Publication confirmation and application processing are different boundaries.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Build the failure matrix including commit-without-send, send-without-marking, rollback, poison events and unavailable broker. Assign recovery and observability ownership.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Define a fault-injection protocol with durable evidence before accepting delivery claims. A unique database row does not guarantee a single external side effect.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Transaction and publication boundaries

Record component, atomic_scope, external_effect, confirmation. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Failure and recovery matrix

Record failure, outcome, recovery, owner. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Verification protocol

Record scenario, invariant, method, execution_status. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
