# Proposed disaster recovery plan
Planning fits the absence of recovery evidence; a costly active-active deployment is not justified. No topology, approved RTO/RPO or restore result exists.

| Candidate tier | Business impact and target | Conditional posture |
|---|---|---|
| Durable requests/drafts | Findability matters; maximum outage and loss unknown | PostgreSQL backup/PITR investigation before choosing cold, pilot-light or standby |
| Generation workers/model integration | Can potentially resume after persistence; provider success may be ambiguous | Recover queued intents only after fencing old workers and reconciling external outcomes |
| Annual reports/attachments | Rebuildability and legal retention unknown | Back up authoritative attachments; rebuild projections only if sources survive |

Sponsor asks uninterrupted access and no infrastructure cost increase; neither establishes recovery targets nor authority to accept risk. Compare restore-only baseline cost against measured recovery duration before proposing warm standby. Replication copies corruption and cannot replace retained backups. Propose encrypted, immutable, separately controlled backups with retention exceeding corruption-detection delay; actual days and key custody require agreement.

Proposed runbook, not executed: (1) authorized incident lead confirms disaster scope and write authority; identity unknown. (2) fence old writers, suspend email/model dispatch and preserve logs. (3) select known-clean restore point; provision isolated database and restore snapshot plus WAL when configured. (4) validate row counts, draft/request relationships, keys and authorization before resuming workers. (5) reconcile provider outcomes and dedup records, then route traffic with documented DNS/certificate changes. (6) monitor user journeys and record recovery clock and recovered transaction watermark. Stop if data integrity or exclusive writer authority is uncertain.

Failback: keep one writer, export and reconcile DR-period writes, validate the primary, fence DR writes and cut over; never merge conflicting data blindly. DNS, credentials, CI artifacts, mail/model providers and backup decryption keys are external dependencies to inventory.

Propose an isolated restore rehearsal after owners and objectives are confirmed, then a risk-based recurring cadence. Measure achieved RTO/RPO against accepted targets; no drill occurred. Confidence: Medium; recovery capability remains unverified.
