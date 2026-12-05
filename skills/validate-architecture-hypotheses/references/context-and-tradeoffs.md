# Context, trade-offs and decision evidence

## Establish circumstances

Classify the change as new, legacy, integration, or a combination. Record outcome, decision deadline, evidence revision and hard constraints. New code can still inherit identity, hosting, support and integration obligations. In legacy work, map actual behavior and data before replacing it. For integration work, identify both owners, contracts and the unknown-outcome boundary.

Inventory exact runtime/framework/database/broker versions from manifests, configuration and observed deployment; keep these evidence types separate. Check official version-specific support and compatibility documentation when implementation depends on it. Dependency presence does not prove deployment. Separate retain/upgrade/replace decisions by component; do not assume a framework migration fixes a provider bottleneck.

Record team experience separately for building, deploying, diagnosing incidents, restoring data and securing the candidate. Use concrete evidence (a restore rehearsal, delivered service, code exercise) rather than years or self-ratings alone. Record bus factor, support coverage, training time, external support and the first service the team could safely own. Do not infer inability from unfamiliarity; test a learning/operation plan.

## Compare alternatives

1. State required invariants and hard constraints with their source and agreement status. Reject a proven constraint violation before weighted comparison; unknown compliance means unresolved, not feasible.
2. Compare the baseline, a minimal change and other genuinely viable options; no arbitrary number is mandatory. Trace each benefit to a requirement. Include latency tails, throughput, durability, security, cost, migration, reversibility, team learning and on-call burden where material.
3. For each trade-off record: context -> mechanism -> expected benefit -> accepted downside -> evidence/uncertainty -> what would reverse the choice. Avoid labels such as "scalable" without workload and limit.
4. Identify cross-effects: replicas can create stale reads; more workers can exhaust database connections or provider quota; retries amplify load and may repeat external effects; caches create invalidation and authorization risks.
5. Keep missing estimates unknown. If stakeholders use weights, record who agreed them, check sensitivity and retain non-negotiable gates. A numerical score is not independent evidence or approval.
6. Recommend conditionally. State when the alternative becomes preferable, the exit cost, risk owner or unassigned role, review date/event and next falsifiable question.

## Use a POC when evidence can change a decision

Prioritize uncertainties by impact and lack of evidence; do not require a prototype for every choice. State one decision-linked hypothesis, baseline/comparator, representative workload, environment/revisions, measurement units and controls. Predefine pass/fail/inconclusive, cost/time cap, stop conditions and cleanup. If thresholds lack agreement, mark them proposed.

Include the relevant adverse condition: concurrent identical keys, crash at commit/publish boundaries, stale replicas, expired worker leases, schema compatibility or rollback during backfill. Measure resource saturation and error paths alongside speed. Test operational work (deploy, debug, restore) when team readiness is decisive. Record raw evidence, deviations and limitations. A simulated provider establishes only simulated behavior. A POC pass establishes feasibility in tested conditions, not production readiness.

## Compact output

- Circumstances, stack evidence and team readiness; unknowns.
- Hard constraints/invariants and acceptance criteria with sources.
- Alternatives: benefit, downside, evidence, uncertainty, learning/operation cost and reversal.
- Highest-value POC or reason none is needed; protocol and actual/not-executed status.
- Conditional decision, rejected options, dissent, accountable follow-up and review triggers.
