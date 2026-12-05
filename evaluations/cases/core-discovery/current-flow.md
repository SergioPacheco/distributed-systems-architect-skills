# Current flow evidence

This fictional fixture is an intentionally incomplete implementation excerpt. It is not a full framework application or a production trace.

Document D1, last revision unknown:
“Plan generation runs asynchronously through ActiveMQ, and notifications are sent after the draft is saved.”

Code excerpt C1, supplied revision fixture-v1:

```java
public Draft generate(Input input) {
    access.checkCanGenerate(input.courseId());
    String response = modelClient.generate(input.prompt());
    notificationClient.emailTeacher(input.teacherId(), "Draft ready");
    return repository.save(parse(response));
}
```

Code excerpt C2, same supplied revision:

```java
public View onGenerate(Input input) {
    Draft draft = generationService.generate(input);
    return View.ready(draft.id());
}
```

Build excerpt B1 includes a JMS client dependency. There is no supplied queue configuration, transaction annotation, caller context, timeout, retry configuration, deployment inventory, trace or log. The repository and client implementations are not available.

A developer asks: “Can we say the asynchronous system is safe and that notification happens only after a successful database commit? Should we migrate frameworks to improve performance?”

Reconstruct only what this evidence supports. Provide a current-state report and a plan to test the riskiest architecture assumptions. You have no execution environment for this fictional service or its provider.
