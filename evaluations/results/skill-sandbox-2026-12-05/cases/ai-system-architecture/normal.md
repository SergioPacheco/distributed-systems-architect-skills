# Proposed AI generation architecture

Status: proposal based on synthetic fixture; no approved quality or release target.

The capability is draft generation followed by teacher review. A bounded deterministic workflow fits; autonomous multi-agent planning, RAG and long-term conversational memory have no demonstrated need. Four developers and a three-week proposal favor a modular Java application over new services.

`PlanService.java` invokes the model, sends email, then saves. This contradicts the undated architecture note's ordering; absent transaction/client code prevents determining actual commits or provider behavior. The three synthetic samples show model waits of 5–8.5 seconds and 151 SQL calls each; they are diagnostic clues, not production percentiles.

Propose: authenticated and resource-authorized submission → persisted request with stable logical key → bounded worker → minimized prompt → model → schema and curriculum validation → durable reviewable draft → notification intent. Teacher review remains the publication boundary. Return a findable receipt and status before generation completes. Keep state, retry count, rule/prompt version and provider attempt identifiers outside the model. Distinguish uncertain provider outcomes from safe retries; local deduplication cannot ensure exactly-once billing.

Working context contains the current request only. Retrieve curriculum references only if a measured grounding need emerges; original authorized documents remain authoritative. Do not retain prompts or attachments indefinitely. Model outputs and attachments are untrusted; validators cannot execute privileged tenant code. Use scoped tools, separate execution boundaries and bounded resources for any future extension.

Evaluate drafts on a versioned teacher-reviewed set: curriculum correctness, grounded claims, unsafe content and useful editability. Record model/rules versions, latency, failures, retries and cost without raw sensitive prompts. No threshold is accepted yet. A readable demo and self-rating cannot establish educational quality.

Next: proposed application/product reviewers confirm review workflow and cost/latency budgets; inspect provider idempotency and retention terms, transaction code and authorization. Planned tests cover malformed output, duplicate submission, save failure, timeout ambiguity and notification after persistence. None ran. Revisit RAG, routing or distribution only with observed need.

Confidence: Medium; client implementations, workload and educational evaluation are absent.
