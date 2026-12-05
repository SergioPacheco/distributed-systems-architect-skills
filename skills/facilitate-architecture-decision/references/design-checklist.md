# Architecture Decision Facilitation Record — domain reference

## Decision and review questions

### 1

Define the exact decision, scope, decision authority and deadline; separate preparation from an actual decision meeting.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Establish common criteria linked to requirements and compare no change and viable options. Leave unknown costs and metrics unknown rather than scoring them as zero.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Expose incompatible objectives and irreversible consequences, with evidence needed to resolve disagreement. Weights and thresholds require owner agreement.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Prepare a recommendation and discussion agenda, record dissent and conditionally accepted risks, and attribute any recorded approval to evidence.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Write a bounded ADR handoff with revision triggers and accountable actions. No artifact script grants decision authority.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Alternative comparison

Record option, benefit, tradeoff, evidence_needed. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Decision rights and positions

Record decision, authority, position, agreement_status. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Decision and review conditions

Record recommendation, condition, dissent, review_trigger. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://arc42.org/overview/
