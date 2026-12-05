# Core discovery workflows

This batch adds five original procedures to complement the imported design and implementation catalog. Use them before selecting or committing to a solution.

| Workflow | Main output | Handoff |
|---|---|---|
| [Discover the problem](../skills/discover-architecture-problem/SKILL.md) | Evidence-based problem brief | Stakeholder alignment and quality elicitation |
| [Align stakeholders](../skills/align-architecture-stakeholders/SKILL.md) | Decision-rights and conflict record | Actual responsible decision makers |
| [Investigate current architecture](../skills/investigate-current-architecture/SKILL.md) | Supported current-state model | Diagnosis and design comparison |
| [Elicit quality scenarios](../skills/elicit-quality-scenarios/SKILL.md) | Proposed/agreed quality scenarios with verification method | Existing nfr-to-architecture-mapping skill |
| [Validate hypotheses](../skills/validate-architecture-hypotheses/SKILL.md) | Experiment protocol and bounded interpretation | ADR and decision revision |

Each original skill contains a local output template, MIT license and optional OpenAI UI metadata. The metadata does not imply Kiro integration has been tested.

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

The [core-discovery profile](../profiles/core-discovery.json) is a selection list, not an installer or Kiro configuration. Preserve whole skill folders when importing through a supported host. The five skills have no mandatory skill dependencies; they can hand off artifacts without assuming another package is installed.

## Coverage and limits

The new workflows address named gaps in CAP-01, CAP-02, CAP-03 and CAP-09 and contribute to CAP-14. They do not complete these broad capabilities by themselves. Stakeholder ownership remains organizationally assigned, not granted to the agent. Imported design skills remain unmodified. Preliminary fictional exercises are not production evidence or Kiro smoke tests.

Evaluation inputs and the rubric are in [core discovery cases](../evaluations/cases/core-discovery/rubric.md). Read recorded results for the actual execution status.
