# Architecture workflow: from problem to verified outcome

This workflow is curation guidance, not a new executable skill. Select only the skills relevant to the current decision. Stages are iterative: new evidence may require revisiting earlier work. Scale artifact detail to risk; a small decision may fit in a short document.

| Step | Architect's action | Supporting skills | Required evidence or artifact | Exit question |
|---|---|---|---|---|
| 1. Understand the business problem | Identify affected users, harm, desired outcome, constraints, sponsors, and decision rights | architecture-principles; architecture-decision-framework | Problem statement; stakeholders; constraints; outcome measures | Do the affected people agree on the problem and intended result? |
| 2. Understand the current system | Trace an important user flow through applications, data, dependencies, and operational ownership | codebase-architecture; c4-model-diagramming; sequence-diagram-authoring; systematic-debugging | Current-state diagrams; source references; measurements; uncertainties | Can we explain who calls whom, where data travels, and where failure occurs? |
| 3. Define measurable requirements | Negotiate quality scenarios, workload, acceptance criteria, measurement method, and owners | nfr-to-architecture-mapping; capacity-planning-and-scaling-model | Requirements-to-verification table | Can each important target be checked under stated conditions? |
| 4. Establish boundaries | Separate domain rules, UI, persistence, integrations, and orchestration; define ownership | domain-driven-design-context-mapping; api-domain-architecture; codebase-architecture | Responsibility map; dependency rules; data ownership | Are boundaries justified by business and change needs? |
| 5. Compare and record options | Assess viable alternatives consistently, including operational burden and reversibility | architecture-decision-framework; architecture-decision-record-authoring; cost-aware-architecture-design | Options matrix; ADR; consequences; decision owner and status | Can we explain why this option fits and what we accept in return? |
| 6. Analyze distributed behavior | Describe timeouts, retries, duplicates, partial failure, ordering, concurrency, and recovery | async-messaging-architecture; data-consistency-model-selection; idempotency-design-for-apis; scalability-distributed-systems; circuit-breaker-pattern-design; saga-pattern-for-distributed-transactions when justified | Success sequence; failure matrix; recovery ownership | Is behavior explicit when components fail independently? |
| 7. Design data, contracts, and security | Define transactional boundaries, schemas, API/event contracts, access, retention, and evolution | database-intelligence; api-domain-architecture; security-by-design; security-architecture-review | Data model; contracts; threat analysis; access rules | Are consistency, compatibility, and protection requirements addressed? |
| 8. Validate risky assumptions | Form falsifiable questions and run representative experiments before committing broadly | architecture-review; capacity-planning-and-scaling-model; architecture-fitness-function-design; verification-before-completion | Experiment plan; actual results; limitations; conclusion | What evidence could invalidate the proposal, and have we tested it? |
| 9. Plan deployment and operations | Specify compatibility, rollout, rollback, migration, telemetry, cost, support, and recovery | production-engineering; observability-architecture-design; zero-downtime-deployment-architecture; disaster-recovery-architecture-planning; strangler-fig-migration-pattern when appropriate | Deployment and recovery runbooks; indicators; alert owners; cost estimate | Can the responsible team deploy, detect problems, and recover? |
| 10. Follow implementation and outcomes | Review changes, enforce useful rules, measure results, and revise decisions | architecture-fitness-function-design; receiving-code-review; verification-before-completion; architecture-review | Implementation checks; measurements; deviations; follow-up decisions | Does the actual system meet the agreed outcomes, and what remains unresolved? |

## Evidence discipline

Label statements as observed facts, assumptions, proposed targets, decisions, or open questions. Record where facts came from and when they were observed. Never convert a proposed target into a measured result. Do not fabricate stakeholder agreement or describe tests as passed unless they were executed.

For quality requirements, specify stimulus, environment/workload, expected response, numerical measure where appropriate, owner, and verification method. Not all requirements are numerical: access restrictions and dependency rules can be checked as properties.

## Cross-cutting work

Communication, stakeholder negotiation, security, cost, and operational readiness recur across every stage. Threat analysis should influence option selection, not wait for the end. Use a saga only if the workflow actually requires distributed coordination and its compensation semantics are defined. A queue, cache, or microservice needs its own justification.

## Practice with one case

For [AI teaching-plan generation](../examples/ai-teaching-plan.md), work through one case end to end:

1. Describe the teacher's problem and expected outcome.
2. Trace the existing request and data flow.
3. Agree measurable acceptance and completion criteria.
4. Compare synchronous execution, a durable database worker, and broker-backed execution.
5. Document data, failure behavior, contracts, and the ADR.
6. Build a limited experiment and test interruption/recovery.
7. Plan rollout, observability, and budget.
8. Present the decision, capture objections, and revisit it after results arrive.

## Final deliverable

Use the [architecture case template](../templates/ARCHITECTURE-CASE.md) as the case index. Link to evidence rather than copying all source material into one report. A successful case lets stakeholders understand the problem, implementers build the agreed behavior, operators support it, and reviewers verify the outcome.

## Construct the deliverables

Use the [artifact construction guide](ARTIFACT-CONSTRUCTION.md) to create the domain documents with standalone scripts, local schemas, evidence references, templates and examples. Team autonomy and architecture knowledge maintenance apply throughout the ten-step lifecycle.

## Context-dependent practice

Use the [practitioner manual](PRACTITIONER-MANUAL.md) for new, legacy and integration projects, stack/team assessment, conditional decisions and POC evidence.
