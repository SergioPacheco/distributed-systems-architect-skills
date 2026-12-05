# Domain module map for the Java application
Status: proposed organization; no repository-wide dependency analysis or code movement performed.

PlanService.java combines access checking, model invocation, parsing, notification and persistence. That is a concrete boundary to improve, but the incomplete method does not prove a large god class or circular dependency. WORKSPACE.md establishes four developers; keep one deployable application and incremental module boundaries unless independent deployment has measured value.

| Domain module | Owns | Public boundary |
|---|---|---|
| plans | Generation request state, draft provenance, completion policy | SubmitPlan, GetRequestStatus, FindDraft |
| curriculum | Rule revisions and deterministic validation | ValidateDraft with explicit rule revision |
| notifications | Durable notification intent and delivery state | ScheduleDraftReady, delivery status |
| reporting | Authorized annual snapshots and report lineage | BuildReport, ReadPublishedReport |
| access | Identity and organization membership policy | Authorization decision interfaces |

Within plans, keep domain policies free of framework, model SDK and repository implementation imports. The application use case coordinates authorization and transaction boundaries through ports; infrastructure adapters implement PostgreSQL, model and email access. Interface adapters translate UI or future worker inputs. Dependency inversion means infrastructure implements inward-facing ports; domain must not import infrastructure even though the upstream layer sketch can be read that way.

Do not create a shared package merely for convenience. Move only genuinely reused concepts after their semantics match across modules. Expose domain APIs rather than another module's tables or Hibernate entities. Prevent plans↔notifications cycles by publishing a durable notification intent through a port; decide transaction ownership before implementation.

First slice: characterize existing order, extract model and notification ports without behavior change, then separately propose commit-before-notify behavior. Preserve request identity and draft uniqueness; tests must cover authorization and duplicate submission. Source and old document disagree, so document current evidence before declaring conformance. Proposed checks include import restrictions and adapter contract tests, all unexecuted because this is not a compilable full project.

Alternatives: framework-wide services/controllers folders hide business ownership; immediate services add operational boundaries without evidence. Next obtain package tree, build modules, transaction configuration and existing tests. No invented health metrics or production readiness. Confidence: Medium for module boundaries.
