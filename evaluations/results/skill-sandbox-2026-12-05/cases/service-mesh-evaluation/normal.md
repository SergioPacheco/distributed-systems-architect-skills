# Service mesh evaluation
Status: no-go now; revisit only with measured east-west needs.

Four developers maintain a Java application. The fixture establishes neither multiple deployed services nor a dedicated platform owner. Model waits and repeated SQL statements are supplied; inconsistent inter-service traffic policy is not. Service-count shortcuts in the skill are heuristics, not evidence that a specific count makes adoption safe.

| Capability | Evidence today | Mesh versus proportionate alternative |
|---|---|---|
| mTLS/service identity | Topology and transport requirements unknown | Mesh could automate identity; inventory connections and use managed/endpoint TLS where sufficient |
| Retry/timeout policy | Provider semantics and billing unknown | Application policy must understand request identity; mesh retries may duplicate paid effects |
| Canary traffic | No service fleet or routing problem supplied | Existing deployment routing/feature switch may suffice; first discover deployment system |
| Uniform telemetry | Three synthetic request rows only | Instrument application/provider/SQL boundaries before proxy infrastructure |
| Authorization | Only login check shown | Neither mesh mTLS nor transport identity proves organization-level draft access |

No product selected: choosing Istio, Linkerd or another implementation now would fabricate constraints. Cost comparison must include control-plane ownership, upgrades, certificate rotation, CPU/memory, proxy latency, failure debugging and on-call training. Zero infrastructure cost increase cannot be promised without a baseline and capacity measurements.

Prioritize receipt/status clarity, persistence-before-notification design and idempotent recovery. A JMS library does not establish broker topology or justify mesh adoption. The old document and source disagree about asynchronous behavior; inspect deployment/configuration only when available.

Conditional pilot plan if later justified: choose an isolated noncritical service pair, establish no-mesh baseline, set agreed latency/error/resource/identity targets before trial, rehearse policy/certificate/control-plane failures, then expand only after evidence and accountable ownership. Rollback removes pilot routing/injection through the deployment mechanism while maintaining compatible authentication; never weaken access controls accidentally. No pilot or production measurement occurred.

Open decisions: actual east-west graph, security obligations, operational staffing, supported platform and cost cap. Companion skills are not installed here; their content is not assumed. Evidence would change the decision if many heterogeneous services have recurring measured policy drift and an owned operational plan outperforms libraries/gateway alternatives. Confidence: High that current evidence does not warrant adoption.
