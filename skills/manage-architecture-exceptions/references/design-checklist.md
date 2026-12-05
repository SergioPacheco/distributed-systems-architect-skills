# Architecture Exception Register — domain reference

## Decision and review questions

### 1

Identify the exact rule, why it exists, the requested deviation and affected systems/data; distinguish a request from an approved exception.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Compare remediation and alternatives and document operational, security and maintenance consequences with actual evidence.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Define scope, owner, compensating controls, monitoring, expiry and exit conditions; an indefinite exception without review is a risk to expose.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Record decision authority and approval evidence only when supplied. Approval of a schedule does not imply acceptance of every risk.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Track verification and expiry, escalating unresolved conditions through the documented governance process without silently normalizing the deviation.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Exception requests

Record rule, deviation, reason, scope. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Compensating controls and exit

Record control, owner, verification, expiry. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Exception decision record

Record authority, evidence, decision, status. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://arc42.org/overview/
- https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
