# backward-compatibility-strategy — generation decision

Status: proposed, unapproved.

Fit: yes for evolving PlanCompleted while historic v1 records and independently rolled email consumers remain. Making rules_version mandatory immediately would be destructive in effect. Adding an optional field is only conditionally safe: old parsers must actually tolerate unknown fields and semantics must remain unchanged.

| Phase | Proposed change | Gate and rollback |
|---|---|---|
| Inventory | Enumerate producers, email consumers, retained v1 events and parser settings | Owners and dates unassigned; do not assume Kafka registry exists |
| Expand | Accept missing rules_version as unknown legacy provenance; add optional field for new producers | Never infer a historical rules version from today's configuration |
| Migrate | Upgrade readers before writers; record explicit rules version only when known | Old and new readers process retained v1 and new optional-field events |
| Verify | Compare semantic outcomes and consumer/schema usage | Replay historic v1, unknown-field cases, duplicate e1 and previous binary against new data |
| Contract | Tighten only after all writers/readers and retention/replay paths are evidenced safe | No removal date authorized; retain legacy path until documented exit gate |

Propose bidirectional compatibility checks in CI for JSON contracts (both old-reader/new-writer and new-reader/old-writer), rather than treating a registry mode name as proof. Registry presence and serialization technology are unknown. Versioned envelope changes may be necessary if existing readers reject additions. Unknown enum handling needs an explicit safe policy; silently mapping an unsupported completion state to success would be wrong.

Duplicate e1 deliveries must not produce duplicate email. Preserve event IDs; an inbox/delivery record can deduplicate local intent, while external delivery still needs provider semantics and crash-window handling. Event schema compatibility alone does not guarantee idempotence. Likewise unique drafts.request_id does not prove atomic provider billing.

Proposed accountable roles: event producer maintainer and each consumer maintainer; names, dates, retention and acceptance thresholds remain unresolved. Record schema/consumer versions and legacy-read counts without sensitive payloads. Test exact rollback before retiring compatibility paths. No compatibility test, CI gate, backfill, registry change or consumer upgrade has been executed.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
