# domain-driven-design-context-mapping — generation decision

Status: proposed, unapproved.

Fit: a provisional language/context map helps challenge premature microservices. This is engineering analysis of a fixture, not a workshop or stakeholder agreement. All contexts may remain modules of the four-developer application.

```mermaid
flowchart TD
  P["External model provider"] -->|"Upstream contract; Generation ACL; synchronous call"| G["Plan generation"]
  G -->|"Upstream Published Language; completion event proposed"| N["Teacher notification"]
  G -->|"Upstream published snapshot; batch proposed"| A["Curriculum analytics"]
  V["Organization validators"] -->|"Upstream rule contract; Generation ACL proposed"| G
```

| Context | Local language and invariant | Translation boundary |
|---|---|---|
| Generation | Request = one logical teacher intent; draft = persisted reviewable output; completion requires durable draft | Model response → validated draft; untrusted text is not pedagogical approval |
| Notification | Completion = notification intent, delivery = external attempt/outcome | PlanCompleted → email intent, deduplicated by event ID; not model regeneration |
| Analytics | Outcome = report measure with provenance and period, not merely a generated draft | Operational facts → privacy-filtered reporting model; definitions unagreed |
| Organization validators | Rule/version = constrained evaluation contract, not arbitrary privileged code | Isolated validator result → domain validation outcome |

Generation is upstream for completion facts; notification and analytics are downstream. Published Language describes the desired contract, not an already reliable event platform. Historic v1 lacks rules_version and must retain unknown provenance. There is no evidence for a shared kernel or shared-database ownership agreement. A Customer/Supplier agreement must not be claimed without actual participation; proposed relationship ownership remains unassigned.

The model ACL should protect the domain from vendor schemas and invalid output; validator ACL plus process/resource/security isolation protects the application from organization code. The current parse(response) alone does not establish either boundary. Analytics volume, retention, privacy and query semantics are unresolved; no new warehouse is assumed.

Next: obtain teacher, curriculum, application and operations input to validate vocabulary and event timeline, then agree contracts, privacy and owners. Test duplicate completion, malformed model output and historical provenance in a later authorized implementation. No service extraction or workshop occurred.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
