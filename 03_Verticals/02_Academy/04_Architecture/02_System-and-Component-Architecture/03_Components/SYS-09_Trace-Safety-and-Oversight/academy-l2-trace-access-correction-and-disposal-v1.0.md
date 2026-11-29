---
title: "Academy Level 2 — Trace access, correction and lawful disposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-trace-access-correction-and-disposal-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-operating-architecture-v1.1]]", "[[academy-l2-trace-pause-and-recovery-v1.0]]", "[[academy-l2-persona-denial-decision-and-recheck-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-09_Trace-Safety-and-Oversight/academy-l2-trace-access-correction-and-disposal-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Trace access, correction and lawful disposal

> **Founder-approved at stated scope (D-480).** Adds source-derived logical boundary and handoff detail without amending locked sources or authorising implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§5–7 and [[academy-authorization-architecture-v1.2|Authorization]] §§4.1–4.2, 8 require minimised trace, scoped audit access and restrictions on altering history. The approved [[academy-l2-trace-pause-and-recovery-v1.0|trace and safety architecture]] states these controls but does not detail the distinction between authorised evidence access, correction and lawful disposal. This draft gives CMP-20 logical lifecycle boundaries; it selects no event schema, retention period or logging product.

## Evidence lifecycle

| Event | Logical handling | Boundary |
|---|---|---|
| Record interaction | CMP-20 relates actual participants, task/purpose, applicable scope, permission decision and outcome, with necessary links across authorised accesses and handoffs. | Minimise content; a full chat or recording needs separate justified authority. A model, persona, human and technical service credential are not interchangeable actors. |
| Record persona denial | Preserve every actual denied request and relevant decision; correlate related retries while keeping individual events and distinguish unrelated requests. CMP-19 routes denial through Nex to Founder. | Missing context or a control outage blocks affected work, but must not be used to hide an actual denial. Withdrawal stops underlying work but does not erase required review/evidence. |
| Read audit evidence | CMP-03 checks the actual person, purpose, role, assignment and scope under the exact source matrix; CMP-20 returns only permitted evidence and records sensitive audit access. | Operations staff are not granted audit access by the source's §4.1 audit-view row; Auditor is read-only within authorised surfaces. Visibility of an event does not itself permit underlying chat, assessment or other content. Separate grants are evaluated independently. |
| Find an error | An authorised human-controlled process can record a traceable correction with relevant reason and link to what it corrects. | A persona cannot edit or silently delete its own events. No ordinary role may modify/delete audit history under the source row. Exact correction method and independent review remain open; do not assume append-only storage technology or immutable retention. |
| Retention or disposal | Apply separately approved retention, lawful disposal and any applicable hold/notice obligations through authorised human-controlled processes; retain proportionate evidence of the action where justified. | No indefinite retention is implied and no specific period, legal ground or automated erasure authority is selected here. Qualified legal/privacy review and conflict handling remain open. |
| Required trace unavailable | Block the affected interaction when the required trace control fails; preserve independently authorised functions only where their controls remain available. Communicate honest status and route recovery. | No outage bypass is approved. Do not claim an event was recorded or automatically restored when its outcome is unknown. |

## Candidate verification

Candidate cases, **not executed**: separate actor attribution on shared service; denied event plus related retry; unrelated denials; Auditor scoped read without underlying conversation; prohibited ordinary-role edit; traceable correction; authorised lawful disposal under future policy; trace failure; Founder-approved restart after kill-switch pause. Retention, record fields, rights, technology, evidence of disposal and incident notices require separate decisions and qualified review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture from approved foundational sources; open decisions and unexecuted checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-480); open decisions and unexecuted checks remain. |
