# Core discovery workflows

Frame the problem and gather evidence before choosing a solution.

| Workflow | Main output | Handoff |
|---|---|---|
| [Discover the problem](../skills/discover-architecture-problem/SKILL.md) | Evidence-based problem brief | Stakeholder alignment and quality elicitation |
| [Align stakeholders](../skills/align-architecture-stakeholders/SKILL.md) | Decision-rights and conflict record | Actual responsible decision makers |
| [Investigate current architecture](../skills/investigate-current-architecture/SKILL.md) | Supported current-state model | Diagnosis and design comparison |
| [Elicit quality scenarios](../skills/elicit-quality-scenarios/SKILL.md) | Proposed/agreed quality scenarios with verification method | Existing nfr-to-architecture-mapping skill |
| [Validate hypotheses](../skills/validate-architecture-hypotheses/SKILL.md) | Experiment protocol and bounded interpretation | ADR and decision revision |

## Use with an existing project

Start with the problem brief. Ask for the smallest set of missing facts needed to advance. Investigate current code before drawing the current system. Produce proposed quality scenarios until actual agreement is supplied. Then compare options using the existing architecture decision skills. Test the risky assumptions before committing broadly.

Example request:

```text
Use discover-architecture-problem and investigate-current-architecture
on the supplied request and repository files. Separate stakeholder claims,
observations and assumptions. Produce a problem brief and current-state
report. Identify what we need to measure before comparing designs.
Do not change application code or contact stakeholders.
```

Use the [core-discovery profile](../profiles/core-discovery.json) to select these workflows. See [copying instructions](SANDBOX-AND-USABILITY.md).

## Evaluation

[Cases and rubric](../evaluations/cases/core-discovery/rubric.md) · [Recorded results and limits](IMPLEMENTATION-STATUS.md)
