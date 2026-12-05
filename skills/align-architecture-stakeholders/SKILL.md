---
name: align-architecture-stakeholders
description: Clarify stakeholders, decision rights, conflicting goals and unresolved architecture trade-offs. Use
  for architecture workshops, cross-team decisions, competing cost/availability targets, review preparation, or
  disagreement about scope and responsibility.
---

## Collection usage contract

Read [the local usage contract](references/usage-contract.md) before applying this skill in this collection. It governs workflow integration: proportional effort, task-authorized actions, missing evidence/dependencies, and honest output status. Treat upstream numeric shortcuts and review scores as heuristics, not universal requirements or independent approval authority.

# Align Architecture Stakeholders

## Inputs and boundaries

Use a problem brief, attributed stakeholder positions, constraints and any existing decision-rights policy. If no meeting or approval occurred, produce preparation or a proposal, never fabricated minutes or consensus. This skill does not authorize contacting people, approving a budget, or accepting organizational risk.

## Procedure

1. Identify affected business users, sponsor, delivery team, system/data owners, operations, security and external dependencies. Tailor the list to scope; do not manufacture a committee for a small decision.
2. Record each position with its source. Distinguish a requirement from a preference and an asserted deadline from a confirmed constraint. Preserve disagreement.
3. Create a decision-rights table: decision, accountable authority, consulted parties, operational owner, escalation route and source. Mark proposed assignments as proposed; do not infer authority from a job title alone.
4. Translate disagreement into competing objectives and measurable scenarios. Ask what trade-off each option imposes on each stakeholder. Avoid scoring unknown quantities as zero or selecting weights without agreement.
5. Prepare a small set of alternatives, including defer/no change where viable. State missing evidence, irreversibility, costs and risks. Send technical option comparison to the appropriate design workflow when analysis is insufficient.
6. Propose a review agenda with focused decision questions, necessary evidence, participants and unresolved assumptions. Draft questions or messages only; do not send them without authorization.
7. If actual meeting notes or explicit approval are supplied, record who decided what, scope, conditions, dissent, date and source. Partial approval does not mean approval of the entire solution. If absent, label the artifact `alignment proposal`.
8. Define the next review trigger and escalation for blocked trade-offs. Do not resolve an organizational conflict by pretending a technical mechanism eliminates it.

## Required output

Use [the alignment record](references/output-template.md). Include stakeholder concerns, decision rights, conflict table, evidence needs, proposed next discussion and decision log. Keep proposed and recorded decisions in separate sections.

## Completion checks

- Are decision authority and operational ownership explicit or visibly unknown?
- Are conflicts and dissent preserved?
- Is every approval backed by source evidence and bounded scope?
- Can the responsible person see what decision is needed and what evidence is missing?

## Counterexample

A sponsor requesting both zero downtime and a sharply reduced budget has not agreed to any compromise. Produce options and a negotiation question; do not declare that everyone accepted a lower availability target. If a documented owner has already approved a small reversible change, record that evidence without forcing another workshop.
