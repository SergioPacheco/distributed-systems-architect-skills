# Java Architecture Rule Verification Plan — domain reference

## Decision and review questions

### 1

Extract enforceable rules from agreed domain boundaries, such as forbidden UI-to-persistence calls and module cycles. Separate static rules from runtime transaction or access guarantees.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Map rules to actual package/class structure, build modules, generated code and test-framework compatibility; inspect compiled classes and the deployed tool version.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Design ArchUnit or equivalent rules with explicit class-import scope and checks that fail on an empty relevant set; avoid passing tests that import no application classes.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Create a violating fixture and a conforming fixture to verify each important rule. Define baselines/exceptions with owner and expiry rather than silently ignoring legacy violations.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Record commands, revisions, class counts and test output only when run. A bytecode dependency test cannot prove a distributed transaction or authorization property.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Architecture rule catalog

Record rule_id, invariant, scope, verification. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Positive and negative fixtures

Record rule_id, conforming, violating, execution_status. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Legacy exception controls

Record rule_id, exception, owner, expiry_or_exit. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://www.archunit.org/userguide/html/000_Index.html

## Java rule implementation asset

Adapt [the ArchUnit source template](../assets/ArchitectureRulesTest.java.template) only after inspecting actual package names, compiled outputs, JUnit discovery and dependency versions. The explicit import-scope assertion guards against an empty presentation selection. Add a deliberately violating fixture and confirm that the target build discovers and fails it; then run a conforming fixture. The toolkit has not compiled this asset, and artifact validation does not execute Java or establish that a target project obeys the rule.
