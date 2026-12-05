# C4 views — coordinating-assistant resumed application

Status: provisional synthetic current-state views, not verified deployed architecture. Sources: fixture/WORKSPACE.md, PlanService.java, schema.sql and old-architecture.md.

## Context: who uses the system and what surrounds it?

Audience: teachers, product and integration owners. [Context source](docs/architecture/diagrams/context.mmd) shows the application as one system and model/email integration boundaries. It does not expose database internals at context level.

## Container: what runnable/data boundaries are evidenced?

Audience: engineering/operations. [Container source](docs/architecture/diagrams/container.mmd) maps the Java application and schema fixture to their logical scope. The persisted database connection, deployment instances, protocols, broker and transactions have not been inspected. No Kafka or ActiveMQ node is drawn merely because a sponsor proposes Kafka or a JMS dependency exists.

## Component: what does this source flow actually coordinate?

Audience: implementation reviewers. [Generation component source](docs/architecture/diagrams/component-generation.mmd) zooms only into the application container. Access, provider, email and repository are code boundaries; separate deployment is not implied. The source invokes email before save; neither save nor document text proves commit ordering. A target outbox/worker is a separate proposal and is not mixed into this current-state view.

Legend: Person is a human actor; System_Ext is an external integration; Container is a runnable application boundary; ContainerDb represents a persistence/schema boundary; Component is a source responsibility inside the application. Relationship labels state invocation/evidence limits. The views cross-reference the same application scope. Code-level class diagrams add no value with an incomplete method and are omitted. Mermaid source is produced, but no rendering/production discovery tool was executed. Reconcile the stale architecture claim against full source and runtime before calling these deployed diagrams.
