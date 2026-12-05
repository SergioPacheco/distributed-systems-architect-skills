# Implementation status

## Current delivery

- 65 skills: 60 unmodified upstream imports and five original core-discovery workflows.
- Five original workflows have a task procedure, local output template, completion criteria, counterexample, standalone license, and optional OpenAI UI metadata.
- New capability work addresses discovery, stakeholders, current-state evidence, quality elicitation and hypothesis validation.
- Two fictional grouped behavioral exercises completed; 12 rubric criteria passed and no critical failures were identified by the coordinating assistant.
- Structural validator and ten positive/negative tests passed locally.
- All capabilities remain partial; no Kiro or production validation is claimed.

## Plan wave status

| Wave | Status | Remaining work |
|---|---|---|
| W0 | Baseline and mapping available | Full semantic dependency review and detailed conflict resolution |
| W1 | Local validation expanded for originals | CI, deeper license checks and remaining templates |
| W2 | Five original core workflows implemented; preliminary exercises recorded | Wider adverse cases, independent domain review and broader integration evaluation |
| W3–W4 | Pending | Dedicated publication/recovery, migrations, delivery and operational workflows |
| W5 | Pending | Actual Kiro configuration, installer and IDE/CLI smoke tests |
| W6–W7 | Pending | Applied profiles, end-to-end evaluation and release gates |

## Next batch

Implement CAP-06 durable publication and worker recovery workflows, with explicit transaction gaps, duplicate delivery, retry budgets, leases, stale workers and the limits of external side-effect deduplication. Reuse existing messaging/idempotency content where appropriate. Keep broad capability status partial until evaluation supports a stronger claim.

## Review this batch

- [Core discovery guide](CORE-DISCOVERY.md)
- [Preliminary behavioral results](../evaluations/results/core-discovery-2026-12-05/README.md)
- [Capability registry](../catalog/capabilities.json)
- [Original content provenance](../catalog/originals.json)

## Reproduce structural checks

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -v
```

These commands check structure and provenance, not model behavior, Kiro activation or production correctness. The recorded behavioral exercises are separate artifacts and are not automatically reproduced by these commands.
