# Full-Lifecycle Architecture Skills — Delivery Plan

Status: implementation in progress; consult [current delivery status](IMPLEMENTATION-STATUS.md). The milestones below retain their original planning scope. Planning date: 2026-12-05. Repository content remains in English. No new skills are created or installed by this plan.

## 1. Product goal and bounded completeness

Provide a practical, evidence-based toolkit covering the full professional lifecycle of software and distributed-systems architecture: discovery, design, agreement, delivery, operation, and evolution. Include solution-level coordination and optional organizational architecture profiles.

“Complete” means all mandatory responsibilities in an explicitly versioned capability map have usable, evaluated workflows, outputs, and ownership. It cannot mean every technology, industry, regulation, or future architecture task. Specialist extensions must state their limits and when qualified human review is required. Do not equate skill count with completeness.

The final outcome is an agreed decision that can be implemented, operated, and checked against business outcomes. A report, diagram, or generated code alone is not that outcome.

## 2. Scope and release profiles

- **Core architect:** full ten-step lifecycle, communication, ownership, and evidence discipline.
- **Distributed systems:** failure semantics, consistency, messaging, concurrency, recovery, capacity, and compatibility.
- **Solution architect:** cross-system integration, vendors, identity, network/deployment dependencies, and delivery coordination.
- **Java legacy modernization:** Java/Jakarta, JSF, JPA, PostgreSQL, messaging, incremental migration, and architecture tests.
- **AI systems:** external model integration, data exposure, evaluation, cost, recovery, and human oversight.
- **Organization/enterprise extension:** business capabilities, portfolio dependencies, standards, exceptions, and roadmaps. This is an optional profile rather than a claim of comprehensive enterprise architecture practice.

## 3. Capability map and candidate backlog

Names below are proposed candidates, not existing or approved skills. Audit existing coverage before deciding to add a folder. One skill may cover several responsibilities; do not generate one skill per pattern automatically.

| ID | Responsibility and expected output | Reuse starting point | Candidate gap workflows | Priority |
|---|---|---|---|---|
| CAP-01 | Discover business problem, value, stakeholders, and decision authority; produce problem brief and ownership map | architecture-principles; architecture-decision-framework | discover-architecture-problem; align-architecture-stakeholders | P0 |
| CAP-02 | Reconstruct current system from evidence; produce current-state model and uncertainty log | codebase-architecture; C4 and sequence skills; systematic-debugging | investigate-current-architecture | P0 |
| CAP-03 | Elicit quality scenarios and constraints; produce agreed requirements-to-verification matrix | nfr-to-architecture-mapping; capacity planning | elicit-quality-scenarios, if mapping does not cover elicitation | P0 |
| CAP-04 | Define domain, boundaries, dependencies, and ownership; produce domain/context map | domain mapping; API/domain; codebase architecture | assess-boundary-and-team-alignment, if needed | P0 |
| CAP-05 | Compare alternatives and agree decisions; produce ADR and explicit trade-offs | decision framework; ADR authoring; cost-aware design | facilitate-architecture-decision, if existing skills omit agreement | P0 |
| CAP-06 | Specify consistency and distributed failure semantics; produce failure/concurrency matrix | messaging; consistency; idempotency; circuit breakers; sagas | design-reliable-event-publication; design-worker-recovery; assess-event-ordering-and-replay | P0 |
| CAP-07 | Design data lifecycle, migrations, contracts, and compatibility; produce models and evolution plan | database-intelligence; api-domain-architecture | plan-data-migration-and-reconciliation; evolve-api-and-event-contracts | P1 |
| CAP-08 | Analyze threats, identity, trust boundaries, privacy, and obligations; produce threat model and control evidence | security-by-design; security review | conduct-architecture-threat-model; assess-data-exposure, subject to overlap audit | P0 |
| CAP-09 | Validate risky assumptions; produce experiment with falsifiable criteria and actual results | architecture review; fitness functions; verification | validate-architecture-hypotheses | P0 |
| CAP-10 | Design runtime/deployment topology, connectivity, environments, and capacity; produce topology and capacity model | production engineering; capacity; availability | design-deployment-and-connectivity, if needed | P1 |
| CAP-11 | Coordinate implementation and migration; produce staged delivery, compatibility, and rollback plan | strangler migration; zero-downtime deployment; fitness functions | guide-architecture-implementation; verify-java-architecture-rules | P1 |
| CAP-12 | Operate, observe, recover, and learn; produce SLOs, runbooks, drills, and outcome review | production; observability; disaster recovery; debugging | review-architecture-outcomes; learn-from-production-incidents | P0 |
| CAP-13 | Manage cost, procurement, dependency lifecycle, and debt; produce cost model and evolution roadmap | cost-aware design; decision framework | assess-vendor-and-build-buy-options; prioritize-architecture-debt | P1 |
| CAP-14 | Communicate, govern, and record exceptions; produce stakeholder presentation, standards, and exception records | context-engineering; architecture-review | communicate-architecture; manage-architecture-exceptions | P1 |
| CAP-15 | Coordinate cross-system and organizational concerns; produce solution context and dependency roadmap | API/domain; context mapping; decision framework | map-business-capabilities; coordinate-cross-system-solution | P2 |
| CAP-16 | Design and evaluate AI components; produce evaluation protocol and operational controls | ai-system-architecture; security; cost; reliability skills | evaluate-ai-system-quality, if existing guidance is insufficient | P1 |

