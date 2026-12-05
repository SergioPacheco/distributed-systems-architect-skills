# Problem brief

Status: provisional. Fictional case analysis prepared for stakeholder review; scope, authority and targets remain unresolved. No production assessment, stakeholder contact, workshop, approval or verification has occurred.

## Problem and intended outcome

Teachers requesting teaching plans report waiting on the current screen and uncertainty about whether a request was received. One teacher reports clicking again and says reviewing a draft later is acceptable if it can be found. The business problem is an unclear submission-to-draft journey: teachers cannot reliably tell what happened or when to return. Repeated clicks may create duplicate work, but neither duplicate generation nor its cost has been established.

The intended outcome is for teachers to understand their request's status and find a usable draft when it is ready, with recovery and support responsibilities understood. Kafka is the sponsor's proposed implementation, not an established requirement or demonstrated remedy. The cause of the reported wait is unknown; screen behavior, application processing, dependency latency and workload need investigation.

The reported current journey is: request a teaching plan → wait on screen → sometimes click again because receipt is unclear. Draft completion and retrieval behavior are unknown. The repeat click is the only supplied workaround. A possible future journey—explicit receipt, visible status, later retrieval—is a proposal, not an accepted design. The sponsor's asserted three-week timeline explains urgency; its business driver and negotiability are unknown.

## Evidence ledger

Dates are not supplied. These are attributed statements in the fictional case, not independently observed system facts.

| ID | Claim | Classification | Source/location | Observed date | Scope and limitation |
|---|---|---|---|---|---|
| E1 | Move teaching-plan generation to Kafka. | Proposal | Case, sponsor quotation | Unknown | Technology request; no comparison or approved design supplied. |
| E2 | Teachers say the current screen makes them wait. | Stakeholder claim | Case, sponsor quotation | Unknown | Reported symptom; no timing, frequency, workload or cause. |
| E3 | New solution is needed in three weeks. | Stakeholder claim | Case, sponsor quotation | Unknown | Asserted deadline; start date, driver and acceptance scope unknown. |
| E4 | Uninterrupted access and no increase in monthly infrastructure spending are wanted. | Stakeholder claim | Case, sponsor quotation | Unknown | Competing aspirations; no service window, budget amount or agreed measurement. |
| E5 | A teacher sometimes clicks again because receipt is unclear. | Stakeholder claim | Case, teacher quotation | Unknown | One attributed account; frequency and duplicate effects unknown. |
| E6 | A teacher can review a draft later if it can be found. | Stakeholder claim | Case, teacher quotation | Unknown | Supports exploring delayed review; not agreement by all teachers or unlimited delay. |
| E7 | Team has four developers and already operates PostgreSQL and ActiveMQ. | Stakeholder claim | Case, delivery-lead quotation | Unknown | Capacity and current technology context; available delivery time and operational fitness unverified. |
| E8 | Peak usage and provider response-time distributions have not been measured. | Stakeholder claim | Case, delivery-lead quotation | Unknown | Workload and dependency evidence unavailable; provider behavior unspecified. |
| E9 | Sponsor has not approved any design. | Stakeholder claim | Case, delivery-lead quotation | Unknown | No approval evidence supplied; formal decision authority also unknown. |
| E10 | There is one application deployment; recovery and on-call ownership must be understood before another runtime is accepted. | Stakeholder claim | Case, operations quotation | Unknown | Deployment topology details unknown; operational acceptance concern, not proof of failure behavior. |
| E11 | No budget figures, baseline latency, incident history, decision-rights policy, approval record or production metrics supplied. | Observation | Case, final paragraph; supplied-input inventory | Unknown | Absence in this input does not establish absence in the organization. |
| P1 | Explore receipt/status/retrieval improvements and alternatives using existing capabilities before selecting technology. | Proposal | This analysis, derived from E2, E5–E8 | Not applicable | Investigation direction only; feasibility not established. |

## People and authority

