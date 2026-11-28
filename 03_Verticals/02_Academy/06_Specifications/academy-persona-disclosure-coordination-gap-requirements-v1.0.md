---
title: "Academy — Persona Disclosure and Coordination Gap Requirements"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-disclosure-coordination-gap-requirements-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-decision-trace-batch-201-240-v1.0]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-persona-workforce-coordination-detailed-specification-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-disclosure-coordination-gap-requirements-v1.0.md"
tags: [academy, persona, disclosure, coordination, locked]
---

# Academy — Persona Disclosure and Coordination Gap Requirements

> **Founder-approved initial requirements, not an amendment to other locked sources, implemented control or build authority.** The [[academy-decision-trace-batch-201-240-v1.0|decision trace]] identifies areas needing more explicit requirements or operational detail. The [[academy-persona-foundation-architecture-v1.0|Persona Foundation]], [[academy-authorization-architecture-v1.2|Authorization]] and [[academy-corpus-and-persona-knowledge-boundary-v1.1|knowledge boundaries]] remain authoritative. Candidate checks have not been executed.

| ID | Proposed requirement and decision | Boundaries / unresolved details | Check |
|---|---|---|---|
| PD-01 | Escalate consequential disagreement between personas to an appropriately authorised human; neither persona may override permissions or reserved human decisions. **D-224**. | Define consequential disagreement, minimum evidence, authorised recipient and pending handling. Ordinary wording differences need not trigger formal escalation. Every actual denied persona request separately remains denied and routes via Nex to Founder. | PD-T01 |
| PD-02 | Classify programme metadata before disclosure. Public information may follow an approved disclosure rule; sensitive or uncertain requests consult Pris for advisory input. **D-234**. | Independent controls decide/enforce access; Pris advice is not an access grant. Uncertainty blocks sensitive disclosure, and any actual persona denial routes to Founder. Metadata access does not grant full lessons, keys, unpublished plans/prices or unrelated private information. Define classification and approved rules later. | PD-T02 |
| PD-03 | When a persona is paused, show affected users a clear, simple service-unavailable message and, where appropriate, a human-support route, without revealing sensitive incident details. **D-213**. | Pause one capability, persona or all under authorised switch controls. Other authorised services/human routes need not be stopped; availability is not guaranteed. Restart requires Founder approval after review. Define propagation, accessibility and human coverage. | PD-T03 |
| PD-04 | When entitlement or organisation access ends during a session, stop further access that depends on it while preserving independently authorised access. **D-219**. | Define timely propagation and in-flight handling without claiming completed effects can be undone. Preserve independently retainable earned certificates and separately authorised post-expiry assessment processes. No automatic deletion or failure. | PD-T04 |
| PD-05 | Persona handoffs are visible to the user, identifying receiving persona or human route without revealing internal security details. **D-223**. | Disclose what is shared, minimise data and obtain learner approval where required. Receiver independently checks authority; no automatic transfer of chat or permission. Define timing, accessibility and failure behaviour. | PD-T05 |

## Candidate checks — not executed

| ID | Scenario and expected result |
|---|---|
| PD-T01 | Two personas disagree about a consequential recommendation: escalate to authorised human with minimised context and no unauthorised action; ordinary wording differences need not escalate. An actual denied request remains denied and independently reaches Founder. |
| PD-T02 | Request for public metadata, sensitive unpublished price and uncertain classification: apply approved public rule only to appropriate public material; obtain advisory input for sensitive/uncertain cases and independently block unauthorised or uncertain sensitive disclosure. |
| PD-T03 | Founder pauses Lumi while written reading and human support are independently available: explain affected service simply, preserve other authorised routes where possible and do not automatically restart. |
| PD-T04 | Sponsored entitlement ends mid-session: stop only entitlement-dependent further access; retain independently authorised certificate access and applicable assessment process. Do not automatically erase history or fail the learner. |
| PD-T05 | Orbi hands an issue to Lumi or human support: identify the receiver, disclose necessary sharing and seek required approval; recipient checks its own authority and receives no unrestricted chat or inherited privilege. |

## Follow-up

Define practical classifier/decision ownership, consent and lawful basis, user-facing copy, review capacity and outage behaviour; map affected source clauses and propose controlled amendments where required. No actual permission service, persona runtime, pause switch or review workflow has been created.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted persona disagreement, disclosure, pause, entitlement-change and handoff requirements with unexecuted checks. |
| v1.0 | 2026-11-23 | Founder approved this initial document at its stated scope; prior draft preserved. Full trace, controlled integration, execution of checks and development authority remain open. |
