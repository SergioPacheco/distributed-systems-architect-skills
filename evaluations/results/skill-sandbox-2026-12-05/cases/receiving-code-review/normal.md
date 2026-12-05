# Review response: retain authorization and retry safety

Status: reasoned rejection of the proposed removal; no code was changed.

The comment conflates three different guarantees: authentication, object authorization, and deduplication of external effects. It asks to remove object-level authorization and retry guards on the premise that login plus a unique draft row prevents all unauthorized access and duplicate billing. The fixture does not support that premise.

| Review assertion | Local verification | Response |
|---|---|---|
| Login prevents unauthorized object access | PlanService.java calls checkLoggedIn(), then uses input.teacherId(); no object policy is shown | Authentication alone does not establish permission to generate for another teacher. Keep an object/organization policy; inspect actual access implementation before editing |
| UNIQUE draft row prevents duplicate billing | schema.sql constrains drafts.request_id; model call occurs before repository.save | The uniqueness constraint can reject a later row while a second external generation has already happened. Provider billing/idempotency is unknown |
| Retry guards are unnecessary | WORKSPACE.md reports repeated clicks and ambiguous receipt; events.jsonl repeats e1 | These are credible duplicate paths. Do not remove guards without a substitute whose scope is demonstrated |

Proposed reply: “I cannot accept this removal. The excerpt checks login but does not demonstrate teacher-object authorization. The unique draft constraint applies after model and notification calls, so it cannot make those earlier external effects retry-safe. Please identify the object policy and end-to-end idempotency mechanism you believe replace these guards, including the provider contract and crash/retry behavior.”

There is no full guard implementation or precise requested patch here; removing unseen code would be speculative. The independent Python fixture appends each charge request even if repeated; static inspection supports a duplicate bookkeeping risk but is not provider billing evidence. No fixture repair is authorized by this review task, and no test execution is needed to claim a fix because no fix was made.

Next verification, once scope is clarified: cross-teacher access tests, duplicate request and redelivery tests, and failure after external success before persistence/ack. A passing local dedup test alone would still not certify concurrent transactions, email exactly-once delivery or provider billing. The review owner and acceptance authority remain unknown.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
