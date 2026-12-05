# Architecture Knowledge Maintenance Plan — domain reference

## Decision and review questions

### 1

Inventory architecture artifacts with scope, source revision, responsible role, linked decisions and intended audience.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Define freshness triggers such as dependency upgrades, boundary changes, incidents, schema changes and ownership changes rather than relying only on a calendar.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Reconcile documents with source and runtime evidence; distinguish historical ADR reasoning from current-state diagrams. Supersede decisions without erasing their history.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Specify update responsibilities, link integrity checks, review evidence and an archive/deprecation policy with retained rationale.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Produce a drift review and prioritized maintenance actions. A valid link or recent timestamp does not prove that the content describes the running system.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Artifact ownership and freshness

Record artifact, source_revision, owner, review_trigger. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Architecture drift review

Record claim, source_comparison, drift_status, action. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Maintenance actions

Record action, owner, verification, retention. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://arc42.org/overview/
