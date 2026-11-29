---
title: "Academy Level 2 — Current context and access revocation"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-current-context-and-revocation-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-operating-architecture-v1.1]]", "[[academy-l2-scoped-authorisation-boundaries-v1.0]]", "[[academy-l2-identity-and-address-lifecycle-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-01_Identity-and-Access/academy-l2-current-context-and-revocation-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Current context and access revocation

> **Founder-approved at stated scope (D-480).** Adds source-derived logical boundary and handoff detail without amending locked sources or authorising implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-authorization-architecture-v1.2|Authorization]] §§2.1–2.3 and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §3 require separately scoped grants and current context when privileges or entitlements change. [[academy-l2-scoped-authorisation-boundaries-v1.0|Scoped authorisation]] gives the generic decision sequence, but does not map common in-session changes to affected resource boundaries and retained independently authorised activity. This draft develops CMP-01/02/03 interactions; no token format, identity provider, policy engine or runtime is selected.

## Context and re-evaluation

| Change or request | Logical decision / affected boundary | Safeguard |
|---|---|---|
| Person has several roles | Resolve the role used for the requested action and evaluate its own platform, organisation, cohort, assignment or own scope and current conditions. | Faculty is not automatically assessor or learner; sponsor funding is not a grant to private evidence. A dash in one role does not prohibit a separately granted role, which must itself be checked. |
| User changes account | Establish the selected account and applicable direct or sponsored relationship before any resource access. | B2C and each B2B account use distinct emails and records; no identity merge, learning transfer or inherited organisation authority. Shared infrastructure does not prove isolation. |
| Organisation delegation revoked | Re-evaluate subsequent organisation/cohort actions and exports against current delegated scope. Stop actions dependent on the revoked grant. | Do not automatically cancel unrelated own-account or separately authorised work. Exact session refresh and race handling remain open. |
| Faculty/assessor assignment ends | CMP-03 rechecks current assignment before submission, roster, feedback or protected evidence access. | Do not infer assessment access from faculty role; no one assesses own submission. Handle unfinished work through authorised reassignment/review without assuming staff capacity. |
| Programme access ends mid-session | Stop further access that depends on that entitlement; separately check any independent reading, support, valid timely assessment review or earned certificate route. | Do not terminate everything indiscriminately or automatically extend general learning access. Certificate retention after B2B departure does not transfer organisation records. |
| Persona handoff or delayed decision | Re-establish persona, user, task, purpose, organisation and recipient/action authority at the actual protected boundary, especially after human approval or recovery. | No handoff inherits permissions; Founder approval of a particular denied request does not bypass current privacy, consent or execution checks. |
| Missing context, denied decision or check outage | Deny or block the affected operation as appropriate; distinguish actual denial from an unavailable check and communicate honestly. Every actual persona denial goes via Nex to Founder. | No protected access on client assertions, a model prompt, missing context or an outage. No alternative safe process is approved here. Required trace failure blocks the affected interaction. |

## Verification and open choices

Candidate tests, **not executed**: coordinator delegation revoked mid-session; faculty assignment removed before reading; learner with separate B2C/B2B accounts; valid pre-expiry submission after general access expires; recipient without inherited permission; authorised reading preserved despite unrelated Tutor interruption; actual persona denial routed after recheck. Session lifetime, identity propagation, exact recheck points, races, consumer tenant representation and legal retention remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture from approved foundational sources; open decisions and unexecuted checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-480); open decisions and unexecuted checks remain. |
