# Proposed technology radar — coordinating-assistant resumed application

Status: assessment proposal, not an organizational radar decision. [Visual radar](radar.svg) uses categorical rings and illustrative label positions, not measured scores.

| Candidate | Quadrant | Proposed ring | Rationale and evidence needed |
|---|---|---|---|
| Kafka for generation | Platforms/infrastructure | Assess | Sponsor preference and duplicate messages do not establish need. Compare existing-runtime/database jobs, actual broker capability, recovery, ownership, throughput and full operating cost before a bounded spike. |
| Framework migration | Languages/frameworks | Assess | Three synthetic traces include long model waits and 151 SQL calls; they do not prove framework overhead. Measure representative baseline and compare a matched minimal candidate only if the framework is implicated. |

Adopt has no newly evidenced entry. Trial has no accepted pilot. Hold is not an unsupported declaration that either technology is inherently bad; broad production rollout remains deferred while evidence is missing. Existing PostgreSQL is a fixture context fact, not a blanket organizational Adopt decision.

Predefine comparison criteria: required capability, observed bottleneck, failure behavior, developer familiarity, operational owner, total cost, privacy/security and exit effort. Numeric weights and thresholds require actual agreement. Proposed spike: one recoverable generation flow, synthetic inputs, no real teacher notifications, bounded duration and spend agreed before execution. Proposed success evidence is a reproducible requirements/failure comparison, not a successful demo alone.

Authority, pilot owner, calendar review date and budget are unassigned. Ask accountable roles to agree them before Trial. Preserve dissent and an exception route for legitimate requirements; do not infer acceptance from a sponsor request. Review after the agreed spike or a material requirement change; production evidence is required before Adopt. No trial, benchmark, provider operation or stakeholder communication was performed here.
