# vendor-lock-in-risk-assessment

Status: proposed analysis of synthetic local evidence.

Proposed model-provider dependency assessment. The skill fits the external model boundary, but provider identity, prices, terms, retention, billing and idempotency are unknown. Switching cost and probability of needing to switch are separate uncertainties; no vendor instability can be inferred.

| Exposure | Known / unknown | Proposed exit mitigation |
|---|---|---|
| API/interface | modelClient.generate exists; implementation absent | Core-owned GenerateCandidate port; preserve structured failures and usage metadata |
| Data | Prompts/results may be processed externally; export and retention unknown | Inventory data flows, minimize personal data; require documented deletion/export evidence |
| Operational | Credentials, quotas and monitoring unavailable | Version provider configuration and operational runbook; test substitute configuration |
| Contract/pricing | Billing, commitments and exit penalties unknown | Obtain actual terms and renewal date before acceptance |

Planning-only estimate, not a quote or measured commitment: one provider adapter and response normalization 1–2 engineer-weeks; matched-input regression/evaluation 1–3; configuration/operational transition 0.5–1; total 2.5–6 engineer-weeks before any unknown data migration or contractual work. Assumptions: only one simple integration, reusable evaluation cases and equivalent replacement capability. If false, re-estimate. Egress fees, penalties and downtime cannot be priced. A credible total is presently unavailable.

Do not build a universal multi-provider framework merely to eliminate all lock-in. A narrow port is lower overhead; portability of APIs does not imply equivalent pedagogical quality, privacy or model behavior. Conversely, self-hosting adds capacity, security and model maintenance costs; no evidence establishes that it is cheaper.

Exit sequence: inventory persisted prompts/results/identifiers; verify rights and usable exports; evaluate replacement with matched versions and human review; route a controlled cohort; drain outstanding attempts; reconcile unknown calls/billing; remove old credentials only after completion and retention obligations. Avoid dual live generation during shadow comparisons unless duplicate charges are explicitly acceptable.

Propose review before renewal/signature and on retention, pricing, quality or service changes; calendar date awaits real renewal date and accountable owner. Procurement/security/application owners remain unassigned. No contract was accepted, export tested or vendor contacted. Adjacent buy/hexagonal skills are absent locally; this record is self-contained.

Confidence: Medium; incomplete source/configuration and no production evidence.
