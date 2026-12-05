# Incident Learning and Architecture Actions — domain reference

## Decision and review questions

### 1

Record incident scope, user impact, detection and recovery evidence; distinguish reported times from measured timestamps and uncertainty.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Reconstruct the timeline and causal/contributing factors across technology, process and coordination without inventing a single root cause.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Compare actual behavior with design assumptions, alerts, runbooks and ownership. Explain why existing defenses did not prevent or limit impact.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Define prioritized corrective actions with owners, due dates or unresolved scheduling, and verification criteria; separate mitigation from prevention.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Feed lessons into ADRs, tests, risk registers and knowledge maintenance. Do not call an action complete until evidence demonstrates the intended change.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Incident timeline

Record time, event, evidence_status, user_impact. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Contributing factors

Record factor, mechanism, uncertainty, defense. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Prevention and learning actions

Record action, owner, verification, status. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://sre.google/sre-book/postmortem-culture/
