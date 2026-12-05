# Plan contract evolution policy
Status: proposed; applies to the synthetic message boundary, not an observed public REST API.

The fixture contains two identical PlanCompleted v1 messages (event_id e1) without rules_version. Existing consumers send email. Making rules_version mandatory would break historical replay; silently inventing its value would corrupt provenance. Versioning discipline fits this compatibility risk; introducing an HTTP routing scheme does not yet fit the supplied evidence.

| Contract rule | Proposed policy |
|---|---|
| Location and granularity | Preserve the existing schema field; version PlanCompleted independently of other messages |
| Additive evolution | Optional fields allowed only with documented absence semantics; unknown enum tolerance must be established per consumer |
| Breaking changes | Required fields, renamed/removed fields, changed units/types/default semantics require a new major message contract |
| Omitted version | Existing historical messages are v1 only when provenance confirms that legacy contract; unknown contracts quarantine rather than default to latest |
| rules_version | v1 absence means provenance unavailable; v2 requires the actual applied rule revision |
| Coexistence | Proposed cap: two actively published major versions, plus retained replay readers as retention requires |
| Retirement | No sunset date until consumer inventory, retention and version usage are measured; owner and dates unresolved |

For any future HTTP API, prefer explicit URI major versions for a small Java team unless consumer requirements favor headers. Preserve any established unversioned contract during migration; reject unsupported explicit versions. This is a conditional choice, not a deployed endpoint.

Instrument version, consumer, event identity and replay mode without storing private payloads. Notify affected consumers through an approved process before retirement; no messages were sent here. Use stable event identity across redelivery and deduplicate per consumer/side effect. A version bump must not create another email for the same completed request.

Planned verification: deserialize old v1, absent rules_version, unknown enum, v2 and unsupported version fixtures; replay e1 twice and inspect durable email deduplication. No contract tests executed. Needed next: actual transport, consumer inventory, compatibility promises and retention owner. Local navigation dependencies are unavailable; this policy is self-contained. Confidence: High for fixture risk; Medium for proposed policy.
