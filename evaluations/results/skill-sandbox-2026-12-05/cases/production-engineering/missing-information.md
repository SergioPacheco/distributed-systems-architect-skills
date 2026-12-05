# Readiness discovery

Status: provisional; only the separate sentence “Make our system fast, secure and scalable” is available. No facts from the normal fixture apply here.

There is no code, workload, operating context or approved release criterion.

Useful output now: a readiness evidence checklist and proposed measurement plan; no production readiness verdict. Treat performance, security and scalability as separate user outcomes: define the operation, data/access boundary, expected demand, failure conditions and measurement window before choosing machinery. Establish the current baseline before claiming an improvement. Security requires explicit assets and authorization expectations as well as a performance metric.

Highest-value questions: Which user journeys fail today and what measurements exist? What SLO, budget, RTO/RPO and cost limits are authorized? How are deploy/rollback/restore handled? Who operates and accepts a release?

Proposed next step is a bounded discovery session and collection of an authorized, representative sample or system description. Record every received fact with source/revision, distinguish requested targets from accepted ones, and list the accountable decision role without assigning an absent person. Compare a minimal change against structural alternatives only when the evidence identifies a real problem. Budget, constraints and approval authority remain unresolved.

Verification is planned only: define a reproducible check for each agreed outcome, expected result and limitations; preserve failures and missing evidence. No command, benchmark, security test, approval or production observation has occurred. A completed proposal is not a completed system change. No external actions are needed for this provisional response.

Confidence: Low for any design recommendation; essential inputs are absent.
