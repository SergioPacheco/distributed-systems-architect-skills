# Educational drafting system context

Status: provisional source-informed context for sponsor, teachers and adjacent integration owners. Question: who uses this system and which external systems exchange data with it? This scope artifact fits because the sponsor's proposed service split and old architecture note do not establish agreed boundaries.

```mermaid
C4Context
  title Educational drafting system — provisional context
  Person(teacher, "Teacher", "Requests and later reviews teaching drafts")
  System(app, "Educational drafting system", "Produces and retains reviewable teaching drafts")
  System_Ext(model, "Model provider", "Generates text; identity and terms unknown")
  System_Ext(email, "Email delivery provider", "Delivers draft-ready notices; implementation unknown")
  Rel(teacher, app, "Submits request and seeks draft/status")
  Rel(app, teacher, "Returns draft; durable receipt/status is proposed")
  Rel(app, model, "Sends prompt and requests generation; protocol unknown")
  Rel(model, app, "Returns generated text; protocol unknown")
  Rel(app, email, "Requests teacher notification; protocol unknown")
  Rel(email, teacher, "Delivers notice; actual delivery unverified")
```

Legend: Person is a human actor; System is the single scoped application; System_Ext is an external dependency, not an asserted separately deployed internal service. Relationships describe data or intent, not verified delivery guarantees. The model and notification client calls are evidenced by `fixture/PlanService.java`; client implementations and hosting are absent. Teacher later review is a fixture requirement, not evidence that a status screen already exists.

Deliberate exclusions: PostgreSQL and Java internals belong to a container/component view. Kafka/microservices and custom curriculum validators are proposals, not deployed integrations. A JMS dependency and undated ActiveMQ claim do not establish a live broker. Annual analytics is a proposed future capability; no external analytics consumer is evidenced. Identity provider, administrative actor and organization directory are unknown and intentionally not invented.

The source sends notification before repository save, contradicting the historical note; a context diagram cannot resolve transaction semantics. Boundary validation with application and provider owners is planned, not performed. Confirm provider contracts, teacher identity/resource ownership, email recipient mapping and any real actor/integration omitted by this excerpt. Revisit this diagram when those boundaries or integrations change, link it from the eventual architecture index and record source revision. No release approval or production observation follows from diagram creation.

Confidence: Medium; source excerpt is incomplete and boundary owners have not reviewed it.