| Role | Person/team or unknown | Concern | Decision right and evidence |
|---|---|---|---|
| Teachers / affected users | One unnamed teacher; wider population unknown | Waiting, receipt clarity, finding drafts | User evidence E5–E6; acceptance representative and authority unknown. |
| Sponsor | Unnamed | Kafka, deadline, access, infrastructure spend | Positions E1–E4; final scope, funding and risk authority not established by title. |
| Delivery team | Unnamed lead and four developers | Delivery capacity, unknown workload, existing technologies | E7–E9; technical recommendation and implementation ownership proposed, approval authority unknown. |
| Operations | Unnamed | Recovery and on-call responsibility | E10; acceptance conditions stated, formal veto and operational owner unknown. |
| Teaching-plan process owner / funding owner | Unknown | Business acceptance and payment | Must be identified; cannot assume either is the sponsor. |
| System/data owner and security representative | Unknown | Draft ownership, access and data handling | Roles to identify if applicable; no supplied positions or authority. |
| Provider/dependency owner | Unknown | Dependency behavior and recovery | Provider timing mentioned in E8; contract, ownership and escalation unknown. |

## Scope and constraints

Proposed discovery scope: submission feedback, repeat actions, processing status, completion/failure visibility, draft retrieval, dependency timing, workload, support and recovery. Include a bounded delivery scope and acceptance evidence for the asserted three-week milestone.

Excluded from this brief: selecting Kafka or another target stack, approving spending, committing an availability level, promising a three-week implementation, redesigning unrelated teaching functions or claiming a production diagnosis.

Fixed boundaries for this exercise: use the fictional supplied evidence and do not contact stakeholders. Reported current context is four developers, PostgreSQL, ActiveMQ and one application deployment (E7, E10); these are contextual constraints to verify, not proof that they cannot change. Three weeks and unchanged monthly infrastructure spending are sponsor demands (E3–E4), with firmness and accounting boundaries still to confirm. Uninterrupted access is undefined, not an agreed SLO. Operations' recovery/on-call concern must be resolved for any proposed additional runtime (E10).

Dependencies include identifying authorized decision makers, understanding the existing request and storage lifecycle, gathering permitted measurements, confirming provider behavior and defining deployment/support responsibilities. No access is presumed authorized by this document.

No change could leave the reported wait and receipt ambiguity in place; prevalence and business impact remain unknown. A process-only option could explain receipt/retry/retrieval behavior or support escalation if current behavior permits it. It may reduce confusion but cannot be assumed to improve execution time or reliability.

## Outcome measures

All targets below are proposed elicitation directions; no numerical baseline, financial benefit or accepted threshold is supplied.

| Outcome | Baseline evidence or unknown | Proposed target | Measurement method | Owner or unknown |
|---|---|---|---|---|
| Teachers understand submission outcome | E5; frequency unknown | Teachers distinguish received, rejected and uncertain outcomes in representative tasks; acceptance threshold TBD | Observed task sessions; successful interpretations / attempted tasks, reasons for confusion | Teacher representative and process owner, both to confirm |
| Teachers can find completed drafts | E6; current success rate unknown | Find the correct draft after leaving and returning; time threshold TBD | Retrieval success / tasks and elapsed retrieval time under agreed conditions | Process owner unknown |
| Less uncertainty-driven repeat action | E5; no event baseline | Reduce repeats caused by unclear feedback; magnitude TBD after baseline | Repeat actions classified by user intent, correlated with submissions; compare equivalent periods | Delivery measurement owner proposed; business owner unknown |
| Timely usable drafts | E2, E6, E8; distributions unknown | Business-defined completion/failure window TBD | End-to-end completion distribution and completion/failure/pending proportions | Process owner and provider owner unknown |
| Acceptable cost and continuity | E4, E10; budget and incidents unknown | Reconcile service/recovery targets with agreed spending boundary | Infrastructure cost comparison plus task-based availability and recovery evidence | Funding authority and operations owner unknown |

System indicators such as receipt latency, processing backlog and dependency timing support these outcomes; they are not substitutes for teacher comprehension or draft usefulness.

## Assumptions, open questions and next action

