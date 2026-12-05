# Worked exercise: AI-generated teaching plan

This is a fictional learning exercise, not a description of a production system.

## Inputs

A Java application lets a teacher request a draft teaching plan. Generation may take tens of seconds. PostgreSQL stores application state; assume a message broker is available, but verify whether it is necessary. A human must review the draft. Actual load, latency, rules, provider limits, and cost are unknown.

## Investigation sequence

1. Use requirements mapping to specify measurable acceptance and completion targets. Label numerical targets as proposals until negotiated.
2. Compare synchronous execution, a durable database job worker, and broker-backed execution.
3. Map transaction boundaries. If using a broker, examine the database/publish gap and transactional outbox as an option.
4. Define idempotency for submission and persistence. Explain that a unique database result does not guarantee a single paid external model call.
5. Define leases, execution tokens, bounded retries, recovery, deadlines, and provider limits.
6. Keep model output untrusted. Validate objective curricular rules in backend code and enforce access outside the model.
7. Define observability, cost limits, a representative evaluation set, and human review.
8. Record the choice, rejected alternatives, consequences, open questions, and conditions for revision in an ADR.

## Expected artifacts

- Context and component diagrams.
- Success and failure interaction sequences.
- Requirements-to-decisions-to-tests traceability table.
- ADR comparing the three execution alternatives.
- Failure matrix and recovery ownership.
- Validation and incremental rollout plan.

## Questions for review

What happens when the worker dies after the provider responds? Can a stale worker overwrite a newer attempt? What happens if publication succeeds but its confirmation is lost? Can duplicate delivery create duplicate drafts? Can one teacher retrieve another unit's request? How is pedagogical usefulness measured separately from syntactic validity?
