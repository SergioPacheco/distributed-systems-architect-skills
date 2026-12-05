# Deployment and Connectivity Design — domain reference

## Decision and review questions

### 1

Map logical components to concrete deployable units and environments; distinguish desired topology from observed infrastructure.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 2

Describe ingress/egress, protocols, DNS, certificates, identities, secrets, ports and trust boundaries, including external dependencies and failure domains.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 3

Derive resource budgets and placement from actual load and recovery requirements; mark unmeasured sizing as a proposed experiment.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 4

Define health/readiness behavior, dependency outages, configuration rollout and backward compatibility. A healthy process is not proof of available business functions.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

### 5

Plan connectivity, credential rotation and failure-domain tests plus rollout/rollback ownership; keep actual network and production changes separately authorized.

Review question: what evidence supports this part, what remains proposed, and what observation could invalidate it?

## Artifact field guide

### Deployment units

Record unit, environment, dependencies, failure_domain. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Connectivity and identity matrix

Record from, to, protocol, identity_and_controls. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

### Operational readiness

Record condition, behavior, verification, owner. Attach evidence IDs and identify unknown or proposed values rather than inventing answers.

## Critical failures to reject

- Unsupported approval, executed-test or production-readiness claims.
- Conflating a local record with an atomic external effect.
- Omitting ownership, rollback limits or a verification method where they affect the decision.
- Replacing evidence with a score, framework preference or unchecked assumption.

## Technical references

Consult the relevant version of primary documentation before implementation. These links support investigation; the original procedure above is repository-authored, not a reproduction or certification of these sources. Checked for planning on 2026-12-05.

- https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- https://arc42.org/overview/

## Topology input example

See [the topology JSON example](../assets/topology-example.json) and [rendered view](../assets/topology-example.md). Keep observed, inferred and proposed edges distinct. The graph script does not check network connectivity or verify deployment state.
