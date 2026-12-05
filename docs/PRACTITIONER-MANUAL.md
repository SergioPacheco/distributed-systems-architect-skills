# 🧭 Practitioner manual

Choose a project route, assess the stack and team, compare options, and test the uncertainty that could change the decision.

[🌱 New](#new-projects) · [🛠️ Legacy](#legacy-projects) · [🔌 Integration](#integrations) · [👥 Stack & team](#stack-and-team) · [⚖️ Decisions & POCs](#trade-offs-and-pocs) · [🚀 Use the tools](#use-the-tools)

![Project routes: new, legacy and integration share a decision process](images/project-routes.svg)

## Start here

Copy [the intake](templates/project-intake.md). Record the problem, intended outcome, constraints, decision owner and evidence sources. Mark proposals and unknowns explicitly.

Use `discover-architecture-problem` and `elicit-quality-scenarios`. Add `align-architecture-stakeholders` when priorities or authority differ. Load only relevant skills.

A project can follow several routes: a new portal using legacy billing needs all three.

<a id="new-projects"></a>
## 🌱 New projects

| Do | Use | Produce |
|---|---|---|
| Define the outcome and constraints | discover-architecture-problem, elicit-quality-scenarios | Problem brief and acceptance criteria |
| Establish scope and ownership | map-business-capabilities, domain-driven-design-context-mapping, c4-model-diagramming | Context and domain boundaries |
| Assess delivery options | architecture-decision-framework, assess-boundary-and-team-alignment | Stack/team assessment and alternatives |
| Resolve a decisive uncertainty | validate-architecture-hypotheses | POC evidence or a reason no experiment is needed |
| Prepare delivery | conduct-architecture-threat-model, design-deployment-and-connectivity, guide-architecture-implementation | Contracts, security, rollout and recovery plan |
| Review results | review-architecture-outcomes | Actual outcomes and follow-up decisions |

**Example:** a small Java/PostgreSQL team needs an approval workflow. Compare a module in the existing deployment with a separate worker before introducing a broker. A new component needs a requirement, evidence and an operating owner.

<a id="legacy-projects"></a>
## 🛠️ Legacy projects

| Do | Use | Produce |
|---|---|---|
| Trace actual behavior | investigate-current-architecture, codebase-architecture, sequence-diagram-authoring | Current flow and contradictions |
| Measure the baseline | systematic-debugging, capacity-planning-and-scaling-model | Bottlenecks and performance evidence |
| Compare retain, upgrade and replace | architecture-decision-framework, strangler-fig-migration-pattern | Incremental options and reversal limits |
| Protect data and consumers | plan-data-migration-and-reconciliation, evolve-api-and-event-contracts | Compatibility, backfill, reconciliation and cutover plan |
| Verify the change | verify-java-architecture-rules, verification-before-completion | Target-build tests and preserved invariants |

**Example:** a JSF/JPA request waits mainly on a model provider. A framework replacement may address maintenance, but it does not establish reduced provider delay. Profile first; compare execution changes separately from framework migration.

Check code, configuration, deployed versions and telemetry. During migration, test concurrent writes, old/new readers, interrupted backfill and rollback limits. Routing rollback does not undo incompatible persisted data.

<a id="integrations"></a>
## 🔌 Integrations

| Investigate | Use | Produce |
|---|---|---|
| Data authority and responsibility | coordinate-cross-system-solution, assess-boundary-and-team-alignment | Owners, boundaries and escalation |
| Interface evolution | api-versioning-strategy, evolve-api-and-event-contracts | Versioned contracts and compatibility rules |
| Timeouts and repeated effects | idempotency-design-for-apis, design-reliable-event-publication, design-worker-recovery | Failure and recovery matrix |
| Ordering and freshness | data-consistency-model-selection, assess-event-ordering-and-replay | Consistency and replay policy |
| Trust and operations | conduct-architecture-threat-model, assess-data-exposure, observability-architecture-design | Access rules, redacted correlation and alerts |

Confirm identity/tenant authorization, quotas, payload limits, credential rotation and remote status lookup. Distinguish acceptance from completion.

**Example:** a provider finishes work before the caller times out. A local unique row does not make the remote effect atomic. Establish provider idempotency, lookup or reconciliation before retrying. Keep unconfirmed guarantees unknown.

<a id="stack-and-team"></a>
## 👥 Stack and team

Compare each current/candidate component using [the intake matrix](templates/project-intake.md).

| Area | Evidence to collect | Decision it informs |
|---|---|---|
| Runtime/framework | Exact versions, deployed configuration, official support and compatibility | Retain, upgrade, isolate or replace |
| Database | Transaction boundaries, read path, growth, indexes and restore results | Consistency, capacity and migration |
| Messaging/APIs | Actual deployment, acknowledgment, retry, retention, quota and version behavior | Delivery and recovery contract |
| Hosting/security | Resource limits, identity, authorization, privacy and vendor terms | Feasibility and hard constraints |
| Economics | Hosting, licenses, calls, egress, labor, training and coexistence | Cost scenarios and operating burden |

A declared dependency is not proof of deployment. Verify version-specific support from official documentation before implementation.

Assess people through tasks, with statuses **demonstrated / assisted / untested / unavailable**:

| Capability | Useful evidence | If missing |
|---|---|---|
| Build and test | Reviewed feature and contract tests | Pairing or a small learning slice |
| Deploy and diagnose | A second person deploys and diagnoses a seeded fault | Runbook exercise and broader ownership |
| Restore data | Timed restore and consistency check | Restore POC before reliance |
| Sustain support | Primary/backup coverage and platform/vendor agreement | Transfer plan, priced support or another option |

Record knowledge concentration, support hours and learning effort. Familiarity reduces some uncertainty; it does not prove suitability. A necessary new technology needs an enablement plan, not an automatic rejection or a competence score.

<a id="trade-offs-and-pocs"></a>
## ⚖️ Trade-offs and POCs

![Decision loop with a branch for uncertain evidence and feedback from outcomes](images/decision-loop.svg)

Use `facilitate-architecture-decision` with [the decision/POC template](templates/decision-and-poc.md).

1. Apply agreed hard constraints before preference scores.
2. Compare the viable baseline, minimal change and relevant alternatives.
3. For each option, connect its mechanism to benefit, downside, evidence, learning/operation cost and reversal conditions.
4. Identify the uncertainty most likely to change the choice.
5. Use existing evidence, calculation or a POC to answer it.
6. Record the recommendation, rejected options, owner and review trigger.

Unknown cost is not zero. Any weights need agreement and sensitivity checks; a score cannot override a mandatory constraint.

| Slow-generation option | Fits when | Cost or risk to accept |
|---|---|---|
| Synchronous request | Duration fits user/request limits | Waiting resources and ambiguous disconnects |
| Persistent database job | Durable acceptance is needed and the tested database has headroom | Claiming, retries, cleanup and monitoring |
| Broker-backed work | Routing/decoupling benefits justify it | Broker operations, redelivery and contract evolution |

Measure acceptance, queue waiting and completion separately. More consumers can exhaust provider quota; fast admission can hide an unstable backlog.

### 🧪 Build a decision-changing POC

Use `validate-architecture-hypotheses`. Define the question and acceptance criteria **before execution**.

| Record | Include |
|---|---|
| Hypothesis | Decision, uncertainty and result that would change the choice |
| Protocol | Comparator, environment/revisions, workload, units, controls and reproducible steps |
| Adverse conditions | Relevant concurrency, crash, timeout, replay or migration failures |
| Boundaries | Time/cost cap, stop conditions, access and cleanup |
| Evidence | Commands, raw results, sample counts, errors and deviations |
| Interpretation | Pass/fail/inconclusive, limitations and decision consequence |

For team readiness, rehearse deployment, diagnosis or restore. A simulated provider proves only simulated behavior. A passing POC supports the tested conditions; production checks remain separate.

Try the deterministic local example:

```bash
python3 scripts/rate_limit_poc.py --output /tmp/architecture-rate-limit-run.json
```

Use a new output file. See [the results and interpretation](../examples/decision-lab/README.md): three algorithms, four timestamp traces, no throughput or provider claim.

<a id="use-the-tools"></a>
## 🚀 Use the tools

Follow [the quick start](USAGE.md) to search and prepare a task. For selective copying, sandbox runs and checks, use [the tooling guide](SANDBOX-AND-USABILITY.md).

Carry the same intake and previous artifacts across stages. For consequential work, deliver the problem/quality brief, current/proposed design, stack/team assessment, alternatives, relevant POC evidence, ADR and delivery/operation plan. Narrow tasks need only the relevant subset.

**Completion:** check technical evidence, record decisions with responsible roles and track actual outcomes. Artifact scripts check structure; Kiro activation and production readiness remain unverified. [Current evidence](IMPLEMENTATION-STATUS.md).
