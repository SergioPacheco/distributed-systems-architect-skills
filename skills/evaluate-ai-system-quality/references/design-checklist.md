# AI System Evaluation Protocol — domain reference

## Decision and review questions

### 1

Define intended users, task, prohibited actions and objective rules separately from subjective quality; model output is untrusted.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Build versioned representative, adverse and privacy-safe cases with expected properties and a human-reviewed rubric. Avoid evaluating only happy paths or only a model judging itself.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Compare the current/manual baseline and candidate under matched inputs, model/prompt/rule versions and cost limits. Record variability and repeat-count rationale.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Measure domain validity, usefulness, refusals, leakage, latency and token/cost per usable result; retries and duplicate external calls belong in the cost model.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Define release criteria, human escalation, drift/regression monitoring and rollback. Label unexecuted tests and unavailable expertise; prompt instructions alone do not enforce permissions.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Evaluation dataset

Record case_group, representation, expected_property, reviewer. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Quality and operational measures

Record measure, baseline, candidate_protocol, limitation. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Release and monitoring gates

Record gate, threshold_status, evidence, rollback. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://genai.owasp.org/llm2026/llm012026-prompt-injection/
- https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