Working hypotheses: clearer feedback may help even if generation duration does not change; repeat clicks may generate duplicate work; delayed review may be acceptable to more teachers. None is established. Do not treat asynchronous processing as necessary or sufficient.

Prioritized questions for the next discussion:

1. What teaching activity is blocked, how often, and what constitutes a useful, findable draft? What delay is acceptable during normal and busy periods? Proposed respondents: teacher representative and process owner.
2. Who can approve scope, funding, quality targets and residual operational risk? Who owns the process and ongoing support? Proposed respondents: sponsor and operations; formal authority remains unresolved.
3. What drives the three-week date, when does the period start, and what minimum outcome must be delivered? Which of scope, access expectations, date or spending can change if evidence shows a conflict? Proposed respondent: sponsor with confirmed decision owners.
4. What does a click currently do, what survives failure, how are drafts identified, and where does elapsed time accumulate? What representative usage and dependency evidence can be obtained? Proposed owner: delivery lead, subject to access authorization.
5. What counts as uninterrupted access and infrastructure spending, including transition periods, shared services and dependency costs? What incidents and data loss must be recoverable? Proposed respondents: funding owner and operations.

Next action: review this provisional brief with the identified roles if separately authorized; first establish decision rights and a minimum business outcome, then agree a bounded evidence-gathering plan. Current-state inspection and baseline measurement should precede architecture selection. Readiness is conditional on resolving scope, authority and acceptance targets; no design is ready for approval on the supplied evidence.

# Stakeholder alignment record

Artifact type: alignment proposal. This is discussion preparation, not meeting minutes or consensus.

## Stakeholders and concerns

| Role/person or unknown | Attributed concern | Source | Impact |
|---|---|---|---|
| Sponsor, unnamed | Kafka, three weeks, uninterrupted access, unchanged infrastructure spend | E1–E4 | Potential conflict among delivery, continuity, cost and technology scope. |
| Teacher, unnamed | Receipt uncertainty; later draft review acceptable if findable | E5–E6 | Submission feedback and retrieval merit explicit acceptance criteria. |
| Delivery lead/team | Four developers, existing PostgreSQL/ActiveMQ, missing measurements, no approved design | E7–E9 | Feasibility and estimates remain uncertain. |
| Operations, unnamed | Understand recovery and on-call before another runtime | E10 | Additional operating burden needs explicit ownership and acceptance. |
| Funding, process, data/security and provider owners, unknown | Positions not supplied | Evidence gap | Obtain only relevant representation; do not impute preferences. |

## Decision rights

| Decision | Authority | Assignment status/source | Consulted | Operational owner | Escalation |
|---|---|---|---|---|---|
| Business outcome, scope and deadline | Unknown; sponsor is proposed coordinating contact | Proposed; E3 does not prove authority | Teachers, delivery, process owner | Process owner unknown | Confirm organizational route with sponsor; unresolved |
| Budget boundary and exceptions | Unknown funding authority | Unassigned; E4, E11 | Sponsor, delivery, operations | Cost owner unknown | Funding escalation route unknown |
| Quality targets and residual risk | Unknown business/risk authority | Unassigned | Teachers, operations, data/security, delivery | Support owner unknown | Route and tie-break authority unknown |
| Architecture selection | Unknown approving authority | No approval E9; delivery lead proposed recommender | Operations, relevant system/data/provider owners | Runtime owners TBD | Architecture/business escalation unknown |
| Operational readiness and on-call | Unknown formal acceptance authority | Operations proposed lead for readiness evidence, E10 | Delivery and dependency owners | Named accountable owner TBD | Incident and ownership escalation TBD |

## Conflicts and evidence

