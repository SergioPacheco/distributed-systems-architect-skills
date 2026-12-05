# Annual curriculum reporting pipeline
Status: proposed design; batch fits annual reporting, not automatically interactive generation.

WORKSPACE.md requests annual curriculum/outcome reports from records and unstructured attachments. Volume, retention, privacy and deadlines are unknown; neither a warehouse nor Kafka is justified yet. Prefer a bounded PostgreSQL/read-snapshot prototype and compare its operational impact with a separate store after measurements.

| Stage | Durable contract and recovery |
|---|---|
| Extract | Immutable manifest of source record IDs/revisions and authorized attachment references for one reporting cutoff |
| Validate | Typed records plus explicit rejection reasons; quarantine malformed attachments without silently counting them as valid |
| Transform | Versioned curriculum mappings and aggregates keyed by institution/year/source revision |
| Load | Upsert into report_run staging tables; unique run/partition/business keys prevent duplicate totals |
| Publish | Reconcile expected partitions, counts and quality checks, then atomically switch the visible report-version pointer |

Propose partitions by organization and reporting year, subdividing by stable source-ID range only if size warrants. Store run ID, source watermark, transformation revision, partition, stage, attempt and completion checksum. Checkpoint only after the stage output commits; retries read the same input snapshot. Bound concurrency and atomically claim partitions with fencing tokens so an expired worker cannot publish over its successor.

An attachment rejection may make a report incomplete. Publish only under an explicitly agreed completeness policy, displaying excluded counts; otherwise keep the previous complete report available. Avoid interpreting missing outcomes as zero. Isolate tenant data and restrict attachment processing privileges; retention/deletion rules need agreement.

Backfills reuse the same manifest, validation and transforms with a new run ID and explicit reporting cutoff, preserving lineage. No blind append or separate correction script. Instrument stage duration, input/output/reject counts, backlog and reconciliation differences. Stage budgets and completion deadline remain proposed for elicitation, not invented SLAs.

Planned checks: crash after checkpoint/output boundaries, replay a partition twice, overlap two runs, poison attachment and failed atomic publish; compare totals against known source records. None executed. Owner assignments and source consistency guarantees remain unresolved. The current three telemetry rows concern generation, not annual report sizing. Confidence: Medium because reporting requirements are incomplete.
