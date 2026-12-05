# Architecture Threat Model — domain reference

## Decision and review questions

### 1

Define system scope, assets, actors, data flows and trust boundaries using the current design; identify unknown deployment and identity assumptions.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Walk each boundary and privileged action through abuse scenarios, authentication, authorization, tampering, availability and sensitive data exposure. Include compromised dependencies.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Prioritize risk with explicit impact/likelihood rationale and uncertainty. Avoid treating a numerical score as accepted risk or a checklist as comprehensive security.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Map each mitigation to a component, responsible role and verification method; retain residual risk and the actual authority needed to accept it.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Review changed flows and tests with security stakeholders. Record only actual approvals; do not insert secrets or private production data in the shared model.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Assets and trust boundaries

Record asset, flow, trust_boundary, protection. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Abuse cases and controls

Record abuse, impact, mitigation, verification. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Residual risk decisions

Record risk, uncertainty, authority, decision_status. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