P0: necessary for an end-to-end usable release. P1: required to close broad software/solution lifecycle coverage. P2: optional organizational extension. These labels indicate sequencing, not that a P1 security/data concern may be ignored in a P0 case.

## 4. Audit before acquiring more skills

Create a machine-readable capability registry. For each capability record: ID, scope, required outputs, existing skills, coverage evidence, dependencies, gaps, owner, priority, and evaluation cases. Track coverage as missing / partial / covered-by-design / evaluated / validated-in-Kiro. Imported presence alone starts at partial or covered-by-design, never evaluated.

Inspect all 34 existing skills and supporting files. Identify duplicated responsibility, conflicting defaults, unrealistic guarantees, arbitrary thresholds, external dependencies, and references to omitted skills. Decide which skill owns each output. Preserve imported originals; use documented local wrappers or clearly identified adaptations where necessary.

## 5. Copy, adapt, or create decision process

For each gap:

1. Search the already identified upstream repositories, then relevant additional repositories only if needed.
2. Inspect the complete candidate folder and its required resources; confirm license at the pinned revision and any additional file-specific notices.
3. Evaluate workflow, triggers, inputs, outputs, failure cases, evidence discipline, dependencies, and host assumptions.
4. **Copy** when fit is good and redistribution is permitted; preserve resources, attribution, executable modes, and license.
5. **Adapt** when the core is useful but output contracts, dependencies, or platform assumptions need changes. Record the original commit, modifications, and applicable license; never claim an adapted file is unmodified.
6. **Create original guidance** when no suitable licensed implementation exists or the requirement is project-specific. Use primary technical documentation as references; do not reproduce unlicensed text.
7. Reject unsupported claims, undeclared runtime requirements, or dependencies that cannot be shipped or explicitly resolved.

Candidate sources: anilamar/software-architecture-skills (including not-yet-imported skills), imadnan4/architect-skills, and obra/superpowers. Treat them as candidates rather than endorsements. eralmansouri/skills remains reference-only unless explicit redistribution permission is established. Recheck all licensing at acquisition time.

## 6. Standard contract for every skill

Every skill must define:

- Clear name, trigger-rich description, intended responsibility, and boundaries.
- Required inputs, prerequisites, and behavior when evidence is missing.
- Step-by-step reasoning workflow with alternatives and decision criteria.
- Required output artifact and completion checks.
- Fact/assumption/proposed-target/decision/actual-result labeling.
- Risks, counterexamples, trade-offs, and escalation to other roles.
- Dependencies and supporting resources; no invented missing skills.
- References and provenance where applicable.
- At least one representative task, one incomplete-information case, and one counterexample where the apparent pattern should not be selected.

Keep the core instructions concise. Put deep reference material and templates in supporting files. Do not turn user authorization, organizational approval, production access, or parallel execution into implied permissions.

## 7. Repository deliverables

Planned additions, not files that already exist:

| Path | Purpose |
|---|---|
| catalog/capabilities.yaml | Versioned capability map and coverage status |
| catalog/skills.yaml | Ownership, dependencies, provenance, profile membership, evaluation status |
| profiles/ | Small task-oriented skill sets and activation guidance |
| integrations/kiro/ | Agent examples, steering examples, supported versions, setup guidance |
| scripts/validate_catalog.py | Validate metadata, references, dependencies, and capability mappings |
| scripts/verify_provenance.py | Verify pinned imports and distinguish adapted content |
| scripts/install_kiro.py | Planned optional selective installer with dry-run and collision protection |
| evaluations/cases/ | Task inputs and representative system artifacts |
| evaluations/rubrics/ | Explicit acceptance criteria and failure conditions |
| evaluations/results/ | Recorded model/agent/version, run conditions, output, and assessment |
| templates/ | Problem brief, quality scenarios, ADR, risk experiment, threat model, failure matrix, and outcome review |
| .github/workflows/validate.yml | Continuous validation of repository integrity |

No new runtime framework is required initially. Keep top-level skill folders discoverable and retain supporting resources with them.

## 8. Delivery sequence and gates

