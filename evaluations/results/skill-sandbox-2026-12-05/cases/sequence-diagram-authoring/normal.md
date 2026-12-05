# Actual generate call sequence

Status: static source model; runtime protocols, transaction configuration and deployment version are unavailable. Scenario: generate(Input) after the caller has supplied input. Preconditions are assumptions: checkLoggedIn returns normally and model.generate returns a response. Participant client calls are drawn as synchronous method invocations because the source assigns/uses returns; remote execution internals remain unknown.

```mermaid
sequenceDiagram
 participant S as PlanService.generate
 participant A as Access
 participant M as ModelClient
 participant N as NotificationClient
 participant R as Repository
 activate S
 S->>A: checkLoggedIn()
 A-->>S: normal return assumed
 S->>M: generate(input.prompt())
 activate M
 M-->>S: response
 deactivate M
 S->>N: emailTeacher(input.teacherId(), Draft ready)
 N-->>S: normal return assumed
 S->>S: parse(response)
 alt parse returns Draft
   S->>R: save(parsed Draft)
   alt save returns
     R-->>S: saved Draft
     Note over S,R: Return does not establish transaction commit
   else save fails
     R-->>S: failure
     Note over S,N: Email effect may already exist; recovery absent
   end
 else parse fails
   Note over S,R: save is not invoked; email was called already
 end
 deactivate S
```

The happy path returns repository.save's Draft. The failure paths are conditional possibilities, not observed exceptions or implemented compensation. If login fails, later calls are not reached; if model generation fails, notification/save are not reached. If notification succeeds externally but its response is lost, the excerpt supplies no safe retry or reconciliation mechanism. It also supplies no timeout values, retry loops or async publish, so none is invented in the diagram.

PlanService.java is the source for every call label and ordering edge. old-architecture.md claims asynchronous generation and email after successful commit, contradicting this excerpt's visible email-before-save order. Neither source proves deployed commit timing or current topology. events.jsonl provides historic duplicate messages, but no connection from this method to a broker is evidenced; a queue is therefore absent from this current-state diagram.

Next inspect client implementations, caller transaction boundary and deployed revision; then compare traces for success, parse failure, save failure and notification ambiguity. This is a useful review artifact, not a successful runtime test, approved design or committed diagram in version control. No Git operation or rendering service was used.

Confidence: High for local source ordering; limited for unobserved runtime behavior.
