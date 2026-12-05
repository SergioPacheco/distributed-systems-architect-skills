# Data Exposure and Retention Assessment — domain reference

## Decision and review questions

### 1

Inventory data categories, purpose, source, organizational owner and destinations, including telemetry, prompts, attachments and backups.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Trace collection, transformation, access, external disclosure, storage, deletion and recovery. Separate confirmed contract terms from assumptions about a provider.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Minimize fields sent externally and define role/tenant boundaries, redaction, secrets handling and support access. An instruction to an LLM is not an access-control boundary.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Document proposed retention, deletion propagation, backup restoration implications and jurisdiction/contract questions for qualified review; do not claim legal compliance from this artifact.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Define synthetic-data tests for redaction and authorization and a response procedure for accidental disclosure. Record residual exposure and owner decisions.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Data flow inventory

Record category, purpose, destination, classification. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Exposure and retention controls

Record surface, minimization, access_rule, retention. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Disclosure verification

Record scenario, method, limitation, owner. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- https://genai.owasp.org/llm2026/llm012026-prompt-injection/
