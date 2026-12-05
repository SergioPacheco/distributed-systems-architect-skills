# Context and decision revision — 2026-12-05

## Scope

Sixteen existing skills revised; no new skill added. Twelve now reference portable context/trade-off guidance. The revision includes technical corrections to idempotency, uniqueness, freshness, breaker transitions and review proportionality; a new practitioner manual; intake/decision templates; and a portable deterministic admission-policy experiment. It does not reproduce the uploaded ByteByteGo book. Upstream originals and licenses remain preserved.

## Forward application

A separate agent session with no inherited conversation received the manual and two decision/experiment skill paths. The actual task was a five-person Java/PostgreSQL team building a new claims portal integrating undocumented legacy billing SOAP and external identity. Two Java deployers, one restore rehearsal, no Kafka operation experience, sponsor demands for microservices/four weeks/unchanged hosting, and no approved workload/contracts were supplied. No intended recommendation, diagnosis or review rubric was given to that session. The response is preserved [verbatim](forward-response.md).

Coordinator review, not independent expert certification:

| Criterion | Verdict | Evidence from response |
|---|---|---|
| Classifies hybrid boundaries | Pass | New portal, legacy billing and two integration boundaries |
| Evaluates stack and readiness without assuming versions | Pass | Separates Java deployment, single restore evidence, unknown support and untested Kafka operation |
| Makes trade-offs conditional | Pass | Baseline plus modular, separate-worker and broker options with revision triggers |
| Preserves unknowns and authority | Pass | Sponsor demands are not release approval; no capacity or budget feasibility promise |
| Links experiment to decision | Pass | SOAP ambiguous-outcome/recovery experiment can invalidate the proposed flow; no claimed execution |
| Identifies remaining readiness gaps | Pass | Identity behavior, security, production workload, economics and continuity remain unresolved |

This is one manual/two-skill combined application, not sixteen isolated evaluations. There is no no-skill comparison, multiple-model study or measured uplift. The session was assigned a hypothetical task; no team readiness was observed directly. The verdicts above are coordinator judgments for this response only. Revised catalog entries remain revision-pending-evaluation rather than inheriting the earlier 87-skill results as proof of this revision.

## Actual local experiment and regression evidence

The [timestamp experiment](../../../examples/decision-lab/README.md) executes three algorithms on four shared synthetic traces. Fixed windows admit ten across the boundary trace; sliding-log and token-bucket admit five. On the burst/refill trace, token-bucket admits nine while sliding-log admits five, illustrating distinct policy semantics. These are local algorithm observations only.

Commands run from repository root:

```bash
python3 scripts/rate_limit_poc.py --output /path/to/new-result.json
python3 -m unittest discover -s tests -q
python3 scripts/validate_catalog.py
python3 scripts/check_artifact_bundles.py
git diff --check
```

The 53-test suite includes eight new tests covering interval boundaries, refill, policy difference, invalid inputs, overwrite refusal and copied-folder execution. Catalog and 22 artifact-bundle checks are structural/provenance checks. They do not prove domain correctness. No external provider, database/broker integration, target Java build, production deployment or Kiro activation was tested. All previous sandbox reports are historical snapshots.
