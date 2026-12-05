# Consistency decision: retain local transaction boundary
Status: proposed no-go for a distributed saga in the supplied architecture.

There is no evidence of independently owned service databases. PostgreSQL and a JMS dependency do not prove deployed services or a broker. A saga would add persistent coordination and compensation burden without an established cross-service transaction. Prefer local request/draft transactions and durable post-commit notification work.

| Step | Boundary / idempotency | Failure or compensation |
|---|---|---|
| Accept request | Proposed request identity plus authorized owner in PostgreSQL | Roll back local acceptance if commit fails |
| Generate content | External model invocation, stable attempt identity proposed | Ambiguous timeout needs reconciliation; cancellation/refund support unknown |
| Persist draft and notification intent | Proposed single database transaction; supplied draft request uniqueness helps only local rows | Rollback before commit; retry after committed result loads same draft |
| Send notification | External email after committed draft | Email cannot be unsent; duplicate prevention and provider reconciliation required |

An email retry is not a compensating transaction. Do not claim exactly-once billing/email from a database uniqueness constraint. A proposed 30-second lease may expire during reported 90-second calls; use measured deadlines, renewal and fencing, but fencing local commits cannot cancel an external provider effect.

```mermaid
sequenceDiagram
 participant T as Teacher
 participant A as Application
 participant D as PostgreSQL
 participant P as Provider
 T->>A: Submit stable request identity
 A->>D: Commit pending request
 A->>P: Generate using attempt identity
 alt Result available
  P-->>A: Content
  A->>D: Commit draft and notification intent
  A-->>T: Ready status
 else Ambiguous provider outcome
  A->>D: Persist reconciliation-needed status
  A-->>T: Pending investigation
 end
```

This is the recommended workflow, not an implemented saga. If independent databases later become necessary, prefer explicit durable orchestration for this small team: pending → generating → persisted → notified, plus retry/reconciliation/manual-review states. Every forward/compensation attempt needs an idempotency key and durable result; no provider undo is assumed. Compensation failure should quarantine and alert an agreed owner, still unassigned.

Planned checks: lost provider response, failed save, crash after send, repeated e1 and failed recovery. None executed. No genuine compensation path can be specified until reversible provider operations exist; this is a reason to reject the premise, not invent one. Confidence: High on present fit.
