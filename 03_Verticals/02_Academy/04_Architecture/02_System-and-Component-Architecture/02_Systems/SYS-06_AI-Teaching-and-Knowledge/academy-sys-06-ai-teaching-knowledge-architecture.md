---
title: "Academy — AI Teaching and Knowledge System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-06-ai-teaching-knowledge-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-06-ai-teaching-knowledge-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-06_AI-Teaching-and-Knowledge/academy-sys-06-ai-teaching-knowledge-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-06 — AI Teaching and Knowledge: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-tutor-architecture]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-13 | Tutor interaction and learner context | Support entitled learning with relevant authorised, revisable context, uncertainty and escalation. |
| CMP-14 | Grounded content retrieval | Admit and retrieve approved material within user, programme, persona, purpose and assessment boundaries. |

## Architectural responsibilities and safeguards

1. Use approved Academy programme content as primary teaching source; general model knowledge may explain and give examples without being represented as approved Academy policy.
2. Do not grant protected assessment keys, private assessor guidance, unrelated organisation records or unrestricted vault access through retrieval.
3. Optional memory holds relevant permitted preferences rather than entire chat profiles; learners can inspect and request correction/removal and stop optional personalisation.
4. Lumi flags errors and conflicts for human review, never silently rewrites approved material, and admits uncertainty; balance reminders and learner control.
5. Paid entitlement is required for teaching Tutor; planned unlimited use is subject to approved service, safety and cost decisions, with no cap or extra charge selected.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- P001/P002/P003 require individual reconciliation before incompatible inference, retrieval or numerical evaluation choices are finalised.
- Memory fields, lawful basis, quality evaluation and notification details remain open.

## Downstream specification

[[academy-sys-06-ai-teaching-knowledge-specification|SYS-06 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
