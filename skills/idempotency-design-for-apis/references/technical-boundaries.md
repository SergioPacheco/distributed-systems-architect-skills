# Idempotency boundaries

RFC 9110 section 9.2.2 distinguishes intended effect from response equality:
https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

PostgreSQL 18 uniqueness enforcement includes concurrent conflicting inserts:
https://www.postgresql.org/docs/18/index-unique-checks.html

Use the deployed version's documentation. Scope keys by principal/tenant and logical operation; reauthorize replay. A unique local claim must be coordinated with durable local state. For an external effect, specify what happens if the provider succeeds and local bookkeeping fails: provider idempotency, lookup/reconciliation, or an explicitly unresolved outcome. Never claim that a local unique row makes remote billing atomic.

POC: run concurrent equal keys and conflicting payloads, kill the caller after provider success but before saving the response, restart, and count local outcomes and provider attempts separately. In a fake-provider run, conclusions stop at the fake boundary. Also test retention expiry and restart; a sequential in-memory test is insufficient evidence of distributed safety.
