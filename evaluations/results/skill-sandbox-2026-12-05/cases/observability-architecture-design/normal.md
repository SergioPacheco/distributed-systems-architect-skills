# Receipt-to-draft observability proposal

Status: proposed instrumentation, not installed or verified. The design fits unknown recovery behavior and conflicting architecture evidence; an incident is not claimed.

Generate or validate a trace ID at entry, retain a durable request ID across attempts, and propagate trace context into model/email headers where supported and future event metadata. Link worker spans to originating traces rather than making a long wait one synchronous span. Treat user-supplied correlation values as untrusted. PlanService.java gives model, email and save boundaries; transaction completion needs its own actual instrumentation point rather than assuming save means commit.

| Signal | Proposed content and purpose |
|---|---|
| Structured logs | timestamp, service, version, level, event, trace_id, request_id, attempt, outcome, error_code; reconstruct state transitions and ambiguous provider outcomes |
| Request RED metrics | accepted/error totals and duration histogram by route template, bounded result and version |
| Resource USE metrics | worker utilization, pool saturation, DB errors, provider concurrency/quota errors |
| Business/recovery metrics | accepted-to-findable duration, pending-age histogram, terminal failure count, duplicate suppression, notification backlog |
| Trace spans | authorization, model.generate, parse, emailTeacher, save and actual commit/rollback if observable |

Request IDs, teacher IDs, prompts, draft content and raw URLs are forbidden metric labels. Keep identities only in access-controlled logs where needed; do not record credentials, prompts or student data by default. Three synthetic rows show 151 SQL and model wait dominating their totals; they motivate measurement, not production SLOs.

Proposed starting policy for owner review: seven-day operational logs, fourteen-day traces, thirty-day aggregate metrics; privacy/retention obligations may change these. Sample successful traces initially at 1% and retain failures via supported tail sampling, with a volume/cost cap. This is a proposal, not a configured capability.

Golden-signals dashboard: acceptance errors, end-to-end draft availability and pending age; drill down to provider latency, SQL count/pool and notification outcomes. Symptom alerts should route to an application support role, not an invented named owner: accepted work exceeding an agreed wait budget, failures breaching an agreed ratio/window, and unhandled dead letters. Numerical thresholds and routing remain open. Next rehearse model timeout, email success followed by save failure, and duplicate delivery in an authorized environment; verify trace continuity and diagnosis time. No game day or alert test occurred; referenced observability dependencies are not installed here.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
