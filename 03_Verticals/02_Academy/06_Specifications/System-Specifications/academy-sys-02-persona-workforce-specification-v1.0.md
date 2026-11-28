---
title: "Academy — Persona Workforce System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-02-persona-workforce-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-02-persona-workforce-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-02-persona-workforce-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-02 — Persona Workforce

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-persona-foundation-architecture-v1.0]] and [[academy-sys-02-persona-workforce-architecture-v1.0|SYS-02 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-02-R01 | Identify Lumi, Orbi, Pris and Nex as distinct AI actors with different functions; model, agent, service credential and human reviewer are not interchangeable. | SYS-02; see component map |
| SPEC-02-R02 | Founder is current human reviewer for all four; a future dedicated reviewer who is unavailable routes through Masterpod to Founder. Routine in-scope responses do not need individual preapproval. | SYS-02; see component map |
| SPEC-02-R03 | Every denied persona request remains denied and is sent via Nex for Founder decision; related retries may be grouped while each event remains, and unrelated requests remain distinct. | SYS-02; see component map |
| SPEC-02-R04 | Approval is specific to the request; recheck current authority and privacy before separately authorised execution. Withdrawal stops underlying work but does not erase denial review. | SYS-02; see component map |
| SPEC-02-R05 | Personas cannot self-grant, modify their own charters or controls, or inherit permissions on handoff; disclose AI identity and handoffs. | SYS-02; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-02-T01 | A handoff from Orbi to Lumi does not grant Lumi access beyond its own authorised purpose. |
| SPEC-02-T02 | Two retries of one denied request retain two events and one grouped review item; an unrelated denial remains separate. |
| SPEC-02-T03 | An approved denied request is not executed after the requester withdraws it. |

## Open items and dependencies

- Exact individual charters, tool inventory, identity credentials and production model choices remain open.
- Denial versus missing context versus check outage, urgency and queue capacity require detailed design.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
