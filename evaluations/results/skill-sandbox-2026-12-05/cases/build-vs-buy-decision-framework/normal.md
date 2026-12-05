# build-vs-buy-decision-framework

Status: proposed analysis of synthetic local evidence.

ADR proposal: separate curriculum/pedagogical rules (potential differentiator, retain control) from generic job scheduling and email plumbing. This decision framework fits the sponsor's technology proposal, but no named product or supplier can be selected from the evidence.

Use a proposed 24-month comparison horizon, subject to sponsor agreement. Build TCO = design + implementation + hardening + maintenance + on-call + opportunity cost. Buy TCO = subscriptions at expected usage + integration + gap work + support + exit migration/egress. Both totals are unknown; there are no prices, traffic forecasts, labor rates or provider terms. Flat infrastructure cost is a constraint claim, not a demonstrated feasible outcome.

| Proposed criterion | Weight | Build within application | Existing/managed capability |
|---|---:|---|---|
| Full-horizon TCO | 25% | Unknown | Unknown |
| Delivery time | 20% | Unknown; four developers | Unknown integration/contract lead time |
| Domain fit/control | 20% | Potentially stronger rules control | Custom validation gaps unknown |
| Security/privacy | 15% | Team must maintain controls | Terms and enforcement unknown |
| Reversibility | 10% | Owned code; maintenance persists | Export/portability unknown |
| Operational capability | 10% | On-call ownership unassigned | Still needs integration ownership |

Weights are provisional and intentionally precede scoring. Do not assign numerical scores or total a winner without evidence. Recommendation: defer procurement and compare a minimal durable-job increment against available supported capabilities. A JMS dependency does not establish a deployed service. Avoid rebuilding email delivery infrastructure or buying away domain rules solely to meet a deadline.

Propose a bounded local design spike and, only after separate authorization, a vendor pilot covering idempotency, privacy, retries and export. Long-term application and vendor-relationship owners must be nominated; none is assigned here. Revisit when verified volume, contract terms, compliance requirements or ongoing support burden change. Referenced radar/ADR/lock-in skills are not installed locally; this self-contained record replaces those dependencies. No purchase, trial, tests or approval occurred.

Confidence: Medium; incomplete source/configuration and no production evidence.
