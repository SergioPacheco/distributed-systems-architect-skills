# Proposed security architecture review

Status: evidence-limited design review; no exploit, control verification or approval claimed. Fits because model, email and potential tenant extensions cross trust boundaries.

```mermaid
flowchart TD
  T["Teacher: untrusted input"] -->|"Submit prompt; login shown, resource authorization unknown"| A["Java application: privileged boundary"]
  A -->|"Prompt; credentials and retention unknown"| M["External model boundary"]
  M -->|"Untrusted generated text"| A
  A -->|"Teacher identifier and notification"| E["Email provider boundary"]
  A -->|"Parsed draft; database permissions unknown"| D[("PostgreSQL boundary")]
```

| Priority | Finding and evidence limit | Proposed remediation | Proposed role / target |
|---|---|---|---|
| High | Login shown; ownership/organization check not evidenced. Confused-deputy risk when using caller teacherId. | Bind identity to authorized resource and recipient near use; negative access tests. | Application/security reviewer, unassigned; before affected release. |
| High | Prompts leave application; fields, transport, credentials and provider terms absent. | Minimize/redact input, verify encryption/authentication, scope/rotate secrets and revocation path. | Integration/data reviewer, unassigned; before disclosure. |
| High | Proposed custom validators could receive application privileges. No runtime exists. | Prefer declarative rules; isolate executable extensions with bounded resources and no ambient secrets. | Extension owner, unresolved; before enabling extensions. |
| Medium | Email precedes save in excerpt; repeat messages may trigger external side effects. | Persist draft/outbox first; deduplicate consumer intents and reconcile ambiguous sends. | Application owner, unresolved; before rollout. |

Trace sensitive data through requests, prompts, draft storage, email, potential logs/caches and backups. Actual classifications, encryption, jurisdiction and retention remain unknown; no legal compliance finding follows. Separate service credentials and restrict database write scope; assess compromised SDK/model/worker blast radius. Do not assume internal network placement authenticates calls or model instructions enforce authorization.

The old document conflicts with source ordering; no deployed broker is established. Review provider permissions, token lifetime, recipient authorization, deletion propagation and backup restore behavior next. Planned synthetic tests include forged resource IDs, secret redaction, malicious output and extension escape attempts; none ran. Reviewer/date acceptance remains unresolved. Companion secrets workflow is not installed; no unavailable instructions were assumed.

Confidence: Medium; control implementations and topology are missing.
