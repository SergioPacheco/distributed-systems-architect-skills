# Teaching-plan business API proposal

Status: proposed; synthetic source analysis, no deployed API inspected.

The teacher's goal is to request a draft, know whether the request was received, and find the result later. Domain-first API design fits that problem; a distributed service is unnecessary. Actors are teachers and proposed support roles. Resources are generation requests and drafts; the action is requesting generation. Proposed lifecycle: RECEIVED → RUNNING → SUCCEEDED or FAILED; ambiguous provider outcomes need a distinct recovery state rather than a silent retry.

| Contract proposal | Rules |
|---|---|
| POST /plan-generation-requests | Authenticate; authorize teacher/organization and curriculum access; validate prompt size and references; accept an idempotency key scoped to actor and operation |
| GET /plan-generation-requests/{id} | Object-level authorization; return lifecycle, draft link or stable error code |
| GET /drafts?cursor=... | Restrict to authorized drafts, bounded cursor pagination |

A durable acceptance design would return 202 plus request ID and Location only after persistence. Repeated identical submissions should return the same request; key reuse with a changed payload should return a conflict. Retention and key lifetime require agreement. The API layer parses/authenticates; the domain owns policy and transitions; repositories hide persistence. REST is sufficient: flexible GraphQL queries and realtime WebSockets are not established needs.

Source evidence: PlanService.java checks login, calls the model, sends email, then saves. This does not establish object authorization or an after-commit notification. schema.sql makes draft.request_id unique, but that cannot protect earlier provider calls. WORKSPACE.md reports double clicks and tolerates later review; events.jsonl contains duplicate e1.

Propose errors with code, correlation ID and retryability; request-specific responses must not enter shared caches. Rate and concurrency caps require measured provider quota and workload, not invented limits. Breaking contracts need explicit versions. Next, an application/domain owner must confirm access policy, provider idempotency and billing, then test duplicate acceptance, cross-teacher access, failure after external effect and durable receipt recovery. No tests or approval occurred.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
