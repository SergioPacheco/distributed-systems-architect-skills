# api-gateway-design — generation decision

Status: proposed, unapproved.

Decision: defer a new gateway and BFF. Four developers maintain one Java application; multiple backend addresses, divergent clients and duplicated edge controls are not demonstrated. A gateway cannot resolve ambiguous receipt or duplicate model billing. Keep the existing application ingress while its actual deployment is established.

| Surface | Proposed routing and control | Domain responsibility |
|---|---|---|
| Submit generation | POST /generation-requests → application; authenticate, bound payload and per-user admission | Authorize teacher/tenant; durable logical request ID; reject conflicting reuse |
| Status | GET /generation-requests/{id} → application | Check ownership; expose received/running/failed/ready and draft link |
| Draft | GET /drafts/{id} → application | Object authorization; private response; no shared caching |

These are proposed contracts, not deployed routes. Preserve authenticated identity to the application; do not trust client-supplied identity headers. Retain domain validation, request deduplication, generation and notification ordering inside application services. No aggregation endpoint is needed; status must not trigger model calls. If future service extraction justifies an edge tier, use versioned path configuration, strip spoofed identity headers and choose signed downstream identity with authenticated network boundaries. Centralize TLS, coarse admission, access logs and token validation there; retain resource authorization in each backend.

The gateway would add a critical failure domain and operating cost against an unapproved no-increase constraint. Multi-instance ingress, certificate rotation, shared rate-counter semantics and rolling configuration rollback would require explicit design once actual infrastructure is known. A mesh is not evidenced. Avoid retries of billable POST requests at ingress. Measure route latency, auth failures, admission rejections and correlation IDs without logging prompts.

Next: application and operations roles (unassigned) should establish ingress topology and client inventory, then test routing, spoofed headers, tenant isolation, instance loss and configuration rollback in an authorized environment. No network or runtime checks were executed.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
