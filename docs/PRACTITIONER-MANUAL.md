# Architecture skills practitioner manual

## Contents

1. Start and classify the work
2. New projects
3. Legacy projects
4. Integration projects
5. Stack and team assessment
6. Trade-offs and conditional decisions
7. POC planning and interpretation
8. Installation and daily use
9. Deliverables and completion

## 1. Start and classify the work

Use this collection to turn a business problem into a justified decision, implementation guidance and evidence of outcomes. It does not replace accountable people or specialist review. Load a few task-relevant skills, not all 87.

Copy [the project intake](templates/project-intake.md) and complete what evidence supports. Unknown inputs remain unknown. Begin with a short problem statement: who is affected, what must improve, how improvement will be assessed, and constraints on money, time, data and operations.

Classify each affected boundary; these routes are composable, not mutually exclusive:

| Circumstance | Start here | Avoid |
|---|---|---|
| New product or capability | Outcome, domain and minimal deployable slice | A speculative platform for future scale |
| Existing system change | Actual flow, data, dependencies and baseline | Assuming old documentation describes production |
| Systems integration | Owners, contracts, authority and failure boundaries | Assuming a successful HTTP response means business completion |
| New UI on legacy services | New-project route for UI; legacy/integration routes for shared boundaries | Treating the whole estate as greenfield |

Start with `discover-architecture-problem` and `elicit-quality-scenarios`. Use `align-architecture-stakeholders` when objectives or decision rights differ. If information is missing, deliver provisional work and the highest-value questions instead of inventing requirements.

## 2. New projects

| Step | Select skills as needed | Expected artifact and decision |
|---|---|---|
| Understand business and constraints | discover-architecture-problem, elicit-quality-scenarios | Problem brief, invariants, proposed/accepted quality criteria |
| Model scope and ownership | map-business-capabilities, domain-driven-design-context-mapping, c4-model-diagramming | Context and domain boundaries; a module is not automatically a service |
| Assess stack and delivery capacity | architecture-decision-framework, assess-boundary-and-team-alignment | Component/version inventory, team evidence and viable baseline |
| Compare designs | facilitate-architecture-decision, cost-aware-architecture-design | Alternative matrix and conditional recommendation |
| Resolve decisive uncertainty | validate-architecture-hypotheses | Bounded POC plan/results, or explanation why existing evidence suffices |
| Prepare implementation | conduct-architecture-threat-model, design-deployment-and-connectivity, guide-architecture-implementation | Contracts, security/failure design and thin release plan |
| Follow outcomes | review-architecture-outcomes, maintain-architecture-knowledge | Measured results, ownership and revision triggers |

Example: a four-person Java team already operates PostgreSQL and an application server. A new approval workflow does not itself justify another runtime or broker. Compare a module in the existing deployment, a database-backed job and a separate worker against durability, latency and isolation needs. The team's familiarity reduces some delivery uncertainty; it does not prove capacity or security. A hard runtime-isolation requirement could favor another boundary even for this team.

First slice: one authorized request, durable state, findable status, bounded processing and diagnosable failure. Add components when a named requirement or measured limit requires them.

## 3. Legacy projects

| Step | Select skills as needed | Expected artifact and decision |
|---|---|---|
| Discover actual behavior | investigate-current-architecture, codebase-architecture, sequence-diagram-authoring | Source/runtime/deployment evidence and contradictions |
| Establish baseline | systematic-debugging, capacity-planning-and-scaling-model | Representative timings, failure rate and constraint hypotheses |
| Identify risky boundaries | assess-boundary-and-team-alignment, architecture-decision-framework | Retain/upgrade/replace choices by component |
| Compare incremental change and replacement | facilitate-architecture-decision, strangler-fig-migration-pattern | Migration stages, coexistence cost and reversal conditions |
| Protect data and contracts | plan-data-migration-and-reconciliation, evolve-api-and-event-contracts | Compatibility matrix, backfill, reconciliation and cutover criteria |
| Check implementation | verify-java-architecture-rules, verification-before-completion | Target-build evidence and preserved invariants; templates alone are insufficient |

Read build manifests, server configuration, schema/migrations, deployment configuration and a representative flow. A dependency in Maven is not proof of an active broker. Record unknown transaction boundaries and production differences. Baseline before proposing a performance-driven framework replacement.

Example: a JSF/JPA/PostgreSQL flow waits mostly on a model provider. A proposed move to another Java framework might improve maintainability, but it does not establish a reduction in provider waiting. Compare profiling/query reduction, durable background processing and framework migration as separate decisions. Preserve authorization and business rules while changing execution boundaries.

A migration POC must exercise concurrent writes, old/new readers, interrupted backfill, reconciliation and rollback limits. Routing rollback does not undo incompatible persisted data. If no useful baseline can be collected, lower confidence and avoid presenting predicted benefits as measurements.

## 4. Integration projects

Use this route for internal services, external vendors, identity providers, brokers and cross-organization flows, regardless of the age of the application.

