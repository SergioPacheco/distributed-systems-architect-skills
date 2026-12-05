# Architecture Threat Model

Artifact: `conduct-architecture-threat-model`

Declared status: **proposed**. Fictional example: **true**.

This document records supplied claims and proposals. Structural validation does not authenticate evidence, approve the design, or establish production readiness.

## Summary

Prioritize object authorization and prompt disclosure before external processing; treat generated output as untrusted data.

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

## Assets and trust boundaries

| id | asset | flow | trust_boundary | protection | evidence_ids |
|---|---|---|---|---|---|
| boundaries-R1 | Course/teacher relationship and plan records | Browser IDs -&gt; presentation -&gt; application -&gt; persistence | Untrusted browser to authenticated service; object ownership boundary | Proposed application-layer permission check for authenticated actor, course, teacher relationship and action; derive actor from server identity, never request teacher ID. | E1, E2, E3, E4, E5, E6, P1 |
| boundaries-R2 | Prompts and model responses | Application/worker -&gt; external model -&gt; browser; prompts -&gt; general logs | External provider, log readers and browser HTML execution | Proposed minimization and logging allowlist; safe text rendering or reviewed HTML sanitizer; no model-to-administration execution path. | E1, E2, E3, E4, E5, E6, P1 |
| boundaries-R3 | Worker credentials and persisted jobs | Application and worker -&gt; PostgreSQL; worker -&gt; HTTPS provider | Separate processes, data store and external dependency | Proposed least-privilege separate identities and egress allowlist; topology not yet observed. | E1, E2, E3, E4, E5, E6, P1 |

## Abuse cases and controls

| id | abuse | impact | mitigation | verification | evidence_ids |
|---|---|---|---|---|---|
| threats-R1 | Authenticated user substitutes course or teacher ID | High impact: unauthorized plan read/write. Likelihood plausible because login alone is specified; actual exploitability unknown. Priority 1. | Application team proposed owner: authorize every action and resource relationship on server; deny on missing relationship; recheck for delayed jobs. | Planned synthetic two-user/two-course tests, forged IDs and permission-revocation race; no tests executed. | E1, E2, E3, E4, E5, E6, P1 |
| threats-R2 | Prompt content disclosed through provider and broad logs | Potentially high impact; classification unknown, likelihood plausible from full-prompt proposal. Priority 1. | Application and privacy role nominees: stop full-prompt logging and gate external sensitive payloads until classification and terms review; minimize and redact. | Planned canary data inspection across logs, traces, errors and provider-adapter fixtures; terms review separately needed. | E1, E2, E3, E4, E5, E6, P1 |
| threats-R3 | Generated HTML or tool instructions treated as trusted | High browser compromise/privilege impact; output may contain both, likelihood unmeasured. Priority 1. | Presentation nominee: encode text by default; isolate/sanitize any necessary HTML. Worker nominee: output is data, no administrative dispatcher or credentials. | Planned hostile HTML and instruction fixtures; browser tests and capability review later, not run here. | E1, E2, E3, E4, E5, E6, P1 |
| threats-R4 | Compromised provider/library or abusive job submission | Availability loss, exfiltration or malicious output; likelihood unknown. Priority 2. | Platform nominee: restrict destinations, cap payload/concurrency, time out calls, bound retries; review dependency provenance and updates. | Planned outage, rate-limit and dependency review; denied-egress and credential-scope tests later. | E1, E2, E3, E4, E5, E6, P1 |

## Residual risk decisions

| id | risk | uncertainty | authority | decision_status | evidence_ids |
|---|---|---|---|---|---|
| residual-R1 | External disclosure may be irreversible even after feature rollback | Retention, jurisdiction, backups and classification unknown | Data owner and qualified privacy/security authority must be identified | Not accepted; proposed release gate until review records a decision. | E1, E2, E3, E4, E5, E6, P1 |
| residual-R2 | Authorization race and injection defenses remain unverified | No application source/runtime evidence; controls above are proposals | Application owner and security risk authority unresolved | Not approved; require runtime evidence and explicit residual-risk decision before enablement. | E1, E2, E3, E4, E5, E6, P1 |

## Verification checks

| ID | Result | Evidence | Notes |
|---|---|---|---|
| C1 | planned | P1, E6 | Security review of each boundary with actual source and policy. |
| C2 | planned | P1, E6 | Runtime authorization and malicious output tests after a separately authorized implementation. |

## Open questions

- Who owns course/teacher authorization policy and risk acceptance?
- What are actual identity, tenant and object relationships?
- What provider and dependency compromise controls already exist?

## Completeness review

0 structural completeness issue(s). This count is not an architecture quality score.
