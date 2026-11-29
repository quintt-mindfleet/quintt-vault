---
title: "Academy Level 2 — Sensitive support access and review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-sensitive-support-access-and-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-l2-support-disclosure-and-human-review-v1.0]]", "[[academy-l2-platform-administration-and-sensitive-access-v1.0]]", "[[academy-l2-persona-denial-decision-and-recheck-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-08_Support-and-Governance/academy-l2-sensitive-support-access-and-review-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Sensitive support access and review

> **Founder-approved at stated scope (D-480).** Adds source-derived logical boundary and handoff detail without amending locked sources or authorising implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-authorization-architecture-v1.2|Authorization]] §§4.2 and 8 and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §3 distinguish human support access from persona requests. [[academy-l2-support-disclosure-and-human-review-v1.0|Support and review]] identifies the boundaries, but does not describe the case-specific request, independent content-read check, expiry and review handoffs together. This draft assigns them to existing CMP-18, CMP-03 and CMP-20; it does not define lawful exception grounds or authorise access.

## Case-specific access flow

| Event | Logical handling | Boundary |
|---|---|---|
| User asks for help | CMP-18 accepts an appropriate request and may offer Orbi or a direct human-support route; identify purpose and only necessary account/case facts. | A user need not exhaust AI before requesting human support. A support ticket is not permission to read a private Tutor conversation or assessment answer. Free AI-support quantity/reset and human capacity remain open. |
| More sensitive data appears necessary | Identify the specific material, reason, intended reader and minimum scope. CMP-03 independently evaluates current account, organisation, role, assignment, applicable consent and purpose before a protected read. | Sensitive support access defaults to explicit learner approval, with separately controlled exceptions under the approved source. No blanket privilege follows from staff title, emergency language or sponsorship. |
| Seek controlled exception | If a possible exception is applicable, route the limited request to specifically authorised human decision under the applicable approved rules and capture reason, scope, duration and review evidence. | Exact exceptional grounds, approval process, legal basis and learner notice need policy/privacy/legal review. No exception is selected or implemented by this draft; an unavailable required decision blocks the read. |
| Access and communication | Only a separately authorised actor reads the permitted material for the approved purpose; CMP-20 records appropriate minimised access/decision evidence. Provide an honest status and supportable next step. | Audit-event visibility does not itself grant private content. Access is limited in time and scope, and a human support exception does not automatically grant an AI persona access. No response time is promised. |
| Request comes from a persona | Evaluate the persona's read/action separately. If actually denied, keep it denied and route every denial via Nex to Founder; do not convert a human support exception into a persona grant. | Related retries can be grouped while retaining each event; unrelated requests remain distinct. Founder approval is request-specific and all privacy, consent, organisation and execution checks are freshly applied. |
| Scope expires, withdrawal or failure | Stop affected further access when its authorisation ends or a required check/trace fails; use only an independently authorised human route or other separately approved safe process if one exists. | No bypass is approved. Preserve legally required records under separately determined retention rules, not indefinite copying of sensitive conversation. |

## Candidate checks and open matters

Candidate checks, **not executed**: direct human request before AI limit exhaustion, private chat blocked without appropriate basis, separately authorised human exception cannot be reused by a persona, expired scope stops further reads, audit access is distinct from content access, actual persona denial always routed, and trace failure blocks affected read. Exact role authority follows the source matrix; legal basis, exception grounds, notice, verification, review capacity and retention remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture from approved foundational sources; open decisions and unexecuted checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-480); open decisions and unexecuted checks remain. |
