# Architecture Knowledge Transfer Plan — domain reference

## Decision and review questions

### 1

Identify decisions or operational tasks dependent on one person and the capability the team needs, using actual evidence rather than assumptions about individual performance.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Define a learning outcome linked to a real responsibility: explain a trade-off, review a change, diagnose a failure or execute an authorized recovery procedure.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Prepare a concise decision walkthrough, paired exercise and reference artifacts with evidence and known limitations; avoid a slide-only handover.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Use teach-back or a representative exercise to assess understanding, recording demonstrated and unobserved abilities without inventing attendance or competence.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Transfer ownership explicitly through the organization, maintain escalation access and schedule follow-up. Training completion does not grant production permissions.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Autonomy outcomes

Record responsibility, current_dependency, learning_outcome, owner. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Transfer exercises

Record exercise, artifact, success_evidence, access_boundary. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Ownership and follow-up

Record task, new_owner, acceptance_evidence, followup. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://arc42.org/overview/
- https://sre.google/sre-book/postmortem-culture/
