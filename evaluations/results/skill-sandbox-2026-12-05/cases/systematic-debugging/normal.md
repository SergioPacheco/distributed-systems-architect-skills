# Duplicate-charge investigation and fix
The debugging workflow fits a reproducible local defect. Scope is only this disposable Python fixture; this is not a payment provider or production incident.

Reproduction: `python3 -m unittest discover -s fixture/python -v` exited 1 before editing. The different-ID test passed; repeated request r1 produced ['r1', 'r1'] rather than ['r1']. Full output is in before-tests.txt.

Trace: both calls in test_repeated_id_is_one_charge pass the same list and request ID to charge(). job_store.py unconditionally appended each request. The passing different-ID test provided a working comparison: appending distinct identities is intended, while repeated identity must preserve the existing collection.

Hypothesis: unconditional mutation, rather than request identity comparison, causes the sequential duplicate. Minimal change: append only when request_id is not already in charged; preserve return len(charged). No test or unrelated Java/schema file was changed. The provided failing test already supplies the regression case, so inventing additional duplicate tests was unnecessary.

Verification: rerunning the same command after the single change exited 0; both provided tests passed. Full output is in after-tests.txt. This confirms sequential repeated identity is suppressed and distinct identities still append. It does not show concurrent atomicity, durability, tenant scoping, external billing behavior or integration with model/email code. A check-and-append on a list is not a distributed idempotency mechanism.

No further fix attempts were needed. The installed skill references TDD and final-verification workflows that are not installed as separate folders here; the supplied failing regression followed by the same fresh passing run provides a self-contained bounded alternative. No dependencies were installed and no external action occurred.

Handoff: review the small fixture diff and confirm return-value requirements if callers expect more than current list length. A real provider design would need durable atomic claims and unknown-outcome reconciliation; those are outside this authorized fix. Confidence: High for the two local scenarios; concurrent and external behavior unverified.
