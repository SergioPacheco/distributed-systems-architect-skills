# Coverage, limitations, and gaps

## Does this collection contain everything an architect needs?

No. It contains 87 instruction packages (60 imported and 27 original), not a complete architecture profession curriculum. Requirements vary by organization, industry, scale, and responsibility. A present skill means guidance exists; it does not mean that guidance has been behaviorally validated or is sufficient for a particular project.

The table below is a historical baseline assessment; current implemented workflows and remaining validation are recorded in IMPLEMENTATION-STATUS.md. The assessment is a curator's qualitative judgment. It is not a certification or numerical completeness score.

| Capability | Current coverage | Remaining work |
|---|---|---|
| Requirements and option comparison | Direct guidance | Better stakeholder discovery, business value, prioritization, and decision-rights exercises |
| Domain and component boundaries | Direct guidance | Validate against concrete legacy Java cases and team ownership constraints |
| Distributed messaging and consistency | Direct guidance | Dedicated outbox/inbox, ordering, schema evolution, leases, fencing, and delivery-guarantee exercises |
| API and data design | Broad guidance | Detailed contract compatibility, data lifecycle, migrations, and reconciliation exercises |
| Security and AI risks | Broad guidance | System-specific threat models, evaluation sets, privacy/data handling, and specialist review |
| Observability, capacity, recovery, and cost | Direct guidance | Actual workload experiments, cost data, and recovery drills |
| Current-state investigation | Partial | Dedicated evidence-led discovery workflow linking code, runtime behavior, and ownership |
| Architecture risk experiments | Partial | Reusable hypothesis, experiment, result, and decision-revision protocol |
| Communication and organizational alignment | Partial | Stakeholder interviews, disagreement resolution, presentations, and approval records |
| Governance and long-term evolution | Partial | Explicit exception handling, ownership, technology lifecycle, and debt prioritization |
| Enterprise, industry, or regulated architecture | Not a dedicated focus | Business capabilities, portfolio concerns, domain rules, and qualified specialist input |
| Kiro integration | Generic source usage only | Version-tested import instructions, agent examples, and installation/update validation |
| Behavioral evaluation of skills | Not established | Representative tasks, evaluation criteria, conflicting-guidance checks, and recorded results |

## Historical baseline priorities

1. Add and test Kiro integration without automatically loading every full skill.
2. Validate metadata, provenance, references, and imported dependencies in continuous integration.
3. Exercise discovery, option comparison, failure analysis, and verification on representative Java/PostgreSQL cases.
4. Develop missing workflows only after a concrete case demonstrates the need.
5. Review overlapping or overly prescriptive advice; preserve upstream originals and record local interpretation separately.

## What this update changes

The role description, ten-step workflow, case template, and this gap assessment explain how to use existing skills. They do not add skills, install anything in Kiro, close the gaps above, or demonstrate production suitability.

## Implementation progress

See [implementation status](IMPLEMENTATION-STATUS.md), [initial audit](INITIAL-AUDIT.md), and [capability baseline](CAPABILITY-BASELINE.md). The inventory increased; coverage is still partial.

## Core-discovery progress

Five [original workflows](CORE-DISCOVERY.md) now address problem discovery, stakeholder alignment, current-state investigation, quality elicitation and hypothesis validation. The broad capabilities remain partial; this addition does not close all adjacent responsibilities.

## Artifact lifecycle implementation

All candidate workflow gaps listed in the current capability registry now have original procedures and artifact bundles. Two additional responsibilities are explicit: CAP-17 team autonomy/knowledge transfer and CAP-18 knowledge maintenance. This is coverage by implemented procedure, not proof of comprehensive professional competence. Historical gap tables above explain the baseline; consult the current registry and implementation status for delivery state. Specialist review, broader evaluations, target-build Java tests, actual Kiro activation and production results remain outside the verified scope.
