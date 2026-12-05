# Architecture topology view

This view renders supplied relationships; it does not inspect infrastructure or verify the evidence.

```mermaid
flowchart TD
  Teacher["Teacher UI"]
  App["Application"]
  DB["PostgreSQL"]
  Broker["Broker"]
  Worker["Generation worker"]
  Teacher -->|"proposed: request and status"| App
  App -->|"proposed: durable request and outbox"| DB
  App -->|"proposed: publish after commit"| Broker
  Broker -->|"proposed: deliver work"| Worker
  Worker -->|"proposed: claim and persist result"| DB
```

## Relationship basis

- Teacher to App: proposed; evidence P1.
- App to DB: proposed; evidence P1.
- App to Broker: proposed; evidence P1.
- Broker to Worker: proposed; evidence P1.
- Worker to DB: proposed; evidence P1.

## Supplied evidence descriptions

```json
{
  "P1": "Fictional proposed teaching-plan topology, not an observed deployment. Provider interaction is outside this bounded view."
}
```
