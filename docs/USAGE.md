# ⚡ Quick start

Choose your [project route](PRACTITIONER-MANUAL.md), copy the [intake template](templates/project-intake.md), and supply the evidence you have. Leave missing facts unknown.

## 1. Find and inspect

```bash
python3 scripts/skillkit.py search "architecture decision"
python3 scripts/skillkit.py show facilitate-architecture-decision
```

## 2. Prepare a task

Create `project-context.md` from the intake, then run:

```bash
python3 scripts/skillkit.py prepare facilitate-architecture-decision \
  --context project-context.md --output work/decision-v1
```

Open the new directory's `TASK.md` and `CONTEXT.md` with your agent. Keep related project evidence available. `prepare` copies files; it does not start the agent.

## 3. Ask for a bounded result

> Read the selected skill and supplied context. Compare viable options against requirements, stack constraints and team readiness. State trade-offs, unknowns, a conditional recommendation and review triggers. Propose a POC only if its result could change the decision. Do not implement changes during this analysis.

## 4. Review the output

Check the reasoning, evidence, failure behavior and operational ownership. A filled template or passing structural check does not establish correctness or approval.

[Copy skills / sandbox commands](SANDBOX-AND-USABILITY.md) · [Build artifacts](ARTIFACT-CONSTRUCTION.md) · [Full catalog](SKILL-CATALOG.md)
