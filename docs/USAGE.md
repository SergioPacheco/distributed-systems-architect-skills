# Usage guide

Start discovery with [the original core-discovery workflows](CORE-DISCOVERY.md). Keep facts, proposals, agreement and executed results distinct.

## Select by task

| Task | Suggested skills |
|---|---|
| Understand constraints and alternatives | architecture-principles, nfr-to-architecture-mapping, architecture-decision-framework |
| Establish domain and code boundaries | domain-driven-design-context-mapping, api-domain-architecture, codebase-architecture |
| Explain the architecture | c4-model-diagramming, sequence-diagram-authoring |
| Design asynchronous workflows | async-messaging-architecture, scalability-distributed-systems, idempotency-design-for-apis |
| Decide on distributed transactions | data-consistency-model-selection, saga-pattern-for-distributed-transactions |
| Design AI integration | ai-system-architecture, security-by-design |
| Define operations and recovery | production-engineering, observability-architecture-design, disaster-recovery-architecture-planning |
| Document and review | architecture-decision-record-authoring, architecture-review, architecture-fitness-function-design |
| Investigate defects | systematic-debugging |
| Assess proposed code review changes | receiving-code-review |
| Verify completion | verification-before-completion |

## Example request

Read `skills/architecture-decision-framework/SKILL.md` and `skills/nfr-to-architecture-mapping/SKILL.md`. Inspect the supplied system documentation before recommending changes. Separate observed facts, assumptions, and missing evidence. Compare at least two viable options, including the current design where appropriate. Explain failure behavior, consistency, cost, operational ownership, and reversibility. Produce an ADR and a validation plan. Do not implement changes during this analysis.

## Resolve conflicts

User instructions and the host agent's governing rules take precedence. Imported instructions do not authorize deployment, data access, tool execution, parallel agents, or external communications. Apply the smallest relevant workflow and record conflicts instead of silently combining contradictory advice. Never treat a skill's preference for a technology or pattern as a requirement.

## Updating

Review upstream changes manually at pinned commits. Preserve the relevant license and attribution. For intentional adaptations, preserve pinned originals and update catalog/adaptations.json and catalog/local-support.json; do not rewrite UPSTREAM.json to disguise changed source bytes. Review added scripts and changed dependencies before execution. Do not blindly overwrite locally curated documentation.

## Validation performed

Imported files are compared byte-for-byte with the selected source checkout using SHA-256. Skill metadata presence and relative Markdown resource links are checked. These checks do not prove behavioral correctness or compatibility with a particular agent. No bundled executable is run as part of curation.

## Practical navigation and task setup

Use [the sandbox/usability guide](SANDBOX-AND-USABILITY.md) for search, per-skill task preparation, seeded artifacts and selective Kiro copying. Source-based entry points now have explicit adaptation records and portable usage contracts.

## Context-dependent practice

Use the [practitioner manual](PRACTITIONER-MANUAL.md) for new, legacy and integration projects, stack/team assessment, conditional decisions and POC evidence.
