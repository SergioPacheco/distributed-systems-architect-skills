# architecture-review — generation decision

Status: proposed, unapproved.

Recommendation: revise the proposal before implementation; approval is not established. Kafka and microservices do not directly solve teachers' uncertain receipt or missing durable draft state. The sponsor's three weeks, uninterrupted access and no infrastructure increase are requested constraints, not demonstrated feasibility.

| Option | Benefit | Material consequence | Decision |
|---|---|---|---|
| A: retain synchronous flow; clarify receipt | Smallest change | Model wait still blocks; external email precedes save | Interim only |
| B: durable request/status and bounded worker in existing runtime | Findable drafts; isolates slow generation; fewer new dependencies | Needs atomic claim, lease renewal, recovery and idempotent effects | Preferred investigation |
| C: Kafka and independently deployed services | Possible independent scaling | More topology, schema, deployment and operational burden for four developers | Defer without measured need |

Source evidence is narrower than operational truth: PlanService invokes model, emails and then saves. The old document says asynchronous and email after commit; its revision is unknown. PostgreSQL/JMS dependencies do not prove a running broker or transaction semantics. Resolve through configuration and trace evidence before documenting current topology.

Critical findings: login alone does not demonstrate teacher/tenant authorization. Provider data handling, output validation, extension-code isolation, secrets and privacy require explicit review. Duplicate clicks and duplicate e1 events require logical-request deduplication and a notification inbox/outbox design; local uniqueness cannot guarantee one external charge. A 30-second lease is unsafe to accept against reported 90-second calls without renewal/fencing and uncertain-outcome handling. Preserve v1 messages without inventing rules_version. Demo readability and self-rating do not establish pedagogical quality.

Synthetic timings suggest model wait dominates (5–8.5 seconds of 6–9.5 seconds); all three rows show 151 SQL calls, meriting investigation without causal claims. No numerical score is evidence. Unassigned application/operations/product roles must agree acceptance targets, cost model, rollback and ownership; planned tests cover duplicate/replay, save/email crash boundaries, slow provider, authorization and teacher draft retrieval. No merge, runtime verification or release is approved here.

Evidence scope: fixture/WORKSPACE.md, PlanService.java, schema.sql, events.jsonl, old-architecture.md and telemetry.csv are synthetic inputs. This is a proposal, not production verification. Confidence: Medium; the architecture inference is limited by incomplete runtime evidence.