| Competing objectives | Alternatives/trade-offs | Missing evidence | Unresolved question |
|---|---|---|---|
| Kafka request versus three-week delivery and existing operational skills | Compare feedback/process changes, changes using current capabilities, and additional runtime; defer broad migration pending evidence | Effort, skills, runtime cost, actual bottleneck | What business need requires Kafka specifically? |
| Uninterrupted access versus unchanged infrastructure spend | Clarify minimum service, investigate resilience within existing capacity, stage scope, or seek an explicitly authorized trade-off | Current availability, failure model, capacity and cost envelope | Which outcome can change if both cannot be demonstrated? |
| Clear immediate response versus eventual draft completion | Explore receipt/status/retrieval independently of generation speed | Current lifecycle, acceptable delay, provider distribution | What must be confirmed immediately, and what may complete later? |
| Additional runtime versus operational acceptance | Retain current footprint or evaluate a new runtime with recovery and staffed support | Recovery evidence, on-call capacity, ownership | Who accepts the operational burden and risk? |

Alternatives for investigation, not recommendations:

- Defer technology change or use process guidance: most reversible in principle; leaves processing behavior unchanged and may leave the problem unresolved. Effort and benefit unknown.
- Improve feedback/status/retrieval using current capabilities where feasible: potentially narrower scope; requires lifecycle, persistence and failure analysis. No assumption that PostgreSQL or ActiveMQ satisfies the scenarios.
- Introduce Kafka or another runtime: may offer capabilities worth comparing only after requirements are known; introduces migration, recovery, support and cost questions. Removal/migration reversibility and total effort need assessment.

No alternative has been scored; unknown costs and quality are not zeros. No weights or compromise have been agreed.

## Proposed agenda and next actions

Proposed participants: sponsor, a representative teacher, delivery lead and operations; identify process/funding authorities first and involve data/security/provider owners only where their decisions are relevant.

1. Confirm the problem and minimum teacher outcome; preserve disagreement and any limits on delayed review.
2. Establish decision rights and the date, cost and service boundaries.
3. Review baseline collection needs and the proposed scenarios below; agree owners and prioritization.
4. Decide what evidence is sufficient for a small reversible improvement or a wider option comparison; defer unsupported technology commitments.
5. Name operational ownership and the next review trigger.

Proposed trigger: reconvene once a representative current journey, measured workload/timing baseline, cost boundary and draft ownership/recovery model are available, or sooner if the asserted deadline requires an explicit scope/risk decision. If conflict blocks progress, refer it to the confirmed accountable authority; until that person is known, ask the sponsor to identify the route rather than inventing a tie-breaker. These are proposed actions; no messages have been sent.

## Proposed decisions

Confirm business acceptance owner, minimum milestone scope, measurement plan, scenario targets, option-comparison criteria and operational owner. None has been made by this analysis.

## Recorded decisions

No decisions or consensus recorded. No approval evidence or meeting record was supplied. The sponsor's technology request does not approve an implementation or any compromise.

# Quality scenario worksheet

Scope and status: proposed. Priorities are analyst-proposed discussion order, based on the stated teacher pain and operations concerns; stakeholders have not ranked or agreed them. No target is an SLO or contractual commitment. All tests are planned and unexecuted.

