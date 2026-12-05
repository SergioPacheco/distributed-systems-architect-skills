# 🧭 Distributed Systems Architect Skills

**Make architecture decisions you can explain, implement and verify.**

87 skills · 22 artifact builders · Python tooling · English documentation

![Three project routes converge on evidence-based architecture decisions](docs/images/project-routes.svg)

## 🚀 Start with your project

| Your situation | First question | Guide |
|---|---|---|
| 🌱 New project | What is the smallest solution that meets the need? | [New-project route](docs/PRACTITIONER-MANUAL.md#new-projects) |
| 🛠️ Legacy system | What actually happens today, and what must survive the change? | [Legacy route](docs/PRACTITIONER-MANUAL.md#legacy-projects) |
| 🔌 Integration | Who owns the data, and what happens when a call fails? | [Integration route](docs/PRACTITIONER-MANUAL.md#integrations) |

Combine routes for hybrid projects. Start with the [practitioner manual](docs/PRACTITIONER-MANUAL.md), then load only the skills needed for the current decision.

## ⚡ Try one skill

Run from the repository root with Python 3.9+:

```bash
python3 scripts/skillkit.py search "worker recovery"
python3 scripts/skillkit.py prepare design-worker-recovery --output work/recovery-v1
```

This prepares a folder and task template. Give them, plus your project context, to your agent. No agent is invoked automatically.

## 🧰 Pick your next task

| Need | Open |
|---|---|
| Choose a stack and assess team readiness | [Manual](docs/PRACTITIONER-MANUAL.md#stack-and-team) |
| Compare alternatives and plan a POC | [Decision guide](docs/PRACTITIONER-MANUAL.md#trade-offs-and-pocs) |
| Browse all 87 skills | [Skill catalog](docs/SKILL-CATALOG.md) |
| Create JSON and Markdown deliverables | [Artifact guide](docs/ARTIFACT-CONSTRUCTION.md) |
| Copy selected skills or prepare a sandbox | [Tooling guide](docs/SANDBOX-AND-USABILITY.md) |
| Understand architecture responsibilities | [Role](docs/ARCHITECT-ROLE.md) · [Workflow](docs/ARCHITECT-WORKFLOW.md) |
| Check what was actually tested | [Delivery status](docs/IMPLEMENTATION-STATUS.md) |

## 🧪 Evidence and limits

53 automated tests passed in the latest code revision. The earlier sandbox contains three responses per skill; 16 skills were subsequently revised and remain pending broader behavioral evaluation. **Kiro activation and production readiness are unverified.** See [recorded evidence](docs/IMPLEMENTATION-STATUS.md).

## 📚 Sources and maintenance

60 source-based adaptations and 27 original workflows. Preserve each copied folder's scripts, references, assets and license.

[Third-party notices](THIRD_PARTY_NOTICES.md) · [Licenses](licenses/) · [Pinned sources](UPSTREAM.json) · [Adaptations](catalog/adaptations.json) · [Coverage and gaps](docs/COVERAGE-AND-GAPS.md) · [Roadmap](docs/FULL-COVERAGE-PLAN.md)
