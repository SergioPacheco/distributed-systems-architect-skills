# legacy-integration-adapter-design

Status: proposed analysis of synthetic local evidence.

Proposed anti-corruption adapter boundary for historic PlanCompleted events. The skill fits versioned event coexistence; it does not establish that the old architecture document describes deployed behavior. Keep the adapter inside the application unless measured isolation needs justify a service.

Target contract: CompletionNoticeV2 {eventId, requestId, rulesProvenance, durableDraftReference}. This is a proposed internal type, not a claim that v1 contains missing values. Generation business rules remain in the core; the adapter translates and validates only.

| Known legacy representation | Translation/policy |
|---|---|
| type=PlanCompleted, schema=v1 | Version-dispatched legacy decoder; preserve original version |
| Missing rules_version | Explicit LegacyUnknown provenance; never substitute current rules |
| Repeated event_id=e1 | Durable consumer inbox uniqueness; resume recorded effect state |
| request_id=r1 | Opaque external identity; resolve canonical request with validated mapping, never silently cast to BIGINT |
| Missing required identity / unknown schema | Quarantine with reason and redacted diagnostic; no completion/email |
| Legacy consumers send email | Audit ownership; one delivery authority per intent during coexistence |

Completion eligibility requires authoritative durable-draft lookup. Raw message fields cannot prove commit. SQL fixture identifiers are numeric while event request identifiers are textual; mapping is unresolved and must not be fabricated. JMS transport, acknowledgement and serialization details stay inside the adapter. Its public contract exposes domain results and explicit translation errors, not broker types.

Record anomaly counts by schema and reason, duplicate counts and quarantine age without logging sensitive prompt/content. A shared versioned mapping avoids divergent ad hoc consumers. Retire only after producer/consumer inventory, backlog and retention windows show no required v1 traffic; those windows are unknown. Track remaining v1 events/consumers, then remove decoder and compatibility branches with rollback artifacts retained for the agreed period.

Planned checks cover duplicate e1, absent rules version, unknown schema, malformed identity, missing draft and interrupted email outcomes. No real legacy samples or broker are available; synthetic coverage would not establish production compatibility. Adapter owner and recovery authority need nomination. Related hexagonal/migration skills are not installed locally, so this is a self-contained bounded design, not an implemented integration.

Confidence: Medium; incomplete source/configuration and no production evidence.
