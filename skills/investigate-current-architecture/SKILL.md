---
name: investigate-current-architecture
description: Reconstruct an existing system from code, configuration, deployment information, runtime observations
  and ownership evidence. Use before modernization, migration, architecture reviews, or diagnosing an unclear cross-component
  flow.
---

## Collection usage contract

Read [the local usage contract](references/usage-contract.md) before applying this skill in this collection. It governs workflow integration: proportional effort, task-authorized actions, missing evidence/dependencies, and honest output status. Treat upstream numeric shortcuts and review scores as heuristics, not universal requirements or independent approval authority.

# Investigate Current Architecture

## Inputs and boundaries

Use only authorized repository files, documents and tool observations. Record commit/version, environment, observation time and access gaps. Do not claim to have inspected unavailable code, logs, infrastructure or production. This is current-state discovery; keep target design recommendations separate.

## Procedure

1. Define the system boundary and one representative user journey. List available artifacts and missing sources. Treat architecture documents as claims to reconcile with implementation rather than guaranteed current truth.
2. Trace the entry point through business logic, persistence and integrations. Record file/symbol or configuration references. Identify execution boundaries, data ownership, external calls and components responsible for the flow.
3. Separate static evidence from runtime behavior. A broker dependency in a build file does not prove a running queue or delivery guarantee. A framework annotation does not alone establish the actual transaction boundary; inspect invocation, configuration and transaction behavior where available.
4. Build a current-state context/component view and interaction sequence only to the granularity supported by evidence. Mark inferred connections, unknown topology and unobserved timing. Include deployment and operational owners when known.
5. Inspect critical failure and concurrency paths: transaction start/end, external side effects, timeouts, retries, deduplication, recovery, authorization and telemetry. Mark each claim observed, inferred or unverified. Do not infer safety from an absence of error logs.
6. Gather representative metrics only when authorized and available. Record sample/window/workload/environment; do not generalize a single trace to all traffic. Prefer read-only investigation; propose instrumentation separately if needed.
7. Reconcile contradictions among documents, code and runtime. Explain the scope of each observation and preserve unresolved discrepancies. Distinguish a confirmed implementation fact from a suspected root cause.
8. Produce an uncertainty-driven investigation plan and hand off to diagnosis or target design. Do not make a migration recommendation solely because the current system contains an older framework.

## Required output

Use [the current-state report](references/output-template.md). Include evidence inventory, flow trace, supported diagrams, transaction/data/side-effect table, ownership, gaps and next measurements. Readiness is `partial discovery` or `sufficient for the stated decision`, with justification and limitations.

## Completion checks

- Can every drawn dependency be traced to evidence or an explicit inference?
- Are unavailable production data and unverified guarantees clearly identified?
- Are facts about source code distinguished from deployed behavior?
- Are change recommendations separate from the current-state model?

## Counterexample

If supplied code sends email before the database transaction commits, do not move the email after commit in the current-state drawing. Describe the actual order and flag the partial-failure risk. If no runtime evidence is supplied, produce a static model and a verification plan rather than fictitious timings.

## Circumstances, trade-offs and POC

Before recommending a stack, boundary or mechanism, use [the context and trade-off procedure](references/context-and-tradeoffs.md). Produce a conditional recommendation grounded in project type, actual stack and team build/operation evidence. Connect any POC to a decision-changing uncertainty; keep planned and executed results distinct. For a narrow question, deliver only the relevant parts.
