# Architecture Debt and Evolution Roadmap — domain reference

## Decision and review questions

### 1

Inventory architectural constraints, repeated change friction, reliability exposure and expiring dependencies with evidence and affected outcomes.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Distinguish debt from an intentional trade-off or a desired feature. Record the cost of deferral and uncertainty rather than inventing a financial number.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Compare reduce, contain, replace and accept options; record effort ranges, confidence and prerequisites. Any scoring weights are proposals until agreed.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Sequence improvements with feature work, migration coupling and reversibility; define a checkpoint to reconsider priorities when evidence changes.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Assign owners and measurable exit conditions and track results. A framework upgrade is not successful debt reduction merely because deployment completed.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Debt inventory

Record item, observed_impact, deferral_risk, evidence_gap. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Remediation alternatives

Record item, option, effort_and_uncertainty, exit_condition. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Evolution sequence

Record increment, prerequisite, owner, review_trigger. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://arc42.org/overview/
