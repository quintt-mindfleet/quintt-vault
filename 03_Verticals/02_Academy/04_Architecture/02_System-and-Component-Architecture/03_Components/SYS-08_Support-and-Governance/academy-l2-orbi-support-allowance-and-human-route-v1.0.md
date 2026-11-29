---
title: "Academy Level 2 — Orbi support allowance and human route"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-orbi-support-allowance-and-human-route-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-l2-support-disclosure-and-human-review-v1.0]]", "[[academy-l2-sensitive-support-access-and-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-08_Support-and-Governance/academy-l2-orbi-support-allowance-and-human-route-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Orbi support allowance and human route

> **Founder-approved at stated scope (D-484).** Logical boundaries only; no operational controls, execution or release are authorised.

## Source and identified gap

[[academy-operating-architecture-v1.1|Operating]] §4 and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §2 distinguish free Orbi support, an undecided daily allowance and the human-support route. [[academy-l2-support-disclosure-and-human-review-v1.0|Support and review]] records these conditions but does not set out the request, capacity and affected-only outage handoffs together. This draft gives existing CMP-18 a logical flow; no quantity, reset, queue, staff appointment or support charge is chosen.

## Logical flow

| Event | Responsibility and handoff | Boundary |
|---|---|---|
| Receive a support need | CMP-18 identifies the requested support purpose and appropriate account context; disclose Orbi is AI, offer the human request route and distinguish support from paid teaching Tutor. | Users do not have to exhaust AI support before asking for a human. An Orbi response cannot bypass Tutor entitlement, change an account, issue a refund or reveal private material without separate authority. |
| Determine routine AI availability | Apply the eventual approved free-support allowance and current applicable state before offering a routine Orbi interaction; CMP-03 independently checks any requested account facts or actions. | Free daily quantity, reset, measurement, capacity and policy remain undecided. Do not impose a made-up number, payment, charge or service-level promise. Paid-user support terms likewise require the applicable approved policy. |
| Allowance exhausted or capacity unavailable | Explain the affected AI support availability and next step; retain an appropriate human-support request route. If Orbi is unavailable, explain and route to humans where available. | Do not claim a human is immediately available or that an unconfirmed case was received. A capacity or allowance result does not grant extra Tutor access or force a purchase. |
| Human handoff or sensitive request | Transfer only independently authorised, necessary context to the appropriate human and disclose the handoff. Evaluate any private-content read separately under the sensitive-support boundary. | Learner approval is the default for sensitive support access, with controlled source-authorised exceptions; neither a support case nor a persona denial decision provides blanket access. Never send private chats to sponsors by default. |
| Denial and recovery | Every actual persona denial stays denied and routes through Nex to Founder, preserving individual events; an unavailable permission/trace check blocks the affected interaction without hiding a real denial. Recheck relevant permissions on recovery. | Founder approval of a specific denial does not waive privacy, consent, organisation or independent execution checks. A kill-switch restart needs Founder approval; no automatic recovery or queue durability is asserted. |

## Candidate verification and unresolved decisions

Not executed: free allowance not yet configured; direct human request before exhaustion; exhaustion and honest human-route status; Orbi outage; support is not Tutor; scoped sensitive access; actual denial routing; required trace failure. Human capacity, allowance/reset, incident response, policy, consent and lawful retention remain open. No support interaction, staffing, provider or implementation is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 architecture for Founder review; proposed checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-484); open decisions and unexecuted checks remain. |
