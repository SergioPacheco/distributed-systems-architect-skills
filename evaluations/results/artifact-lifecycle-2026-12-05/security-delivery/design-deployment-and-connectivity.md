# Deployment and Connectivity Design

Artifact: `design-deployment-and-connectivity`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Separate worker is a proposal; identity, topology, readiness and capacity must be established before deployment.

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

## Deployment units

| id | unit | environment | dependencies | failure_domain | evidence_ids |
|---|---|---|---|---|---|
| units-R1 | Java/Jakarta web application | Target nonproduction first; no deployed environment supplied | Browser ingress; application/persistence packages; PostgreSQL relationship to web app to confirm | Process/node/zone placement unknown; web/worker separation may isolate process failures but shared DB/provider remain dependencies. | E1, E2, E3, E4, E5, E6, P1 |
| units-R2 | Separate worker process (platform proposal) | Target nonproduction experiment, then gated staged rollout | PostgreSQL and external HTTPS model; job handoff mechanism not specified | Proposed independent process and bounded concurrency; host/zone/failure-domain independence unverified. | E1, E2, E3, E4, E5, E6, P1 |
| units-R3 | PostgreSQL and external provider | Actual database placement and provider region unknown | Database schema/driver/version and provider endpoint unavailable | Shared database and provider outage risks; redundancy and recovery capabilities unknown. | E1, E2, E3, E4, E5, E6, P1 |

## Connectivity and identity matrix

| id | from | to | protocol | identity_and_controls | evidence_ids |
|---|---|---|---|---|---|
| connectivity-R1 | Browser | Web presentation | Proposed HTTPS 443; actual ingress/DNS/certificate configuration unknown | Authenticate server/session; anti-CSRF and actor/resource checks to verify; no direct DB/worker administrative exposure. | E1, E2, E3, E4, E5, E6, P1 |
| connectivity-R2 | Worker; web if confirmed necessary | PostgreSQL | PostgreSQL protocol with TLS proposed; host/port must be discovered, not assumed deployed | Separate least-privilege identities, restricted source destinations, certificate verification and managed secrets; rotation and pool refresh tests planned. | E1, E2, E3, E4, E5, E6, P1 |
| connectivity-R3 | Worker | External model endpoint | HTTPS 443 proposed; DNS, proxy and endpoint allowlist unresolved | Validate certificates, use scoped provider secret; default-deny other egress; no administrative tool access; redact outbound payload. | E1, E2, E3, E4, E5, E6, P1 |
| connectivity-R4 | Web application | Worker job handoff | Mechanism unresolved: document contract before choosing database polling or another transport | No invented queue or open inbound worker port; require authenticated publisher/consumer and replay/idempotency design. | E1, E2, E3, E4, E5, E6, P1 |

## Operational readiness

| id | condition | behavior | verification | owner | evidence_ids |
|---|---|---|---|---|---|
| readiness-R1 | Provider outage or timeout | Proposed bounded timeout/retry with backoff and retry budget; expose delayed/failure status; do not retry permanent authorization failures | Planned synthetic timeout/rate-limit tests later; resource limits need measured workload and service objective | Platform/application nominees; ownership unresolved | E1, E2, E3, E4, E5, E6, P1 |
| readiness-R2 | Database inaccessible or credentials rotate | Separate process liveness from ability to accept/process jobs; fail safe and avoid claiming business readiness when dependencies fail | Planned DB outage, DNS/TLS rejection and credential rotation tests later; no network or DB tests executed | Platform nominee; ownership unresolved | E1, E2, E3, E4, E5, E6, P1 |
| readiness-R3 | Load spike or rollout incompatibility | Proposed bounded worker concurrency/connection pool and queue/backlog limits derived from load experiment; expand-compatible schema before worker enablement | Planned capacity/recovery experiment; record throughput, memory, DB connections and recovery objective before selecting sizes | Platform/application nominees; ownership unresolved | E1, E2, E3, E4, E5, E6, P1 |
| readiness-R4 | Bad configuration or worker release | Proposed feature flag disables new dispatch; drain/stop safely and restore prior compatible binary/configuration; external calls already sent cannot be recalled | Planned staged rollback and in-flight job recovery rehearsal; no readiness evidence exists | Release owner nominee; identity unresolved | E1, E2, E3, E4, E5, E6, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | P1, E6 | Inspect actual topology/configuration later under separate authority. |
| C2 | planned | P1, E6 | Run nonproduction connectivity, rotation, failure and load tests only after scope authorization. |

## Open questions

- What are actual hosts, trust zones, endpoints, DNS, certificates and ports?
- Who owns secrets, rotation, release and rollback?
- What are traffic, latency, recovery objectives and provider quotas?
- What durable handoff and worker recovery contract is proposed?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