| Investigation | Select skills | Artifact |
|---|---|---|
| Business ownership and authoritative data | coordinate-cross-system-solution, assess-boundary-and-team-alignment | Responsibility/boundary map, escalation and unresolved owners |
| Interface and evolution | api-versioning-strategy, evolve-api-and-event-contracts | Versioned contract, error meanings, compatibility and deprecation plan |
| Duplicate or ambiguous effects | idempotency-design-for-apis, design-reliable-event-publication, design-worker-recovery | Atomic boundaries, request identity, retries, reconciliation and recovery matrix |
| Data ordering and consistency | data-consistency-model-selection, assess-event-ordering-and-replay | Ordering scope, freshness policy and replay/retention rules |
| Security and operations | conduct-architecture-threat-model, assess-data-exposure, observability-architecture-design | Trust boundaries, tenant authorization, redacted correlation and alerts |
| Acceptance and recovery | validate-architecture-hypotheses, design-deployment-and-connectivity | Contract/fault tests, rollout and fallback procedure |

Ask: who owns each field, which system decides final state, what does timeout mean, can the provider query an operation, and which actions are reversible? Specify quotas, credential rotation, webhook authentication, tenant isolation, payload limits, ordering and version behavior. Keep unconfirmed vendor guarantees unknown.

Example: a payment or model provider may complete an operation before the caller times out. A local unique row can protect a local outcome while the remote effect remains unknown. Compare provider idempotency/query, asynchronous callback and manual reconciliation where supported. Do not retry blindly or claim a database rollback undoes a remote action.

A sandbox contract test does not establish live provider capacity or billing behavior. Record which provider/version/environment was actually exercised and what remains a contract claim.

## 5. Stack and team assessment

Analyze the current and candidate stacks component by component. Use [the intake template](templates/project-intake.md); obtain evidence before assigning a verdict.

| Dimension | Evidence to gather | Decision consequence |
|---|---|---|
| Runtime and frameworks | Exact JDK/framework/container versions, support policy, build/deployed differences | Retain, supported upgrade, isolate or replace; verify exact compatibility |
| Data | Transactions, isolation/read path, growth, indexes, restore evidence | Consistency boundary and migration/backup needs |
| Messaging | Broker/version, acknowledgment mode, redelivery, retention and consumer behavior | Recovery contract and deduplication scope |
| Deployment | Hosting limits, deploy/rollback steps, secrets, certificates, connection pools | Practical feasibility and release cost |
| Security/privacy | Data classification, identity, authorization, tenant boundaries, vendor terms | Hard constraints and specialist review requirements |
| Operations | SLOs, telemetry, restore/runbook exercises, support coverage | Readiness gaps and ownership cost |
| Economics | License, hosting, provider calls, egress, storage, labor, migration and training | Scenario ranges and recurring cost; unknown prices stay unknown |

Do not infer production state from a repository alone. Do not name a version as supported from memory; consult official documentation for the deployed/candidate version before implementation. This manual does not certify any named stack.

### Assess readiness using tasks, not titles

For each candidate, record evidence separately for implementation, automated testing, deployment, incident diagnosis, data restoration and secure configuration. Use the statuses demonstrated / assisted / untested / unavailable, with the supporting artifact. These are readiness observations, not employee rankings.

| Question | Useful evidence | Response to a gap |
|---|---|---|
| Can the team build and change it? | Reviewed feature and contract tests | Pairing, timeboxed learning slice, narrower design |
| Can someone else operate it? | A second person deploys and diagnoses a seeded fault | Runbook exercise and broader ownership |
| Can we recover data? | Timed restore and consistency check | Restore POC before depending on the design |
| Is knowledge concentrated? | Named primary/backup roles and actual coverage | Transfer plan; do not assume everyone is on call |
| Is help sustainable? | Platform/vendor support agreement and boundaries | Price support or revisit technology choice |

Familiarity is evidence of reduced learning risk, not proof the old stack is suitable. A necessary capability may justify a new technology with a realistic enablement plan. A fashionable tool without an operator is a liability. Include learning, transition, dual-running and maintenance effort in comparisons; avoid invented delivery dates or automatic competence scores.

## 6. Trade-offs and conditional decisions

Use [the decision and experiment template](templates/decision-and-poc.md) with `facilitate-architecture-decision`. Apply hard constraints before preference scores. A hard constraint must have a source and an agreement status; a sponsor wish can be disputed or infeasible.

For each option show the causal chain: circumstance -> mechanism -> expected benefit -> downside -> evidence/unknown -> review trigger. Include a baseline and minimal change when viable. Missing information is not a zero cost or a favorable score. If using weights, record who agreed them and test how plausible weight changes affect the choice.

