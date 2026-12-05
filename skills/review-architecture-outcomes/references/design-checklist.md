# Architecture Outcome Review — domain reference

## Decision and review questions

### 1

Collect the original problem, agreed targets, ADRs, implementation changes and the actual observation window. Do not rewrite targets after seeing results.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Compare baseline and current measures under comparable workloads and explain sample sizes, errors, incomplete data and concurrent changes.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Separate implementation conformance, technical reliability and business usefulness; a faster system does not automatically improve the user outcome.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Record met, unmet and inconclusive criteria with supporting evidence. Assign remediation, target revision or further measurement through the proper authority.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Schedule decision review and communicate the bounded conclusion; a short successful pilot is not proof of sustained production reliability.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Targets and observations

Record goal, agreed_target, actual_evidence, conclusion. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Comparison and limitations

Record comparison, window, confounder, limitation. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Outcome follow-up

Record action, owner, decision_needed, review_date. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://arc42.org/overview/
- https://sre.google/sre-book/postmortem-culture/
