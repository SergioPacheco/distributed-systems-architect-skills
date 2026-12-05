# Distributed Systems Architect Skills

Start with the [practitioner manual](docs/PRACTITIONER-MANUAL.md): new, legacy and integration routes, stack/team readiness, trade-offs and decision-linked POCs.

A curated collection of 87 skills (60 source-based adaptations and 27 original workflows) for evidence-based architecture decisions, distributed systems, and engineering review. All repository documentation is in English. Pinned upstream entry points are preserved as source snapshots; intentional usability adaptations, local resources and current hashes are tracked separately.

## Purpose and the architect's responsibility

The goal is to turn a business problem into an agreed, implementable decision and verify that the delivered system meets the intended outcomes. This collection does not cover every architect responsibility or replace stakeholder judgment.

- [The architect's role and final objective](docs/ARCHITECT-ROLE.md)
- [The ten-step architecture workflow and skill mapping](docs/ARCHITECT-WORKFLOW.md)
- [Coverage, limitations, and gaps](docs/COVERAGE-AND-GAPS.md)
- [Architecture case template](templates/ARCHITECTURE-CASE.md)

## Implementation status

The plan has started ([delivery status](docs/IMPLEMENTATION-STATUS.md)): [initial audit](docs/INITIAL-AUDIT.md), [capability baseline](docs/CAPABILITY-BASELINE.md), and machine-readable [capabilities](catalog/capabilities.json) / [skills](catalog/skills.json). There are 60 source-based adapted skills and 27 original workflows. The 22 new artifact packages include standalone scripts, references, schemas, templates and populated examples. All capability-level validation remains partial; see the delivery status for actual test evidence. Run `python3 scripts/validate_catalog.py` and `python3 -m unittest discover -s tests -v` after installing the development requirements.

## Roadmap

See the [full-lifecycle coverage and delivery plan](docs/FULL-COVERAGE-PLAN.md): capability map, copy/adapt/create criteria, delivery waves, Kiro integration, evaluation, and release gates. This is a plan, not completed coverage.

## Find, prepare and test a skill

```bash
python3 scripts/skillkit.py search "worker recovery"
python3 scripts/skillkit.py prepare design-worker-recovery --output work/recovery-v1
```

See [the sandbox/usability guide](docs/SANDBOX-AND-USABILITY.md) and [the recorded 87-skill run](evaluations/results/skill-sandbox-2026-12-05/README.md). Every skill has a portable usage contract. Installation is selective, dry-run by default, and tested in disposable directories; actual Kiro activation remains untested.

## Construct architecture artifacts

Use [the artifact construction guide](docs/ARTIFACT-CONSTRUCTION.md) and [the generated 22-document example bundle](examples/artifact-case/CASE.md). The scripts create Markdown from traceable JSON, check structure, preserve existing files, and assemble versioned case bundles. They do not approve designs or certify evidence.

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
| [ai-system-architecture](skills/ai-system-architecture/SKILL.md) | imadnan4/architect-skills |
| [align-architecture-stakeholders](skills/align-architecture-stakeholders/SKILL.md) | Repository original (MIT) |
| [api-domain-architecture](skills/api-domain-architecture/SKILL.md) | imadnan4/architect-skills |
| [api-gateway-design](skills/api-gateway-design/SKILL.md) | anilamar/software-architecture-skills |
| [api-versioning-strategy](skills/api-versioning-strategy/SKILL.md) | anilamar/software-architecture-skills |
| [architecture-decision-framework](skills/architecture-decision-framework/SKILL.md) | imadnan4/architect-skills |
| [architecture-decision-record-authoring](skills/architecture-decision-record-authoring/SKILL.md) | anilamar/software-architecture-skills |
| [architecture-fitness-function-design](skills/architecture-fitness-function-design/SKILL.md) | anilamar/software-architecture-skills |
| [architecture-principles](skills/architecture-principles/SKILL.md) | imadnan4/architect-skills |
| [architecture-review](skills/architecture-review/SKILL.md) | imadnan4/architect-skills |
| [architecture-review-board-prep](skills/architecture-review-board-prep/SKILL.md) | anilamar/software-architecture-skills |
| [assess-boundary-and-team-alignment](skills/assess-boundary-and-team-alignment/SKILL.md) | Repository original (MIT) |
| [assess-data-exposure](skills/assess-data-exposure/SKILL.md) | Repository original (MIT) |
| [assess-event-ordering-and-replay](skills/assess-event-ordering-and-replay/SKILL.md) | Repository original (MIT) |
| [async-messaging-architecture](skills/async-messaging-architecture/SKILL.md) | anilamar/software-architecture-skills |
| [backward-compatibility-strategy](skills/backward-compatibility-strategy/SKILL.md) | anilamar/software-architecture-skills |
| [batch-processing-pipeline-design](skills/batch-processing-pipeline-design/SKILL.md) | anilamar/software-architecture-skills |
| [build-vs-buy-decision-framework](skills/build-vs-buy-decision-framework/SKILL.md) | anilamar/software-architecture-skills |
| [c4-model-diagramming](skills/c4-model-diagramming/SKILL.md) | anilamar/software-architecture-skills |
| [caching-layer-architecture](skills/caching-layer-architecture/SKILL.md) | anilamar/software-architecture-skills |
| [capacity-planning-and-scaling-model](skills/capacity-planning-and-scaling-model/SKILL.md) | anilamar/software-architecture-skills |
| [circuit-breaker-pattern-design](skills/circuit-breaker-pattern-design/SKILL.md) | anilamar/software-architecture-skills |
| [codebase-architecture](skills/codebase-architecture/SKILL.md) | imadnan4/architect-skills |
| [communicate-architecture](skills/communicate-architecture/SKILL.md) | Repository original (MIT) |
| [conduct-architecture-threat-model](skills/conduct-architecture-threat-model/SKILL.md) | Repository original (MIT) |
| [context-engineering](skills/context-engineering/SKILL.md) | imadnan4/architect-skills |
| [coordinate-cross-system-solution](skills/coordinate-cross-system-solution/SKILL.md) | Repository original (MIT) |
| [cost-aware-architecture-design](skills/cost-aware-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [cqrs-pattern-application](skills/cqrs-pattern-application/SKILL.md) | anilamar/software-architecture-skills |
| [data-consistency-model-selection](skills/data-consistency-model-selection/SKILL.md) | anilamar/software-architecture-skills |
| [data-lake-vs-warehouse-architecture-choice](skills/data-lake-vs-warehouse-architecture-choice/SKILL.md) | anilamar/software-architecture-skills |
| [database-intelligence](skills/database-intelligence/SKILL.md) | imadnan4/architect-skills |
| [database-per-service-design](skills/database-per-service-design/SKILL.md) | anilamar/software-architecture-skills |
| [design-deployment-and-connectivity](skills/design-deployment-and-connectivity/SKILL.md) | Repository original (MIT) |
| [design-reliable-event-publication](skills/design-reliable-event-publication/SKILL.md) | Repository original (MIT) |
| [design-worker-recovery](skills/design-worker-recovery/SKILL.md) | Repository original (MIT) |
| [develop-team-architecture-autonomy](skills/develop-team-architecture-autonomy/SKILL.md) | Repository original (MIT) |
| [disaster-recovery-architecture-planning](skills/disaster-recovery-architecture-planning/SKILL.md) | anilamar/software-architecture-skills |
| [discover-architecture-problem](skills/discover-architecture-problem/SKILL.md) | Repository original (MIT) |
| [domain-driven-design-context-mapping](skills/domain-driven-design-context-mapping/SKILL.md) | anilamar/software-architecture-skills |
| [elicit-quality-scenarios](skills/elicit-quality-scenarios/SKILL.md) | Repository original (MIT) |
| [evaluate-ai-system-quality](skills/evaluate-ai-system-quality/SKILL.md) | Repository original (MIT) |
| [event-driven-architecture-design](skills/event-driven-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [evolve-api-and-event-contracts](skills/evolve-api-and-event-contracts/SKILL.md) | Repository original (MIT) |
| [facilitate-architecture-decision](skills/facilitate-architecture-decision/SKILL.md) | Repository original (MIT) |
| [grpc-vs-rest-vs-graphql-decision](skills/grpc-vs-rest-vs-graphql-decision/SKILL.md) | anilamar/software-architecture-skills |
| [guide-architecture-implementation](skills/guide-architecture-implementation/SKILL.md) | Repository original (MIT) |
| [hexagonal-architecture-design](skills/hexagonal-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [high-availability-architecture-design](skills/high-availability-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [idempotency-design-for-apis](skills/idempotency-design-for-apis/SKILL.md) | anilamar/software-architecture-skills |
| [investigate-current-architecture](skills/investigate-current-architecture/SKILL.md) | Repository original (MIT) |
| [layered-architecture-design](skills/layered-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [learn-from-production-incidents](skills/learn-from-production-incidents/SKILL.md) | Repository original (MIT) |
| [legacy-integration-adapter-design](skills/legacy-integration-adapter-design/SKILL.md) | anilamar/software-architecture-skills |
| [maintain-architecture-knowledge](skills/maintain-architecture-knowledge/SKILL.md) | Repository original (MIT) |
| [manage-architecture-exceptions](skills/manage-architecture-exceptions/SKILL.md) | Repository original (MIT) |
| [map-business-capabilities](skills/map-business-capabilities/SKILL.md) | Repository original (MIT) |
| [microservices-decomposition](skills/microservices-decomposition/SKILL.md) | anilamar/software-architecture-skills |
| [monolith-to-microservices-migration-plan](skills/monolith-to-microservices-migration-plan/SKILL.md) | anilamar/software-architecture-skills |
| [multi-region-deployment-architecture](skills/multi-region-deployment-architecture/SKILL.md) | anilamar/software-architecture-skills |
| [multi-tenant-architecture-design](skills/multi-tenant-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [nfr-to-architecture-mapping](skills/nfr-to-architecture-mapping/SKILL.md) | anilamar/software-architecture-skills |
| [observability-architecture-design](skills/observability-architecture-design/SKILL.md) | anilamar/software-architecture-skills |
| [plan-data-migration-and-reconciliation](skills/plan-data-migration-and-reconciliation/SKILL.md) | Repository original (MIT) |
| [plugin-and-extension-architecture](skills/plugin-and-extension-architecture/SKILL.md) | anilamar/software-architecture-skills |
| [prioritize-architecture-debt](skills/prioritize-architecture-debt/SKILL.md) | Repository original (MIT) |
| [production-engineering](skills/production-engineering/SKILL.md) | imadnan4/architect-skills |
| [rate-limiting-strategy-design](skills/rate-limiting-strategy-design/SKILL.md) | anilamar/software-architecture-skills |
| [receiving-code-review](skills/receiving-code-review/SKILL.md) | obra/superpowers |
| [review-architecture-outcomes](skills/review-architecture-outcomes/SKILL.md) | Repository original (MIT) |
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
| [validate-architecture-hypotheses](skills/validate-architecture-hypotheses/SKILL.md) | Repository original (MIT) |
| [vendor-lock-in-risk-assessment](skills/vendor-lock-in-risk-assessment/SKILL.md) | anilamar/software-architecture-skills |
| [verification-before-completion](skills/verification-before-completion/SKILL.md) | obra/superpowers |
| [verify-java-architecture-rules](skills/verify-java-architecture-rules/SKILL.md) | Repository original (MIT) |
| [zero-downtime-deployment-architecture](skills/zero-downtime-deployment-architecture/SKILL.md) | anilamar/software-architecture-skills |

## Provenance and licensing

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), [licenses/](licenses/), and [UPSTREAM.json](UPSTREAM.json) for exact source commits and file hashes. Each source-based skill remains subject to its upstream MIT license. See [adaptation records](catalog/adaptations.json), [local support](catalog/local-support.json) and [source snapshots](vendor/upstream-snapshots/) to distinguish current content from pinned originals. This repository does not replace those licenses with a blanket license. Original skills and curation documentation are licensed under [LICENSE](LICENSE). Original file revisions and hashes are tracked separately in [catalog/originals.json](catalog/originals.json).

The `eralmansouri/skills` project was considered but not copied because no explicit license was found in the inspected checkout. It is listed only as a reference in the notices.

No behavioral certification, production validation, or cross-agent compatibility guarantee is claimed.
