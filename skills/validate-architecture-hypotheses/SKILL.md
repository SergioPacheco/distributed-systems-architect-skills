---
name: validate-architecture-hypotheses
description: Design and interpret falsifiable architecture experiments before costly commitments. Use for uncertain
  capacity, provider behavior, failure recovery, migration feasibility, performance claims, or proof-of-concept
  planning and result review.
---

## Collection usage contract

Read [the local usage contract](references/usage-contract.md) before applying this skill in this collection. It governs workflow integration: proportional effort, task-authorized actions, missing evidence/dependencies, and honest output status. Treat upstream numeric shortcuts and review scores as heuristics, not universal requirements or independent approval authority.

# Validate Architecture Hypotheses

## Inputs and boundaries

Use the decision under consideration, assumptions, risk register, available environment, workload and evidence. A plan is not an executed experiment. Do not run costly, production-mutating, externally communicating or destructive experiments without applicable authorization. If no execution tools are available, deliver a plan and mark results not executed.

## Procedure

1. Identify the assumption most likely to invalidate the proposed decision. State a falsifiable hypothesis and why it matters. Separate technical feasibility, operability, business usefulness and economic viability.
2. Define baseline/comparator, representative workload, environment, data, fault model and controlled variables. Explain how the experiment differs from production and which conclusions it cannot support.
3. Predefine pass/fail/inconclusive criteria and measurement method. If targets or evidence are missing, propose criteria and request the necessary agreement; do not fabricate an accepted threshold or use a universal sample size.
4. Design the smallest experiment that can answer the question. Include instrumentation, reproducible steps, repeated observations where justified, cleanup, cost cap, stop conditions, and required access/approval. Prefer safe fixture or isolated environments.
5. Make the evidence plan explicit: commands/configuration/revisions, raw measurements, start/end boundaries, sample counts, errors and failures. Avoid recording secrets or private prompt/data content in shared results.
6. Execute only if tools, environment and authorization permit. Otherwise label each result `not executed`. Distinguish a deterministic local simulation from a real provider or deployment test. A mocked success response does not establish provider capacity or network reliability.
7. Interpret actual evidence against the predefined criteria. Consider confounders, missing samples, variance, observation bias and counterevidence. Report pass, fail or inconclusive with bounded confidence. Do not claim that absence of failure proves reliability.
8. State the consequence for the architecture decision: keep provisional, reject, refine, or gather additional evidence. Link results to the assumption and ADR; do not silently change the criteria after seeing results.

## Required output

Use [the experiment record](references/output-template.md). Deliver hypothesis, comparator, protocol, criteria, evidence, result/status, limitations and decision consequence. When no run occurred, give a useful protocol with a `not executed` result and no pass claim.

## Completion checks

- Could the evidence falsify the hypothesis?
- Were criteria specified before interpreting results?
- Are execution claims backed by actual artifacts and environment details?
- Is the conclusion limited to what was tested?
- Does the result affect a named decision rather than merely demonstrate a technology?

## Counterexample

A fake provider returning in 20 ms proves only behavior against that fake. It does not show that an external model meets a production latency target. An experiment with no baseline cannot justify a framework migration as the cause of an observed improvement.

## Circumstances, trade-offs and POC

Before recommending a stack, boundary or mechanism, use [the context and trade-off procedure](references/context-and-tradeoffs.md). Produce a conditional recommendation grounded in project type, actual stack and team build/operation evidence. Connect any POC to a decision-changing uncertainty; keep planned and executed results distinct. For a narrow question, deliver only the relevant parts.

## Executable local example

Run `python3 scripts/rate_limit_poc.py --output /path/to/new-result.json` from this skill folder to compare three admission algorithms on deterministic synthetic timestamp traces. The parent output directory must exist and the file must be new. Use this only to explore an admission-policy question; it does not benchmark application capacity or establish distributed correctness. Record this scope with any cited result.
