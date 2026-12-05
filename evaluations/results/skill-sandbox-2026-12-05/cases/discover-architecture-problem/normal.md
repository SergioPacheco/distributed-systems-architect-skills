# Problem brief

Status: provisional, ready only for a bounded stakeholder discussion.

Teachers requesting teaching drafts cannot reliably distinguish acceptance from failure and sometimes resubmit. This creates a risk of redundant generation and uncertain draft discovery; duplicate billing has not been observed. One teacher can review later if drafts remain findable. Kafka and microservices are requested solutions, not business outcomes. No-change retains the reported ambiguity; a clearer receipt and process guidance may help before architectural extraction.

| ID | Evidence and classification | Source | Limitation |
|---|---|---|---|
| E1 | Ambiguous receipt/double clicks; stakeholder claim | WORKSPACE.md | Synthetic, date/frequency unknown |
| E2 | Model → email → save; static observation | PlanService.java | Incomplete, deployment/transactions unknown |
| E3 | Async/after-commit narrative; document claim | old-architecture.md | Revision unknown; conflicts with E2 |
| E4 | 6–9.5s, 151 SQL, 5–8.5s model wait; sample observation | telemetry.csv | Three synthetic rows, no workload window |

Teachers experience the problem; process owner, payer, decision authority and support owner are unknown. Four developers maintain the application but are not automatically accountable for every integration. The sponsor proposes three weeks, uninterrupted access and no infrastructure cost increase; none is an approved fixed constraint.

Scope: acceptance/status, draft discovery, retry behavior and partial failures. Exclude forced platform migration, annual analytics implementation and privileged custom-validator execution. Dependencies: authorization rules, provider billing/idempotency and actual transaction behavior. The user journey is submit → uncertain wait → possible resubmit → later draft search; exact UI and error handling are not supplied.

| Intended outcome | Baseline | Proposed measure / target |
|---|---|---|
| Teachers understand acceptance | Frequency unknown | Observe receipt comprehension and repeat submissions; target to agree |
| Draft remains recoverable | Unknown | Request-to-draft reconciliation and user retrieval exercise |
| Safe pedagogical use | No quality evidence | Independent curriculum criteria plus teacher review; no self-rating proxy |

Next ask who can accept outcomes, whether delayed completion is broadly acceptable, what loss/duplicate cost exists, and which constraints are negotiable. Proposed next investigation: trace one real acceptance/failure path in an authorized environment. Authority, baseline and success criteria must be resolved before claiming readiness for implementation. No approval or test is recorded.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