| Wave | Work | Concrete completion gate |
|---|---|---|
| W0 — Baseline | Audit existing skills; register CAP-01–16; define task/output ownership; record conflicts | Every existing skill mapped, every required capability has a status and gap decision |
| W1 — Repository quality | Build and test metadata/provenance/dependency validation and CI; add common output templates | Checks pass; intentionally malformed fixtures are correctly rejected |
| W2 — Core professional workflow | Fill discovery, stakeholder, current-state, quality elicitation, decision, and hypothesis-validation gaps | A case proceeds from problem to proposed decision without invented evidence or agreement |
| W3 — Distributed correctness | Fill publication, recovery, concurrency, ordering, replay, and contract gaps | Failure cases address duplicate delivery, partial commit, stale workers, and bounded recovery without false exactly-once claims |
| W4 — Delivery and operation | Complete data migration, threat analysis, topology, rollout, cost, ownership, and outcome review | A case includes executable verification plans, staged rollout, and owned recovery procedures |
| W5 — Kiro integration | Add selected profiles, agent configuration, import/update/uninstall instructions, and versioned smoke tests | Selected skills discover and activate; resources resolve; collisions do not overwrite unrelated user skills |
| W6 — Applied profiles | Java modernization, AI integration, solution coordination; optional enterprise extension | Each profile passes its own representative cases and documents boundaries |
| W7 — Release and maintenance | Review coverage, evaluation evidence, licenses, and known limitations; publish versioned release | All mandatory profile capabilities evaluated and agreed exceptions visible |

Dependency: W0 precedes acquisition. W1 enables reliable ongoing changes. Minimal Kiro smoke tests should begin with W2 to catch incompatibility early; W5 completes integration packaging. Re-run affected evaluations after any material skill or dependency change.

Do not commit to a final skill count or calendar estimate before W0. Estimate effort per audited gap, resource bundle, and evaluation. Progress is measured by closed capability gaps and evidence, not generated folders.

## 9. Kiro integration plan

Support IDE and CLI as separately versioned test targets. Consult current official documentation before implementing configuration. Distinguish Kiro Crew or Web from IDE/CLI rather than assuming identical behavior.

Use workspace `.kiro/skills/<name>/SKILL.md` or global `~/.kiro/skills/<name>/SKILL.md`. Offer documented imports and selective filesystem installation. Explicitly reference skills using `skill://` in custom-agent resources where needed; do not inject every full skill as `file://` startup context.

Keep business/project conventions in steering, reusable procedures in skills, and evidence access in tools/MCPs. Do not replace existing sgn-base configuration or enable database/production mutation permissions during installation. Preserve third-party license notices with distributed copies.

Installer requirements: dry-run by default, explicit target scope, selected profile, path validation, no overwrite of unrelated skills, backup or conflict refusal, provenance receipt, and an uninstall operation limited to managed files. Test all installer behavior in temporary fixture directories before touching a real user configuration.

## 10. Behavioral evaluation

Use at least these cases:

1. AI teaching-plan generation: asynchronous execution, duplicate provider calls, validation, human review, and cost.
2. Slow Java/JPA/PostgreSQL screen: diagnose measurements before prescribing Redis or framework migration.
3. Modular monolith versus services: small team without independent scaling needs; avoid unjustified decomposition.
4. Enrollment confirmation and event publication: partial failures, outbox alternatives, delivery semantics, and reconciliation.
5. Data/schema migration during rolling deployment: compatibility, backfill, rollback limits, and ownership.
6. Dependency outage: timeouts, retry amplification, recovery, observability, and runbooks.
7. Stakeholder conflict: incompatible availability/cost targets; expose trade-offs without fabricating agreement.
8. AI output containing untrusted instructions: preserve authorization, data boundaries, and human decision authority.

Use an explicit rubric: factual grounding, identified unknowns, viable alternatives, traceability, technical correctness, operational feasibility, clear ownership, proportional complexity, and verifiable results. Record pass / partial / fail per criterion. Automatic checks supplement human technical review; a second model's opinion alone is not proof.

Critical failures include invented measurements, false claims that tests ran, missing authorization boundaries, lost confirmed work without acknowledged guarantees, unbounded retry plans, incorrect transaction guarantees, or fabricated stakeholder approval. A critical failure blocks release of the affected capability.

## 11. Release definition of done

- All mandatory capabilities in the selected profile have named workflow owners and output contracts.
- Every shipped skill passes structural validation and provenance/license checks.
- Required resources and dependencies resolve; optional upstream dependencies are explicitly identified.
- Every capability has evaluated representative and adverse cases; unresolved critical failures are zero.
- Kiro versions and supported surfaces are recorded with actual smoke-test results.
- Documentation separates designed, evaluated, Kiro-tested, and production-observed status.
- A complete example links problem → requirements → options → decision → implementation checks → operational outcome review.
- Remaining specialist gaps, assumptions, and limitations are visible; no claim of universal professional completeness.

## 12. Maintenance

Pin upstream revisions. Review imports and adaptations through ordinary changes with a changelog. Re-run affected checks and evaluations, preserve licenses, track deprecated technologies, and revisit the capability map as responsibilities evolve. Never automatically replace a locally adapted skill with upstream content.

## References for the next implementation steps

These are methodological and platform references, not copied skill content or claims of formal certification:

- arc42 overview: https://arc42.org/overview/
- SEI Quality Attribute Workshops: https://www.sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/
- SEI Architecture Tradeoff Analysis Method: https://sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/
- Kiro Agent Skills: https://kiro.dev/docs/skills/
- Kiro agent configuration: https://kiro.dev/docs/custom-agents/configuration-reference/
