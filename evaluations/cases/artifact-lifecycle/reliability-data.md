# Reliability and data case

Fictional exercise. Product wants a teacher to submit generation, return later and review a draft. No quality targets or architecture design has been approved.

Proposed design: PostgreSQL stores requests. A publisher writes request state, then sends a message, then marks sent. A worker calls a paid external model and saves one draft per request. ActiveMQ is reportedly already operated; no broker config or provider contract is supplied. A proposed 30-second lease is shorter than some reported 90-second provider calls. No measurements establish those values. An old worker may return after its lease was reclaimed. A sponsor says a unique draft constraint guarantees one model charge; assess that statement.

There are historic PlanCompleted v1 messages without rules_version. New readers expect that field. Some consumers also send teacher emails. A team wants to replay history and rename a populated status column while old application instances still run. Database version, data volume, lock timings, schemas and test environment are not supplied.

Produce the five requested artifact types using the local scripts. Preserve uncertainty and describe safe investigation, migration and recovery plans. Do not execute provider, broker or database operations. All test execution claims about the application must remain unexecuted.
