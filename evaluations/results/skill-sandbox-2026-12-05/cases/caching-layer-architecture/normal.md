# Conditional caching decision
Do not add Redis or multiple cache tiers yet. The workflow fits evaluating cache safety, but the supplied samples point primarily at model waiting: 7/8, 8.5/9.5 and 5/6 seconds respectively. Each records 151 SQL calls; neither query plans nor repeated-read reuse is available. These synthetic samples do not establish production hit rate or percentiles.

| Entity | Tier/pattern/key | Expiry and consistency | Protection / failure |
|---|---|---|---|
| Public static help/assets | Existing HTTP client cache, versioned asset URL, only if actually public | Immutable content hash; new revision yields new URL | No shared user data; origin fallback bounded by capacity |
| Versioned curriculum reference | Conditional application cache-aside; curriculum:v1:{tenant}:{rules_version}:{locale} | Proposed immutable-version entry; changing references publish new version; TTL and retention await policy | Per-key coalescing, TTL jitter if expiring; bounded database fallback |
| Receipt/status and editable draft | No shared cache initially | Read authoritative state for findability and authorization; no accepted staleness budget | Avoid cross-tenant keys and stale authorization |
| Model response | No cache recommendation | Inputs may include private data and policy versions; repeat request is an idempotency problem | Never infer acceptable reuse or provider billing protection |

Evaluate query fetch strategy and repeated reads before buying cache capacity. Reject write-behind for authoritative drafts: loss tolerance is unapproved. Write-through still does not make cache and PostgreSQL an atomic distributed transaction. Explicit invalidation needs every writer and a race-safe version protocol; events must not be assumed deployed merely from a JMS dependency.

Capacity, maximum object size, eviction policy and numeric TTL remain unknown. Proposed owner: application maintainer, assignment pending. Before implementation measure working-set size, hit/miss and eviction rates, origin saturation, stale reads and tenant separation. Rehearse cache outage and expired-hot-key bursts under representative load; cap fallback concurrency so failure does not overwhelm PostgreSQL. Roll back by bypassing the optional cache. No cache or test was deployed. Confidence: Medium; actual workload could change the decision.
