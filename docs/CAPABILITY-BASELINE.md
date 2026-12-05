# Architecture capability baseline

Static assessment only. All 16 capabilities remain partial; no behavioral or Kiro validation is claimed.

| Capability | Priority | Supporting skills | Status | Expected output |
|---|---|---|---|---|
| CAP-01 — Business problem and stakeholder alignment | P0 | 3 | partial | Problem brief and decision ownership |
| CAP-02 — Evidence-led current-state discovery | P0 | 5 | partial | Current-state model and uncertainty log |
| CAP-03 — Quality requirements and constraints | P0 | 2 | partial | Quality scenarios and requirement-to-verification matrix |
| CAP-04 — Domain and responsibility boundaries | P0 | 7 | partial | Domain map and ownership boundaries |
| CAP-05 — Options and architectural decisions | P0 | 6 | partial | Options matrix and agreed ADR |
| CAP-06 — Distributed correctness and failure semantics | P0 | 10 | partial | Failure/concurrency matrix and recovery contract |
| CAP-07 — Data and contract evolution | P1 | 9 | partial | Data lifecycle and compatibility plan |
| CAP-08 — Security and data protection | P0 | 4 | partial | Threat model and control evidence |
| CAP-09 — Risk experiments and validation | P0 | 5 | partial | Hypothesis, representative experiment and actual result |
| CAP-10 — Deployment topology and capacity | P1 | 7 | partial | Runtime topology and capacity model |
| CAP-11 — Implementation and migration | P1 | 8 | partial | Staged delivery and rollback plan |
| CAP-12 — Operations and outcome review | P0 | 6 | partial | SLOs, runbooks, recovery drills and outcome review |
| CAP-13 — Cost, vendors and technical evolution | P1 | 4 | partial | Cost model, exit strategy and evolution roadmap |
| CAP-14 — Communication and governance | P1 | 4 | partial | Stakeholder presentation and exception records |
| CAP-15 — Cross-system and organizational coordination | P2 | 4 | partial | Solution dependency and capability roadmap |
| CAP-16 — AI system architecture | P1 | 3 | partial | Evaluation protocol and operational controls |

## Next implementation batch

1. Discovery and stakeholder alignment: CAP-01 and CAP-02.
2. Quality elicitation and hypothesis validation: CAP-03 and CAP-09.
3. Durable publication and worker recovery: CAP-06.
4. Outcome verification: CAP-12.

Existing imports are candidate guidance. Importing more folders has not closed these gaps. The next batch must add or adapt procedures only after reviewing overlap and define evaluation tasks before declaring coverage.
