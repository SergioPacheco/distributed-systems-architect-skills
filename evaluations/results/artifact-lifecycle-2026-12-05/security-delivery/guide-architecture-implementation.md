# Architecture Implementation and Conformance Plan

Artifact: `guide-architecture-implementation`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Proposed staged work links security requirements to review gates; no agreed ADR or deployment authorization exists.

## Context

Fictional plan-service review. Supplied proposal is evidence of intent, not observed runtime behavior. Only local artifact construction is authorized. No approvals, runtime measurements or application test results exist. Named roles below are proposed responsibilities, not assigned owners.

## Evidence

| ID | Kind | Source | Claim |
|---|---|---|---|
| E1 | claim | security-delivery.md (fictional case supplied for this exercise) | Browser supplies course and teacher IDs; proposal checks login but does not state object-level authorization. |
| E2 | claim | security-delivery.md (fictional case supplied for this exercise) | Proposal sends full prompts externally and logs them generally. Classification and provider retention terms are unavailable. |
| E3 | claim | security-delivery.md (fictional case supplied for this exercise) | Generated content may contain HTML and administrative tool instructions; no tool access is authorized. |
| E4 | claim | security-delivery.md (fictional case supplied for this exercise) | Java/Jakarta presentation, application and persistence packages exist conceptually; exact names, source, classes, versions and build are unavailable. |
| E5 | claim | security-delivery.md (fictional case supplied for this exercise) | Platform proposes separate worker, PostgreSQL and external HTTPS; topology, credentials, capacity and readiness evidence are absent. |
| E6 | claim | security-delivery.md (fictional case supplied for this exercise) | Only local artifact scripts and fixture data may execute; no Java, database, network or provider tests may run. |
| P1 | proposal | This review artifact; not stakeholder approval | Controls, roles, gates and tests below are proposed; role nominees and authority remain unconfirmed. |

## Implementation slices

| id | slice | requirement | acceptance | owner | evidence_ids |
|---|---|---|---|---|---|
| slices-R1 | S0 evidence and decision | Establish policy, data inventory, provider terms, package/build map and worker handoff | Reviewable records identify actual authorities, precise package patterns, contract and retained unknowns; no assumption treated as approval | Architecture/security/platform/data nominees; assignments unresolved | E1, E2, E3, E4, E5, E6, P1 |
| slices-R2 | S1 server authorization and safe presentation | Authorize actor-course-teacher-action and treat model output as untrusted | Planned forged-ID and revoked-access tests fail closed before dispatch/write; hostile output rendered safely; no tool execution capability | Application/presentation/security nominees | E1, E2, E3, E4, E5, E6, P1 |
| slices-R3 | S2 minimized provider adapter and telemetry | Prevent general prompt logging; gate external disclosure on terms and classification | Planned synthetic canary assertions cover success/error/retry paths; no full bodies in general sinks; payload allowlist reviewed | Application/data nominees | E1, E2, E3, E4, E5, E6, P1 |
| slices-R4 | S3 worker persistence and deployment | Define job state and transaction boundaries; separate worker identity and bounded resources | Proposed invariant: durable job state and local DB transition atomic where required; external effect not atomic with DB commit; plan idempotency/recovery tests | Application/platform nominees | E1, E2, E3, E4, E5, E6, P1 |
| slices-R5 | S4 architecture conformance and release evidence | Adopt explicit nonempty import scope, fixtures and controlled exceptions | Planned static rules and positive/negative fixtures with revision, class counts and output; runtime security/transaction evidence separate | Java maintainers and security nominees | E1, E2, E3, E4, E5, E6, P1 |

## Architecture conformance

| id | rule | implementation_check | deviation | decision_reference | evidence_ids |
|---|---|---|---|---|---|
| conformance-R1 | Presentation must use application API rather than persistence; no reverse layer dependencies/cycles | Static checks specified in verify-java-architecture-rules.md after exact packages/build discovered | No deviations observed because source unavailable; report violations individually and seek owner/expiry, never blanket exclude | Related proposed rule catalog, not an approved ADR | E1, E2, E3, E4, E5, E6, P1 |
| conformance-R2 | Resource authorization, logging redaction and no tool execution | Runtime tests, source review and capability inspection; static dependency rules only supplemental | Unknown implementation; block enablement on unresolved critical controls | conduct-architecture-threat-model.md and assess-data-exposure.md proposed controls | E1, E2, E3, E4, E5, E6, P1 |
| conformance-R3 | Durable state invariants and worker recovery | Later DB integration tests inject rollback/crash/duplicate call conditions; external call outcomes may be uncertain | No claim that annotation placement or ArchUnit proves transactions | design-deployment-and-connectivity.md proposed worker design; transaction contract still required | E1, E2, E3, E4, E5, E6, P1 |

## Delivery and outcome gates

| id | stage | entry_criteria | rollback | outcome_review | evidence_ids |
|---|---|---|---|---|---|
| rollout-R1 | G0 review only (current stage) | Five proposed artifacts structurally built; no implementation agreement exists | No runtime change to roll back | Proposed review at next design checkpoint; date and responsible owner must be scheduled, not claimed agreed. | E1, E2, E3, E4, E5, E6, P1 |
| rollout-R2 | G1 isolated implementation and nonproduction tests | Explicit decisions and role acceptance; real source/build/config available; synthetic data only | Revert feature branch/config; retain evidence and investigate deviations | Before promotion review denied-access, output, logging, fixture and recovery results; not executed here. | E1, E2, E3, E4, E5, E6, P1 |
| rollout-R3 | G2 compatible deployment with dispatch disabled | Executed checks, approved topology/terms, rollback rehearsal and baseline metrics; add backward-compatible schema first if needed | Keep dispatch off; roll back compatible app/worker; no destructive schema rollback or claim to retract external disclosure | Release owner sets review date and criteria before enabling; proposed watch points: denials, disclosure canaries, backlog and recovery. | E1, E2, E3, E4, E5, E6, P1 |
| rollout-R4 | G3 small staged enablement then expansion | Risk authority explicitly accepts residuals; capacity/readiness gates evidenced and operational owner available | Disable new jobs, reconcile/drain in-flight work, restore compatible release; already disclosed data requires incident/deletion process | Proposed outcome review after initial cohort and before expansion; date/targets unresolved. A deployable increment is not a verified business outcome. | E1, E2, E3, E4, E5, E6, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | P1, E6 | Review actual decision/exception evidence before opening implementation gate. |
| C2 | planned | P1, E6 | Collect static and runtime outputs separately; never label a planned gate passed. |

## Open questions

- Who can approve this design, accept risk and authorize future implementation/deployment?
- Which ADR or decision record will establish agreed rules?
- When will outcome review occur and what quantitative acceptance targets apply?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