| ID | Business activity | Stakeholder/source | Priority and status | Stimulus source | Stimulus | Artifact | Environment/workload | Expected response | Measure/target and status | Baseline/source | Verification/owner |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1 | Submit a plan request | Teacher E5; sponsor E2 | P1 proposed | Teacher | Submits valid input once | Submission UI and receipt lifecycle | Healthy service; representative device/network and workload TBD | Display understandable received/rejected/uncertain state; identify a received request for later lookup | Proposed property: no success claim before the agreed acceptance condition; receipt p95 threshold TBD | Unknown; E5 qualitative only | Planned task observation plus instrumented boundary checks; delivery lead proposed technical owner, teacher/process owner approve |
| Q2 | Repeat a request after uncertainty | Teacher E5 | P1 proposed | Teacher or client retry | Repeats an intended single submission after delayed/lost response | Submission and generation lifecycle | Healthy processing with simulated response loss; concurrency TBD | Explain existing/pending result; prevent unintended duplicate effects under an agreed definition | Proposed: at most one logical generation effect for an agreed retry identity/window; distinguish intentional new requests | Unknown; duplicates not established | Planned retry/concurrency/fault tests; delivery owner proposed; feasibility depends on identity and dependency behavior |
| Q3 | Find and review a draft later | Teacher E6 | P1 proposed | Returning teacher | Leaves then returns to a completed request | Draft list/detail and ownership metadata | Healthy service; agreed retention period, dataset and user sessions TBD | Locate the correct draft with clear completion/failure state | Proposed: retrieval tasks succeed; task-success threshold and retrieval p95 TBD | Unknown | Planned representative usability tasks and identity checks; process owner unknown, delivery verification proposed |
| Q4 | Generate during normal operation | Sponsor E2; teacher E6; delivery E8 | P2 proposed | Teacher requests / provider responses | Valid request enters processing | End-to-end generation lifecycle and dependency | Healthy dependency; workload profile and payload sizes TBD | Complete a usable draft or expose actionable failure without indefinite ambiguous status | Proposed: end-to-end p95 and completion/failure window TBD; separately report failure and pending rates | Unknown; no provider distribution E8 | Planned instrumented representative workload test; delivery lead proposed, provider/business target owners unknown |
| Q5 | Continue during dependency slowdown/outage | Delivery E8; operations E10 | P1 proposed | Provider dependency | Slow responses, timeout or outage | Processing status and submission/retrieval functions | Specified dependency fault, duration and arrival rate TBD | Keep request state truthful; expose delay/failure, apply bounded retry behavior; preserve existing draft access where feasible | Proposed: no falsely completed requests; delay notice, retry bounds, accepted load and unaffected-service targets TBD | Unknown; no incident evidence | Planned fault injection in permitted test environment; delivery/operations owners to confirm; provider semantics may limit guarantees |
| Q6 | Recover after application process restart | Operations E10; sponsor E4 | P1 proposed | Application process failure | Process stops after receipt and before draft publication | Accepted requests and drafts | Application restart only; data services assumed available for this scenario; workload TBD | Reconcile accepted/in-progress work; expose final status without silent loss or duplicate effects | Proposed RTO/RPO TBD for accepted requests/drafts at agreed acceptance boundary; reconcile every test request | Unknown | Planned stop/restart test and record reconciliation; operations owner unknown, delivery assists; persistence behavior unverified |
| Q7 | Recover after application host/deployment loss | Operations E10; sponsor E4 | P2 proposed | Infrastructure failure | Application host becomes unavailable | Teacher-facing service and request state | Host/deployment loss; PostgreSQL/ActiveMQ availability explicitly specified in test; topology unknown | Restore defined critical functions and reconcile affected requests | Proposed task-level recovery time and accepted-data loss limits TBD for this fault; no regional guarantee | Unknown | Planned recovery exercise after topology review; operations owner TBD; replacement capacity/cost unresolved |
| Q8 | Recover from database loss | Operations E10; existing PostgreSQL E7 | P2 proposed | Database failure/disaster | Loss of primary database data/service | Requests, draft content and ownership records | Database disaster with defined backup and dependency assumptions TBD | Restore agreed data boundary and reconcile any externally completed work | Proposed database-disaster RTO/RPO TBD, separately from Q6–Q7 | Unknown; backup history not supplied | Planned restore/reconciliation exercise; data and operations owners unknown; backup and provider replay feasibility unknown |
| Q9 | Access a draft under correct ownership | Derived concern; teacher retrieval E6 | P2 proposed; relevance to confirm | Authenticated teacher | Requests own or another teacher's draft identifier | Draft/status authorization | Normal and guessed/direct identifiers, including later retrieval; tenancy rules TBD | Permit authorized access and reject unauthorized access without draft disclosure | Proposed checkable property: no access outside agreed authorization policy; policy and scope need owner approval | Unknown; no security requirements supplied | Planned positive/negative authorization tests; data/security owner unknown; does not establish universal security |

## Measurement definitions

Proposed measurement protocol, subject to feasibility and owner agreement:

