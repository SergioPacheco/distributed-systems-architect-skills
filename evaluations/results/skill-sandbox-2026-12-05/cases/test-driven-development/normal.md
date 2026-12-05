# Local TDD exercise — coordinating-assistant resumed application

Scope: only the disposable Python fixture. The repeated-ID requirement means one list entry per logical request; different IDs remain independent. It does not represent a payment/provider implementation.

A new regression test was written first: repeated r1 calls must both return count 1. The supplied repeated-entry test and this new test failed on the existing append-always function; the different-ID test passed. The full local unittest command exited 1 before the fix. The minimal change appends only if request_id is absent, then returns the count. The same full local command then exited 0 with three tests passing. See [actual red/green command output](resumed-commands.json), the fixture source and new test.

No unrelated code was changed. The single-process list membership check is not atomic under arbitrary concurrency, durable after restart, or a mechanism to deduplicate external billing. Those are different requirements and would need their own failing tests and implementation. Production and provider readiness remain unverified. This demonstrates a bounded fixture red/green cycle, not universal architecture correctness.
