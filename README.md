# Distributed Systems Architect Skills

A curated collection of 65 skills (60 upstream imports and 5 original workflows) for evidence-based architecture decisions, distributed systems, and engineering review. All repository documentation is in English. Imported skill folders are preserved without content modifications, including their supporting resources.

## Purpose and the architect's responsibility

The goal is to turn a business problem into an agreed, implementable decision and verify that the delivered system meets the intended outcomes. This collection does not cover every architect responsibility or replace stakeholder judgment.

- [The architect's role and final objective](docs/ARCHITECT-ROLE.md)
- [The ten-step architecture workflow and skill mapping](docs/ARCHITECT-WORKFLOW.md)
- [Coverage, limitations, and gaps](docs/COVERAGE-AND-GAPS.md)
- [Architecture case template](templates/ARCHITECTURE-CASE.md)

## Implementation status

The plan has started ([delivery status](docs/IMPLEMENTATION-STATUS.md)): [initial audit](docs/INITIAL-AUDIT.md), [capability baseline](docs/CAPABILITY-BASELINE.md), and machine-readable [capabilities](catalog/capabilities.json) / [skills](catalog/skills.json). There are 60 imported skills and 5 original core-discovery workflows. All capabilities remain partial. The original workflows have preliminary fictional exercises; broader behavioral evaluation and Kiro tests remain pending. Run `python3 scripts/validate_catalog.py` and `python3 -m unittest discover -s tests -v` after installing the development requirements.

## Roadmap

See the [full-lifecycle coverage and delivery plan](docs/FULL-COVERAGE-PLAN.md): capability map, copy/adapt/create criteria, delivery waves, Kiro integration, evaluation, and release gates. This is a plan, not completed coverage.

## Core discovery

Use the [five original discovery workflows](docs/CORE-DISCOVERY.md) to frame the problem, align stakeholders, investigate the current system, elicit quality scenarios, and plan falsifiable experiments before comparing designs.

## Start here

1. Use the core-discovery workflows to establish the problem, stakeholders, current system and proposed quality scenarios.
2. Use `nfr-to-architecture-mapping` to define measurable quality requirements.
3. Use `architecture-decision-framework` to compare options and consequences.
4. Use domain mapping and C4 skills to describe boundaries and interactions.
5. Load only relevant messaging, data, security, AI, and production skills.
6. Record the decision with `architecture-decision-record-authoring`.
7. Use `architecture-review` to challenge assumptions and `verification-before-completion` to check evidence.

Read [the usage guide](docs/USAGE.md) and [the worked example](examples/ai-teaching-plan.md).

## Using this collection

Clone this repository and ask your agent to read the relevant `skills/<name>/SKILL.md` file. This is a source collection, not an installed plugin. Automatic discovery, invocation syntax, and supported metadata depend on the host agent. Importing these files does not install or activate them in ChatGPT, Kiro, Codex, or Claude Code.

Keep each selected skill folder intact when copying it into your agent's supported location. The Superpowers subset is reference material, not the complete upstream runtime: plugin hooks, commands, visual companion integration, and other skills are not included. References to omitted skills require consulting the upstream project; never invent their contents.

Do not load all skills at once. These are opinionated guides, not evidence that a system satisfies its requirements. Validate technical claims against current primary documentation and your actual system. In particular, fixed thresholds, decision shortcuts, and architecture scores are heuristics rather than universal rules.

## Catalog

| Skill | Source |
|---|---|
| [validate-architecture-hypotheses](skills/validate-architecture-hypotheses/SKILL.md) | Repository original (MIT) |
| [elicit-quality-scenarios](skills/elicit-quality-scenarios/SKILL.md) | Repository original (MIT) |
| [investigate-current-architecture](skills/investigate-current-architecture/SKILL.md) | Repository original (MIT) |
| [align-architecture-stakeholders](skills/align-architecture-stakeholders/SKILL.md) | Repository original (MIT) |
| [discover-architecture-problem](skills/discover-architecture-problem/SKILL.md) | Repository original (MIT) |
| [ai-system-architecture](skills/ai-system-architecture/SKILL.md) | imadnan4/architect-skills |
| [api-domain-architecture](skills/api-domain-architecture/SKILL.md) | imadnan4/architect-skills |
| [api-gateway-design](skills/api-gateway-design/SKILL.md) | anilamar/software-architecture-skills |
| [api-versioning-strategy](skills/api-versioning-strategy/SKILL.md) | anilamar/software-architecture-skills |
| [architecture-decision-framework](skills/architecture-decision-framework/SKILL.md) | imadnan4/architect-skills |
| [architecture-decision-record-authoring](skills/architecture-decision-record-authoring/SKILL.md) | anilamar/software-architecture-skills |
| [architecture-fitness-function-design](skills/architecture-fitness-function-design/SKILL.md) | anilamar/software-architecture-skills |
| [architecture-principles](skills/architecture-principles/SKILL.md) | imadnan4/architect-skills |
| [architecture-review](skills/architecture-review/SKILL.md) | imadnan4/architect-skills |
| [architecture-review-board-prep](skills/architecture-review-board-prep/SKILL.md) | anilamar/software-architecture-skills |
| [async-messaging-architecture](skills/async-messaging-architecture/SKILL.md) | anilamar/software-architecture-skills |
| [backward-compatibility-strategy](skills/backward-compatibility-strategy/SKILL.md) | anilamar/software-architecture-skills |
| [batch-processing-pipeline-design](skills/batch-processing-pipeline-design/SKILL.md) | anilamar/software-architecture-skills |
| [build-vs-buy-decision-framework](skills/build-vs-buy-decision-framework/SKILL.md) | anilamar/software-architecture-skills |
| [c4-model-diagramming](skills/c4-model-diagramming/SKILL.md) | anilamar/software-architecture-skills |
| [caching-layer-architecture](skills/caching-layer-architecture/SKILL.md) | anilamar/software-architecture-skills |
| [capacity-planning-and-scaling-model](skills/capacity-planning-and-scaling-model/SKILL.md) | anilamar/software-architecture-skills |
| [circuit-breaker-pattern-design](skills/circuit-breaker-pattern-design/SKILL.md) | anilamar/software-architecture-skills |
| [codebase-architecture](skills/codebase-architecture/SKILL.md) | imadnan4/architect-skills |
| [context-engineering](skills/context-engineering/SKILL.md) | imadnan4/architect-skills |
| [cost-aware-architecture-design](skills/cost-aware-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [cqrs-pattern-application](skills/cqrs-pattern-application/SKILL.md) | anilamar/software-architecture-skills |
| [data-consistency-model-selection](skills/data-consistency-model-selection/SKILL.md) | anilamar/software-architecture-skills |
| [data-lake-vs-warehouse-architecture-choice](skills/data-lake-vs-warehouse-architecture-choice/SKILL.md) | anilamar/software-architecture-skills |
| [database-intelligence](skills/database-intelligence/SKILL.md) | imadnan4/architect-skills |
| [database-per-service-design](skills/database-per-service-design/SKILL.md) | anilamar/software-architecture-skills |
| [disaster-recovery-architecture-planning](skills/disaster-recovery-architecture-planning/SKILL.md) | anilamar/software-architecture-skills |
| [domain-driven-design-context-mapping](skills/domain-driven-design-context-mapping/SKILL.md) | anilamar/software-architecture-skills |
| [event-driven-architecture-design](skills/event-driven-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [grpc-vs-rest-vs-graphql-decision](skills/grpc-vs-rest-vs-graphql-decision/SKILL.md) | anilamar/software-architecture-skills |
| [hexagonal-architecture-design](skills/hexagonal-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [high-availability-architecture-design](skills/high-availability-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [idempotency-design-for-apis](skills/idempotency-design-for-apis/SKILL.md) | anilamar/software-architecture-skills |
| [layered-architecture-design](skills/layered-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [legacy-integration-adapter-design](skills/legacy-integration-adapter-design/SKILL.md) | anilamar/software-architecture-skills |
| [microservices-decomposition](skills/microservices-decomposition/SKILL.md) | anilamar/software-architecture-skills |
| [monolith-to-microservices-migration-plan](skills/monolith-to-microservices-migration-plan/SKILL.md) | anilamar/software-architecture-skills |
| [multi-region-deployment-architecture](skills/multi-region-deployment-architecture/SKILL.md) | anilamar/software-architecture-skills |
| [multi-tenant-architecture-design](skills/multi-tenant-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [nfr-to-architecture-mapping](skills/nfr-to-architecture-mapping/SKILL.md) | anilamar/software-architecture-skills |
| [observability-architecture-design](skills/observability-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [plugin-and-extension-architecture](skills/plugin-and-extension-architecture/SKILL.md) | anilamar/software-architecture-skills |
| [production-engineering](skills/production-engineering/SKILL.md) | imadnan4/architect-skills |
| [rate-limiting-strategy-design](skills/rate-limiting-strategy-design/SKILL.md) | anilamar/software-architecture-skills |
| [receiving-code-review](skills/receiving-code-review/SKILL.md) | obra/superpowers |
| [saga-pattern-for-distributed-transactions](skills/saga-pattern-for-distributed-transactions/SKILL.md) | anilamar/software-architecture-skills |
| [scalability-distributed-systems](skills/scalability-distributed-systems/SKILL.md) | imadnan4/architect-skills |
| [security-architecture-review](skills/security-architecture-review/SKILL.md) | anilamar/software-architecture-skills |
| [security-by-design](skills/security-by-design/SKILL.md) | imadnan4/architect-skills |
| [sequence-diagram-authoring](skills/sequence-diagram-authoring/SKILL.md) | anilamar/software-architecture-skills |
| [serverless-architecture-fit-assessment](skills/serverless-architecture-fit-assessment/SKILL.md) | anilamar/software-architecture-skills |
| [service-mesh-evaluation](skills/service-mesh-evaluation/SKILL.md) | anilamar/software-architecture-skills |
| [strangler-fig-migration-pattern](skills/strangler-fig-migration-pattern/SKILL.md) | anilamar/software-architecture-skills |
| [system-context-diagram-authoring](skills/system-context-diagram-authoring/SKILL.md) | anilamar/software-architecture-skills |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | obra/superpowers |
| [technology-radar-evaluation](skills/technology-radar-evaluation/SKILL.md) | anilamar/software-architecture-skills |
| [test-driven-development](skills/test-driven-development/SKILL.md) | obra/superpowers |
| [vendor-lock-in-risk-assessment](skills/vendor-lock-in-risk-assessment/SKILL.md) | anilamar/software-architecture-skills |
| [verification-before-completion](skills/verification-before-completion/SKILL.md) | obra/superpowers |
| [zero-downtime-deployment-architecture](skills/zero-downtime-deployment-architecture/SKILL.md) | anilamar/software-architecture-skills |

## Provenance and licensing

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), [licenses/](licenses/), and [UPSTREAM.json](UPSTREAM.json) for exact source commits and file hashes. Each imported skill remains subject to its upstream MIT license. This repository does not replace those licenses with a blanket license. Original skills and curation documentation are licensed under [LICENSE](LICENSE). Original file revisions and hashes are tracked separately in [catalog/originals.json](catalog/originals.json).

The `eralmansouri/skills` project was considered but not copied because no explicit license was found in the inspected checkout. It is listed only as a reference in the notices.

No behavioral certification, production validation, or cross-agent compatibility guarantee is claimed.