- Receipt latency starts at the user's submit action and ends when the receipt state is visible. Server receipt/acceptance timings are separate spans. Define the durable acceptance condition before testing Q1 and recovery; an HTTP response alone is not assumed to establish it.
- Queue wait, if a queue exists in an investigated option, starts at accepted enqueue and ends at processing start. Processing time and provider response time are separate spans. End-to-end completion starts at the initial submit action and ends at a persisted, retrievable usable draft. Record failure latency separately. None of these boundaries prescribes a broker.
- Report p95 only for the explicitly stated population, sample count and complete observation window. For success-only completion latency, label it accordingly and separately report failed/total accepted, completed/total accepted and pending/total accepted at a defined cutoff. Include timeouts, rejections and uncertain receipts in their own request-attempt categories; do not hide them by excluding unsuccessful calls.
- Establish workload from representative arrival patterns, concurrent requests, input sizes and dependency behavior; peak is unknown. Agree test duration, observation window and treatment of warm-up, maintenance, cancellations and invalid input before execution. There are no agreed exclusions or invented load values.
- Correlate attempts to logical requests under a user-approved retry definition. Q2's denominator is logical submissions, while receipt/rejection measurements use attempts; intentional regeneration must remain possible. Dependency-side duplicate effects and application-side records both require inspection.
- For retrieval, record correct-draft retrievals / attempted tasks and elapsed time from opening the agreed entry point to viewing the correct draft; describe device, network, dataset, retention age and participant population.
- Define task availability by eligible task attempts succeeding within the agreed task threshold / all eligible task attempts in a specified service window. Separately observe submission, status and draft retrieval; accepting work does not mean generation is available. The sponsor must clarify maintenance, dependency failures and the intended meaning of uninterrupted access.
- For each recovery scenario define failure start, detection time and restoration criterion; measure time from fault onset until the defined functions and reconciliation criteria are met. Define RPO against lost accepted requests and draft records relative to that fault and acceptance boundary, including attachments/metadata if in scope. Q6, Q7 and Q8 require distinct RTO/RPO decisions. Region loss is not characterized and no regional recovery commitment is proposed.
- Compare monthly infrastructure spending against a confirmed equivalent baseline, including agreed hosting, broker, storage, backup, monitoring, dependency and transition costs. Record development/on-call effort separately so unchanged infrastructure cost is not misrepresented as unchanged total cost. No monetary baseline or accepted cost target is available.

## Conflicts and open decisions

| Scenario IDs | Conflict | Alternatives to investigate | Decision owner or unknown | Missing evidence |
|---|---|---|---|---|
| Q1, Q2, Q6 | Fast receipt versus durable acceptance and duplicate control | Define receipt states and acceptance boundary; examine current lifecycle and feasible retry identity | Business acceptance and technical authority unknown | Persistence behavior, network/retry semantics and provider effects |
| Q3, Q4, Q5 | Later review versus acceptable delay and freshness | Agree status, expiry, failure and retry expectations | Process owner unknown; teacher consulted | Teacher tolerance, provider timing and draft usefulness criteria |
| Q5–Q8 | Continuity/recovery versus cost and delivery date | Narrow critical functions, stage scope, examine existing recovery or cost exceptions | Funding/risk authorities unknown | Topology, backups, incident model, recovery staffing and cost |
| Q1–Q9 | Quality evidence and operational readiness versus three weeks | Define a smaller accepted milestone; defer wider change if necessary | Scope/deadline authority unknown | Actual capacity, delivery estimate and nonnegotiable acceptance criteria |
| Q3, Q9 | Findability versus access controls | Provide usable authorized lookup with explicit ownership rules | Data/process authorities unknown | Authorization and retention policy |

## Agreement evidence and handoff

No agreed targets, stakeholder prioritization or verification results were supplied. Proposed owners are not assignments. Carry evidence IDs, measurement definitions and unresolved authority into current-state investigation, architecture option comparison and NFR-to-architecture mapping. Do not infer that any technology meets these scenarios until analysis and verification support it. This is lightweight discovery preparation; no formal quality workshop has been conducted.

Confidence: High that this accurately distinguishes the supplied claims from proposals and missing evidence. Feasibility, business impact, numerical targets and stakeholder agreement remain undetermined because the case provides no measurements or approvals.
