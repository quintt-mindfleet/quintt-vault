---
title: "Academy Level 2 — Incident triage, containment and recovery boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-incident-triage-containment-and-recovery-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-governance-ethics-privacy-security-requirements-v0.3]]", "[[academy-l2-trace-pause-and-recovery-v1.0]]", "[[academy-l2-support-disclosure-and-human-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-09_Trace-Safety-and-Oversight/academy-l2-incident-triage-containment-and-recovery-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Incident triage, containment and recovery boundary

> **Founder-approved at stated scope (D-488).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-operating-architecture-v1.1|Operating Foundation]] §§3, 5 assigns support and incident responsibilities alongside independent controls. [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §7 requires serious concerns to reach an authorised human; the approved [[academy-governance-ethics-privacy-security-requirements-v0.3|governance requirements]] §8 calls for assessment and safe containment without waiting for root cause, and qualified notification review. [[academy-l2-trace-pause-and-recovery-v1.0|Trace and pause]] and [[academy-l2-support-disclosure-and-human-review-v1.0|support/review]] each name incident handling, but do not connect intake, containment, scoped evidence, notice assessment and controlled recovery as one cross-system boundary. This draft does not choose an incident policy, severity threshold or incident-response system.

## Logical incident path

| Stage | Responsibility and outcome | Constraint |
|---|---|---|
| Report and distinguish | CMP-18 accepts a concern from a learner, staff member or authorised persona and routes minimum necessary context to authorised human triage. CMP-20 records appropriate status and correlation. | A concern is not a proven breach, misconduct or learner failure. A persona denial remains denied and still routes via Nex to Founder; incident handling cannot replace that required review. |
| Assess and contain | CMP-21 supports an authorised human assessing credible risk and coordinating a proportionate safe stop or other independently authorised containment without waiting for full root cause. | Do not imply completed actions are undone, reveal private content or invent severity. Founder may pause a capability, persona or all; another person needs separate pause authority, and none is appointed here. A persona cannot self-activate the kill switch. |
| Evidence and affected people | CMP-20 relates relevant decision, actor, scope, time and outcome with separately authorised evidence; CMP-03 enforces purpose, assignment, organisation and sensitive-read limits. | Minimise content, maintain honest uncertainty and do not make entire Tutor chats general audit logs. No persona edits or deletes its own events; retention and lawful disposal require approved policy. |
| Escalation and notice assessment | An accountable authorised human requests appropriate technical, privacy, legal or other expertise and assesses any user or authority notification. CMP-18/23 communicate only authorised necessary status. | Legal duties, deadlines, content and decision authority are not preselected. No claim that a notice was sent, a finding was established or a response time guaranteed. |
| Recovery and follow-up | CMP-21 supports human review of outstanding actions, restoration and checks of required permissions and trace, evaluation of recovery evidence and authorised resumption under applicable rules. | After a Founder kill-switch pause, Founder approves restart. Required failed safety/permission tests block the affected capability until fixed, retested and separately approved. Preserve independently authorised services where possible; no automatic recovery or release claim. |
| Unavailable check or trace | Block the affected protected interaction absent a separately approved safe process and communicate known limitations through an independently authorised route. | Do not conceal an actual persona denial, claim complete evidence or use the incident as a blanket access exception. |

## Candidate checks

Not executed: report with no proven breach; contain before root cause; in-flight action cannot be stopped; actual denial still reaches Founder; no blanket support access; scope isolation; missing trace; qualified notification assessment; restart without Founder approval blocked. Incident ownership, severity, notices, retention, capacity and recovery mechanisms remain open; no system, incident response or legal review is performed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-488); open decisions and unexecuted checks remain. |
