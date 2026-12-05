# Architecture Implementation and Conformance Plan — domain reference

## Decision and review questions

### 1

Confirm decision status and scope; a proposed ADR cannot be treated as approved work. Trace requirements to implementation slices.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Define interfaces, dependency rules, transaction invariants and test responsibilities for each slice with accountable roles.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Sequence compatible database/application changes, feature flags, cutover and recovery; separate a deployable increment from a completed business outcome.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Record design deviations and evidence, decide whether to update the ADR or fix implementation, and route exceptions through the actual authority.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Close with executed checks, untested paths, deployment evidence and a dated outcome-review plan. Do not label planned tests as passed.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Implementation slices

Record slice, requirement, acceptance, owner. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Architecture conformance

Record rule, implementation_check, deviation, decision_reference. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Delivery and outcome gates

Record stage, entry_criteria, rollback, outcome_review. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://arc42.org/overview/
- https://www.archunit.org/userguide/html/000_Index.html
