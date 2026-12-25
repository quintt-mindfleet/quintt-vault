---
title: "Academy — Persona Workforce System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-02-persona-workforce-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-02-persona-workforce-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-02_Persona-Workforce/academy-sys-02-persona-workforce-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-02 — Persona Workforce: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-persona-foundation-architecture]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-11 | Persona charter and reviewer | Maintain individually human-approved purpose, responsibilities, prohibitions, scoped tools, reviewer and change history for each persona. |
| CMP-12 | Task coordination and handoff | Relate task, requesting actor, receiver and limited context; independently authorize each recipient, tool request and resulting action. |

## Architectural responsibilities and safeguards

1. Identify Lumi, Orbi, Pris and Nex as distinct AI actors with different functions; model, agent, service credential and human reviewer are not interchangeable.
2. Founder is current human reviewer for all four; a future dedicated reviewer who is unavailable routes through Masterpod to Founder. Routine in-scope responses do not need individual preapproval.
3. Every denied persona request remains denied and is sent via Nex for Founder decision; related retries may be grouped while each event remains, and unrelated requests remain distinct.
4. Approval is specific to the request; recheck current authority and privacy before separately authorised execution. Withdrawal stops underlying work but does not erase denial review.
5. Personas cannot self-grant, modify their own charters or controls, or inherit permissions on handoff; disclose AI identity and handoffs.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Exact individual charters, tool inventory, identity credentials and production model choices remain open.
- Denial versus missing context versus check outage, urgency and queue capacity require detailed design.

## Downstream specification

[[academy-sys-02-persona-workforce-specification|SYS-02 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
