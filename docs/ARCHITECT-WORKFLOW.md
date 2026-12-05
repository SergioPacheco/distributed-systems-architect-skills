# 🗺️ Architecture workflow

Start with [your project route](PRACTITIONER-MANUAL.md). Revisit earlier steps when evidence changes; use only the artifacts the decision needs.

![Architecture decisions branch into experiments when evidence is uncertain and are reviewed against outcomes](images/decision-loop.svg)

| Step | Action | Main skills | Deliverable |
|---|---|---|---|
| 1 | Frame the problem | discover-architecture-problem, align-architecture-stakeholders | Outcome, constraints and decision rights |
| 2 | Trace current behavior | investigate-current-architecture, sequence-diagram-authoring | Current flow and evidence gaps |
| 3 | Define quality criteria | elicit-quality-scenarios, nfr-to-architecture-mapping | Requirements and verification methods |
| 4 | Establish boundaries | domain-driven-design-context-mapping, assess-boundary-and-team-alignment | Responsibilities, stack/team assessment and ownership |
| 5 | Compare options | facilitate-architecture-decision, architecture-decision-record-authoring | Trade-offs, conditional choice and ADR |
| 6 | Analyze failures | idempotency-design-for-apis, design-worker-recovery | Timeouts, duplicates, partial failures and recovery |
| 7 | Design contracts and protection | evolve-api-and-event-contracts, conduct-architecture-threat-model | Data/API rules, compatibility and security |
| 8 | Test the risky assumption | validate-architecture-hypotheses | Protocol, actual evidence and decision consequence |
| 9 | Plan delivery and operations | design-deployment-and-connectivity, observability-architecture-design | Rollout, rollback, migration, alerts and support |
| 10 | Verify outcomes | guide-architecture-implementation, review-architecture-outcomes | Tests, measurements, deviations and follow-up |

Security, cost, communication and operational readiness apply throughout. Compare claims with code, configuration and observed behavior; keep facts, assumptions, proposals and executed results distinct.

Build a reviewable case with [the case template](../templates/ARCHITECTURE-CASE.md) and [artifact builders](ARTIFACT-CONSTRUCTION.md). Practice on [teaching-plan generation](../examples/ai-teaching-plan.md).
