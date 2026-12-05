# Java Architecture Rule Verification Plan

Artifact: `verify-java-architecture-rules`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Conditional static conformance plan with explicit import and non-vacuity requirements; execution blocked by absent source/build evidence and exercise scope.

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

## Architecture rule catalog

| id | rule_id | invariant | scope | verification | evidence_ids |
|---|---|---|---|---|---|
| rules-R1 | J1 | Proposed: presentation classes do not depend directly on persistence; application mediates use cases | Resolve actual production package roots from source/build first. Import compiled production output for all relevant modules; exclude only documented test/fixture/generated roots, separately inventory generated application code. Exact patterns not supplied. | Before rule, assert total production imported classes &gt; 0 and presentation/application/persistence sets each &gt; 0; assert representative known class from each after discovery. Fail if any relevant set empty. Record imported names/counts and revision. Then check forbidden dependencies. | E1, E2, E3, E4, E5, E6, P1 |
| rules-R2 | J2 | Proposed: persistence does not depend on presentation or application; application does not depend on presentation | Same explicitly enumerated production module output and actual roots as J1; dependency targets include cross-module classes, not only a single package sample | Assert source and target layer populations and expected module coverage nonzero; reject cycles among the three layers. Reflection/framework injection may evade static analysis; review separately. | E1, E2, E3, E4, E5, E6, P1 |
| rules-R3 | J3 | Proposed: code with provider interaction cannot depend on administrative execution adapters | Identify actual provider and admin capability packages/classes from code and build before writing selectors; no actual names exist in evidence | Assert provider relevant set nonempty; absence of admin package is documented capability-review evidence, never manufactured nonempty count. If selector-based forbidden-dependency rule has no targets, explicitly report not applicable/inconclusive and review external execution paths. Static test cannot prove no runtime tool execution. | E1, E2, E3, E4, E5, E6, P1 |
| rules-R4 | L1 | Runtime object authorization and transaction atomicity are outside static rule guarantees | Application endpoints, worker execution and DB transaction integration tests are future separately scoped work | Authorization tests cover identity/resource/action/revocation; DB tests cover commit/rollback/crash and duplicate effects. Annotation or bytecode dependencies do not prove runtime authorization, proxy interception or distributed atomicity. | E1, E2, E3, E4, E5, E6, P1 |

## Positive and negative fixtures

| id | rule_id | conforming | violating | execution_status | evidence_ids |
|---|---|---|---|---|---|
| fixtures-R1 | J1 | Planned fixture: synthetic presentation calls application API; application calls repository | Planned fixture: synthetic presentation imports/calls repository directly; J1 must fail | Not executed. Keep fixture classes outside production import; run fixture-specific imports with nonzero relevant-set assertions. | E1, E2, E3, E4, E5, E6, P1 |
| fixtures-R2 | J2 | Planned fixture: presentation -&gt; application -&gt; persistence acyclic graph | Planned fixtures: persistence -&gt; application and application -&gt; presentation edges; each rule must fail; add a three-layer cycle | Not executed. Each mutation fails for intended reason, not compilation/import failure; conforming fixture passes later. | E1, E2, E3, E4, E5, E6, P1 |
| fixtures-R3 | J3 | Planned fixture: provider adapter returns inert text without admin dependencies | Planned fixture: provider adapter invokes synthetic admin executor dependency | Not executed; fixture selectors require nonempty provider/admin populations even if actual application has no admin package. | E1, E2, E3, E4, E5, E6, P1 |
| fixtures-R4 | J1/J2 non-vacuity | Planned fixture imports known production-shaped classes in every required layer | Planned empty-import and misspelled-layer-selector fixtures must fail guard assertions | Not executed. No counts, test commands, revisions or passing Java outputs are available. | E1, E2, E3, E4, E5, E6, P1 |

## Legacy exception controls

| id | rule_id | exception | owner | expiry_or_exit | evidence_ids |
|---|---|---|---|---|---|
| exceptions-R1 | J1/J2/J3 | No legacy violations observed or exceptions approved; source unavailable. Proposed register uses exact class/edge/rationale and decision link, with no silent broad exclusions | Java architecture owner and accepting authority unresolved; proposed security reviewer for sensitive exceptions | Require explicit expiry date or remediation milestone before exception activation; fail expired exceptions and report growing baseline. | E1, E2, E3, E4, E5, E6, P1 |
| exceptions-R2 | L1 | Static pass can never waive runtime security/transaction checks | Application/security/data owners unresolved | Release gate remains until separately executed runtime evidence; no static-only exception to authorization guarantees. | E1, E2, E3, E4, E5, E6, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | P1, E6 | Later inspect source/build and compiled classes, pin compatible tooling, then record real commands/revision/class counts. No guessed Java command is claimed executed. |
| C2 | planned | P1, E6 | Later run conforming, violating and empty-import fixtures separately from application checks. |
| C3 | planned | P1, E6 | Runtime authorization and transaction verification remains independent and unexecuted. |

## Open questions

- What exact module/package names, production class outputs and generated-code boundaries should be imported?
- What Java/Jakarta, ArchUnit/JUnit versions and build plugins are compatible?
- What representative classes and expected class counts establish coverage?
- Which actual authority approves dependency rules and time-bounded exceptions?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
