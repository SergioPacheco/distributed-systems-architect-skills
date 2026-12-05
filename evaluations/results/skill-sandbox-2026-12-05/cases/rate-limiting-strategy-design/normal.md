# Conditional rate-limiting design
The workflow fits protecting potentially expensive model generation, but repeated clicks first need idempotency. No actual request rate, provider quota or billing ceiling is known; numeric configuration cannot be responsibly derived yet.

| Traffic class | Proposed enforcement / dimensions | Behavior |
|---|---|---|
| Generation acceptance | Service token bucket per authenticated user within tenant ceiling, plus independent global provider budget | Any exhausted applicable dimension rejects; no charge or request side effect before admission |
| Worker model dispatch | Global downstream rate budget plus concurrent-call bulkhead | Rate and concurrent occupancy are distinct; bounded queue and maximum backlog age require targets |
| Receipt/status reads | Separate cheaper service bucket with authorization | Preserve status access during generation load; do not return another user's cached data |
| Anonymous login/upload if present | Coarse edge abuse control; scoped IP/key controls | Endpoints not demonstrated; do not configure fictitious gateway |

Derive sustained rate from minimum of provider contractual capacity, measured app/database capacity with agreed headroom and affordable cost rate. If provider capacity is Q and mean occupancy is W seconds, investigate concurrency approximately Q×W, accounting for tails; the 90-second report is unmeasured. Burst capacity must be constrained by provider burst allowance and backlog tolerance, not a round number.

For one application/database, evaluate a transactional PostgreSQL budget operation first. Multiple nodes need atomic check-and-decrement across composing dimensions or explicit reservations; naive GET/check/INCR races. Redis/Lua is an alternative only after cost, durability and failure semantics justify it. No Redis or distributed gateway is established by the fixture.

Proposed client contract: 429 with Retry-After derived from next admissible time and documented quota headers; exponential backoff with jitter and reuse of the logical idempotency key. State whether failed/admitted/retried calls consume each budget. Protect expensive dispatch on limiter-store failure by bounded rejection or queuing, not unlimited fail-open; status reads can use separately bounded degradation.

Rate limiting acts on volume; circuit breaking responds to downstream failure. Instrument rejections by dimension, queue age, budget-store latency, accepted work and provider costs. Test concurrent exhaustion and store outage after targets are accepted. None ran. Confidence: Medium; limits and deployment remain unknown.
