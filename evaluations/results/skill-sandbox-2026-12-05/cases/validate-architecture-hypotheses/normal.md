# Architecture experiment record
Decision: whether a 30-second worker lease safely permits recovery of generation jobs.
Status: protocol only; no experiment executed and no architecture target agreed.

Assumption/business impact: an expired lease can trigger another model call while the original is still executing, risking duplicate cost or notification. WORKSPACE.md reports unmeasured 90-second calls; three synthetic rows show 5–8.5s model wait and cannot bound worst-case duration. The hypothesis “a fixed 30-second lease prevents overlapping generation” is therefore unsupported.

Hypothesis for isolated validation: with renewal and fencing, only the current lease holder may persist a final draft, even when a call exceeds the initial lease and a worker crashes. This deliberately does not assert one external charge.

| Criterion | Proposed pass | Fail | Inconclusive |
|---|---|---|---|
| Local result integrity | One committed draft per accepted request; stale tokens rejected | Duplicate final state or stale overwrite | Missing durable trace or uncontrolled timing |
| Recovery | Accepted request becomes completed or explicitly reconciliation-needed after restart | Accepted request disappears or remains silently stuck | Recovery window not agreed |
| External calls/cost | Document every attempted/provider-accepted identity | Claim exactly-once without provider evidence | Provider sandbox/idempotency support absent |

Comparator: fixed 30-second claim versus renewable lease with fencing, same job fixture, delay schedule and concurrency. Future isolated protocol: seed one request; use deterministic long-call fake, kill at claim/provider acceptance/result commit, expire lease, restart second worker, inspect claims, tokens, attempts and drafts. Repeat each interleaving deterministically rather than pretend random samples establish reliability. Include failed renewal, database disconnect and lost acknowledgment. No production data, external calls or paid provider load are authorized.

Record code/config revision, clock behavior, seed, raw state transitions and commands; cap experiment to the local sandbox, stop on uncontrolled writes, discard test records afterward. The supplied Python fixture tests only charge-list behavior and cannot execute this lease protocol, so none were misrepresented as its validation.

Interpretation: not executed. Keep worker architecture provisional. A successful fake-provider run would establish local state behavior only, not billing, real provider capacity, security or production availability. Required next evidence: runnable lease implementation, provider contract and agreed recovery criteria/owner. Confidence: High on limitation; Medium on proposed protocol.
