# Data Exposure and Retention Assessment

Artifact: `assess-data-exposure`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Full prompts should not enter general logs; external disclosure remains gated on classification and verified provider terms.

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

## Data flow inventory

| id | category | purpose | destination | classification | evidence_ids |
|---|---|---|---|---|---|
| inventory-R1 | Course ID and teacher ID | Select requested plan; authorization meaning must be confirmed | Browser -&gt; application; persistence lookup proposed | Actual classification unknown; possible linkable identifiers. Data owner unresolved. | E1, E2, E3, E4, E5, E6, P1 |
| inventory-R2 | Full prompt including any selected course/teacher content | Model generation; necessity of each field unproven | Application -&gt; external model and general application logs in supplied proposal | Unknown; do not assume public or assert particular personal data fields. | E1, E2, E3, E4, E5, E6, P1 |
| inventory-R3 | Generated response, errors and usage metadata | Return plan and diagnose service | Browser; persistence, traces and backups not evidenced and require discovery | Unknown; generated content may repeat input or include malicious HTML/instructions. | E1, E2, E3, E4, E5, E6, P1 |

## Exposure and retention controls

| id | surface | minimization | access_rule | retention | evidence_ids |
|---|---|---|---|---|---|
| controls-R1 | Provider request and response | Proposed allowlisted purpose-specific fields; remove direct identifiers where unnecessary; redact secrets; reject disallowed categories | Server enforces actor/resource authorization before collection and dispatch; model instructions are not an access boundary | No provider retention commitment established; require contract on retention, training, deletion, region and subprocessors before sensitive traffic. | E1, E2, E3, E4, E5, E6, P1 |
| controls-R2 | General application logs and telemetry | Replace prompt/response bodies with correlation ID, bounded status and safe metrics; redact error paths too | Proposed restricted operations/support roles with audited access, tenant boundaries and no prompt bodies | No actual duration supplied; data owner must approve a short operational schedule, deletion job and evidence. Do not invent a retention term. | E1, E2, E3, E4, E5, E6, P1 |
| controls-R3 | Database, backups and restored copies if present | Discover stores first; avoid duplicating prompts; retain only necessary plan/job state | Proposed least privilege service identities and time-limited audited support access | Define deletion propagation, backup expiry and restoration re-deletion; backup presence and durations unknown. | E1, E2, E3, E4, E5, E6, P1 |
| controls-R4 | Accidental disclosure response | Disable external dispatch, preserve minimal restricted incident evidence and identify affected data | Proposed incident lead, privacy/security reviewer and data owner; identities unresolved | Request provider deletion under verified terms; confirm limits and notifications with qualified reviewers; no compliance claim. | E1, E2, E3, E4, E5, E6, P1 |

## Disclosure verification

| id | scenario | method | limitation | owner | evidence_ids |
|---|---|---|---|---|---|
| verification-R1 | Canary sensitive text in synthetic prompt and error | Planned adapter/log sink fixture tests assert absence in logs/traces/errors and expected minimized outbound fields | Local artifact validation does not test redaction; real provider deletion/retention cannot be inferred | Application and privacy nominees; unassigned | E1, E2, E3, E4, E5, E6, P1 |
| verification-R2 | Unauthorized actor requests another course | Planned runtime integration matrix for cross-user, cross-tenant if applicable, and mismatched teacher/course; verify no model dispatch | Static dependency tests cannot prove authorization; tenancy is not supplied | Application/security nominees; unassigned | E1, E2, E3, E4, E5, E6, P1 |
| verification-R3 | Delete then restore hypothetical stored data | Planned synthetic database and backup lifecycle experiment after inventory and authorization | No backup implementation, recovery test or deletion guarantee available | Data/platform nominees; unassigned | E1, E2, E3, E4, E5, E6, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | P1, E6 | Review synthetic outbound payloads and all telemetry sinks after implementation. |
| C2 | planned | P1, E6 | Confirm retention and deletion evidence with provider/data owner; no legal compliance finding is asserted. |

## Open questions

- What data fields actually enter prompts, outputs, errors, traces and backups?
- Who classifies data and approves retention and support access?
- What verified provider contract, deletion, region and training terms apply?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
