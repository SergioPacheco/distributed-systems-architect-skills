# Proposed fitness-function suite
This workflow fits prospective regression protection, but there are no agreed architecture rules or build metadata to enforce yet. A Java dependency suite cannot be truthfully reported as executable against the incomplete PlanService.java.

| Proposed rule / rationale | Type and native test design | Evidence and rollout |
|---|---|---|
| No presentation-to-persistence dependency | ArchUnit `presentationMustUseApplicationPort`; explicitly import real production packages and assert presentation class count > 0 | Packages/JUnit/version absent. Advisory until actual baseline and rule agreement; never pass on empty input |
| Email only after durable draft outcome | Integration `failedSaveMustNotNotify`; repository failure is negative fixture; committed save with one notification is positive fixture | Source emails before save, contrary to old document. Transaction boundaries absent; dependency checks cannot prove this |
| One logical request produces one outcome | Integration `duplicateRequestReturnsExistingDraft`; concurrent retries and crash-after-provider-success fixtures | Duplicate clicks and repeated e1 motivate it; provider billing semantics unknown |
| Receipt and generation budgets | Separate workload-driven load tests, with percentiles and completion/error counts | Three synthetic samples are not a production percentile; targets unapproved |

Proposed native layout: fitness-functions/ArchitectureRulesTest.java, integration outcome tests, and a PR job using the existing build once supplied. Do not invent dependency versions or install tools. Each failure should name the violated invariant, class/request and rationale. Exact source packages and real test runner are prerequisites for generating compilable checks.

Allowlist register: no approved exceptions. For each discovered legacy violation, require exact scope, ticket, owner, dated review and exit condition; a new violation must not silently expand it. Start advisory, establish baseline and positive/negative fixture discovery, then request blocking policy from the actual authority. Trend exception count and test runtime; review after each migration milestone and retire obsolete migration rules.

No Java tests or CI job ran. Handoff: obtain build, ADR agreement and scoped classes, then demonstrate that a deliberate violation fails and a conforming fixture passes. Confidence: High about present evidence; implementation compatibility unknown.