| Option for slow generation | Useful when | Consequence to accept | What could change the choice |
|---|---|---|---|
| Synchronous request | Duration fits agreed request/user limits and ambiguity is controlled | Caller waits; disconnect/timeout needs explicit semantics | Measured tails or resource retention violate the limits |
| Persistent job in existing database | Durable acceptance is needed and the tested database has headroom | Worker claiming, retries, cleanup and monitoring become responsibilities | Measured contention or integration topology makes another mechanism preferable |
| Broker-backed processing | Durable decoupling/routing is needed and operations are supportable | Broker operation, redelivery, versioned events and recovery work | Benefit is absent, budget changes or ownership becomes unsustainable |

These are conditional alternatives, not universal winners. More workers may exhaust provider quota; a new runtime may not change provider delay. Separate acceptance latency, queue waiting, processing time and completion latency. Faster admission can hide an unstable backlog.

## 7. POC planning and interpretation

Use `validate-architecture-hypotheses`. Run a POC when uncertainty could change a consequential decision; use existing evidence or a small calculation when sufficient. A demonstration, benchmark, fault test and operation rehearsal answer different questions.

Before execution record hypothesis, comparator, workload, environment/revisions, measurement units, accepted/proposed criteria, uncertainty, time/cost limits, stop conditions and cleanup. Test the smallest useful slice. Retain raw data and distinguish offered, admitted and completed work.

| Question | Small useful experiment | Conclusion limit |
|---|---|---|
| Does the algorithm meet burst policy? | Replay the same timestamps through candidate limiters | Algorithm behavior only; no distributed contention or network evidence |
| Can the job survive process death? | Kill at durable-state boundaries and restart | Only the tested persistence/recovery implementation |
| Is another stack operable by this team? | Have primary and backup roles deploy, diagnose and restore a thin slice | Learning effort observed in this exercise, not a universal productivity claim |
| Can we migrate without data drift? | Concurrent update/backfill, interruption and invariant reconciliation | Only the tested schemas, volume and concurrency envelope |

Execute the local algorithm POC from the repository root:

```bash
python3 scripts/rate_limit_poc.py --output /tmp/architecture-rate-limit-run.json
```

The output path must be new. This deterministic, single-process simulation uses synthetic timestamps. It compares fixed-window, sliding-log and token-bucket admission with the same illustrative limit. It does not contact a provider, measure throughput or prove production readiness. See [the worked interpretation](../examples/decision-lab/README.md).

A pass supports only the stated criterion and conditions. A fail rejects that tested configuration, not every implementation of the technology. An inconclusive result must say what further evidence is needed. Changing acceptance criteria after observing results requires a newly recorded experiment. Record the decision consequence and remaining readiness checks.

## 8. Installation and daily use

Run commands from this repository's root. Search is a navigation aid, not a decision engine:

```bash
python3 scripts/skillkit.py search "architecture decision"
python3 scripts/skillkit.py show validate-architecture-hypotheses
python3 scripts/skillkit.py prepare validate-architecture-hypotheses --context ./project-context.md --output /tmp/my-architecture-task
```

Create `project-context.md` from the intake first. `prepare` copies one complete skill folder and the supplied context to a new task directory; it does not invoke an agent. For decisions requiring several skills, select them explicitly and pass the shared intake plus prior artifacts to each stage.

Copy only the required folders to an explicit project-local target:

```bash
python3 scripts/skillkit.py install --target /path/to/project/.kiro/skills --skills discover-architecture-problem elicit-quality-scenarios facilitate-architecture-decision validate-architecture-hypotheses
# Inspect the dry-run, then repeat with --apply if the selection and target are correct.
```

Existing folders cause refusal; do not delete local customizations to bypass it. This copies folders and preserves resources/licenses; it does not configure agents/MCP/permissions or prove that a Kiro version discovers or activates them. Kiro activation remains untested. Use explicit skill-file instructions with the host's supported mechanism; record actual host/version and activation evidence before claiming integration works. For details see [the tooling guide](SANDBOX-AND-USABILITY.md).

Example task prompt:

> Use the supplied project intake and the selected local skill folders. Classify each affected boundary as new, legacy or integration. Identify stack/version evidence and team build/operate/restore readiness. Compare viable options against hard constraints, evidence and unknowns. Produce a conditional recommendation and a decision-linked POC only where uncertainty warrants it. State unexecuted tests, rejected options and review triggers. Do not implement or contact external systems during this analysis.

## 9. Deliverables and completion

For consequential work deliver a problem brief, current/proposed context, quality criteria, stack/team assessment, alternative comparison, appropriate POC evidence, ADR and implementation/operation handoff. For narrow work, deliver only the relevant subset and explain remaining uncertainty.

Artifact scripts verify fields and local references. Filled tables do not establish technical correctness, authenticated evidence or approval. A reviewer must challenge the invariants and trade-offs, inspect raw evidence, and check readiness with responsible roles.

Record unresolved owners as unresolved. Track outcomes after delivery; revisit on changed load, provider guarantees, team support, security constraints, cost or observed failures. The collection helps structure decisions; it does not confer authority to approve or deploy.
