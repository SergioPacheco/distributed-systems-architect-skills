# strangler-fig-migration-pattern

Status: proposed analysis of synthetic local evidence.

Conditional migration plan: incremental replacement fits only if a replacement need and seam are confirmed. Four developers and a three-week proposal do not justify rewriting the application as microservices. Prefer a local boundary refactor first; no deployed legacy topology is established.

| Order/seam | Why | Proposed cutover and retirement |
|---|---|---|
| 0: request façade | Establish stable identity/status contract | Initially delegate 100% to existing implementation; prove transparent behavior |
| 1: draft/status reads | Lower external-effect risk; teacher needs findability | Compare authorized results; small cohort then expand; remove old reader after agreed observation |
| 2: acceptance/job dispatch | Resolve double clicks and ambiguous receipt | Route by stable request/cohort identity; preserve one write authority; retire old acceptance only after drain |
| 3: generation/completion | Highest model/billing/email risk | Controlled cohort with side-effect ownership; retire old worker and v1 consumers only after backlog/retention review |

Existing PostgreSQL remains the source of truth during coexistence. Avoid unplanned dual writes: old/new handlers use one authoritative request state and completion version. An outbox can couple local state and intent, not guarantee a single email/provider charge. Reversible façade routing cannot undo external calls or divergent writes; reconcile outstanding attempts before rollback.

Shadow only pure transformations/read results using captured, privacy-safe inputs. Do not run both real model and email paths in shadow: that can double cost and notify twice. Compare draft properties with domain review, not only textual equality. Keep missing rules_version as unknown for historical messages, and test duplicate event e1 compatibility before switching consumers.

Use stable cohorts so retries follow the same authority. Expansion gates must be agreed from correctness, queue age, error, cost and teacher usefulness measurements; no percentages or observation windows have been accepted. Track migrated eligible requests/features over total eligible requests/features, failures and remaining legacy backlog; current production progress is unknown.

After each stable cutover, drain and remove legacy path, then simplify/remove the temporary façade after full retirement. Operational owners and release authority are unresolved. Referenced decomposition/canary skills are not installed; use this explicit plan without claiming their execution. No cutover, comparison test or approval occurred.

Confidence: Medium; incomplete source/configuration and no production evidence.
