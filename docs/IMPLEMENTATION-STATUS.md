# 📍 Delivery status

## Current scope

| Item | Status |
|---|---|
| Skills | 87: 60 source-based adaptations + 27 original workflows |
| Artifact builders | 22 portable JSON/Markdown packages |
| Automated tests | 53 passed in the latest code revision |
| Context/trade-off revision | 16 skills updated; 12 portable decision references |
| Tooling | Search, preparation, dry-run copying, collision checks and receipts |
| Responsibility coverage | 18 areas; validation remains partial |

## 🧪 Recorded evidence

| Evaluation | What it establishes | Limit |
|---|---|---|
| [87-skill sandbox](../evaluations/results/skill-sandbox-2026-12-05/README.md) | 261 saved responses and 22 structurally valid native artifacts; 87 folder smoke checks | Grouped sessions plus coordinator completion; historical snapshots |
| [Context/decision revision](../evaluations/results/context-decisions-2026-12-05/README.md) | One separate-session manual/two-skill application and coordinator review | No no-skill comparison; revised skills need broader evaluation |
| [Algorithm POC](../examples/decision-lab/README.md) | Three admission policies executed on four synthetic traces | No throughput, provider or distributed-correctness result |
| Automated checks | Provenance, structure, portability, CLI behavior and regression fixtures | No semantic certification |

**Unverified:** actual Kiro activation, target Java/TypeScript builds, real provider/broker/database integration, production readiness and independent expert review.

## 🔧 Run local checks

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_catalog.py
python3 scripts/check_artifact_bundles.py
python3 -m unittest discover -s tests -q
```

For task workspaces and result collection, see [the tooling guide](SANDBOX-AND-USABILITY.md).

## 📚 Provenance

[Upstream pins](../UPSTREAM.json) · [Adaptations](../catalog/adaptations.json) · [Originals](../catalog/originals.json) · [Third-party notices](../THIRD_PARTY_NOTICES.md)

Preserved snapshots identify original source bytes. Current hashes identify intentional changes. Earlier evaluations do not validate later revisions.
