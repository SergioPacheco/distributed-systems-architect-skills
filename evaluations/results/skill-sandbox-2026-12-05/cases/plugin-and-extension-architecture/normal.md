# Curriculum validator extension boundary
Status: proposed; extension design fits genuine organization-specific validation, but arbitrary privileged plugin execution is rejected.

WORKSPACE.md requests custom validators and requires boundaries. Prefer declarative rules for simple policies; add executable extensions only when that surface cannot express the actual need. Keep authorization, core invariants and publishing decisions in the host.

| Contract element | Proposed definition |
|---|---|
| Input | validate(requestId, organizationId, draftRevision, curriculumRevision, rulesVersion, sanitizedDraft); immutable typed snapshot |
| Output | Structured findings: code, severity, field path, explanation; explicit valid/invalid/error outcome |
| Permissions | Only the authorized organization snapshot; no database handles, credentials, email, billing or host filesystem |
| Identity | Invocation ID plus plugin ID/version and input digest for audit/retry |
| Failure | Timeout/crash/invalid output becomes validation unavailable, never silent success |

Use isolated out-of-process execution for organization-authored code; an in-process Java interface is acceptable only for reviewed first-party implementations with explicit trust, because it cannot by itself contain arbitrary code. Default-deny network egress and filesystem writes, impose CPU/memory/output/concurrency quotas and deadline, and restrict inputs to necessary data. Actual numeric limits await representative measurements and security review. A container alone does not establish adequate sandboxing.

Lifecycle: register signed/versioned manifest, review origin and capabilities, validate contract compatibility, stage against reference cases, activate per organization, drain in-flight invocations on upgrade, disable/quarantine on repeated failures, then unload and expire retained artifacts under policy. Host retains last usable approved version; rollback never rewrites historical validation provenance.

Version validator API separately from host release with semantic major changes for incompatible inputs/results. Support v1 and v2 conditionally during measured migration; deprecation date needs consumer inventory and agreed notice. Persist the exact rules/plugin revision with each result; historic v1 events lacking rules_version mean unknown provenance, not current rules.

Record per-plugin duration, errors, resource use and version without private draft text. Proposed SDK deliverables: schema, reference declarative and isolated validator, local contract harness, error guide and compatibility fixtures. Planned checks: tenant isolation, egress denial, infinite loop, oversized output, malformed response and teardown. No execution/certification occurred; ownership and review authority unresolved. Confidence: Medium pending trust/runtime requirements.
