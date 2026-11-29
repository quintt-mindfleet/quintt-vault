---
title: "Academy Level 2 — Support, disclosure and human review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-support-disclosure-and-human-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-sys-08-support-governance-architecture-v1.0]]", "[[academy-l2-persona-authority-and-handoff-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-08_Support-and-Governance/academy-l2-support-disclosure-and-human-review-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Support, disclosure and human review

> **Founder-approved at stated scope (D-474).** Extends existing logical responsibilities without amending locked sources, approving open decisions or authorising implementation. Candidate checks are not test results.

## Purpose and source

The approved SYS-08 architecture names Orbi/human support and Pris/Nex review but does not lay out the end-to-end paths from a support question or disclosure request to a scoped human decision. This draft develops CMP-18 and CMP-19 from [[academy-operating-architecture-v1.1|Operating]] §§3–5, [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§2–6 and [[academy-authorization-architecture-v1.2|Authorization]] §§4, 6 and 8. [[academy-l2-persona-authority-and-handoff-v1.0|Persona authority and handoff]] defines the common denial boundary; no persona, staffing appointment or access grant is created here.

## Support and review paths

| Trigger | Logical handling | Boundary / result |
|---|---|---|
| Routine question | CMP-18 identifies Orbi as AI and receives the user request, relevant purpose and current account context. Access approved support material and only independently authorised task-relevant account facts. Explain known policy and acknowledge uncertainty; record minimal permitted status. | Orbi is not a teaching-Tutor entitlement bypass and does not automatically issue refunds, change accounts or invent an answer. A requester's sponsor does not gain access to private data. |
| Human support | Offer a direct human request route without forcing exhaustion of AI support. Transfer only independently authorised necessary context, disclose the handoff and report known status honestly. | Actual staff, capacity, response window, queue and legal handling remain open; do not promise immediate availability. If Orbi is unavailable, explain and provide an appropriate human route where available. |
| Free-support allowance | Apply the eventual approved free AI-support limit and communicate exhaustion and next steps. | Daily quantity, reset and capacity are undecided; no extra charge is approved. Human route remains available without requiring the user to exhaust AI first. |
| Sensitive support access | A human support request is evaluated separately from the request to access private content. Learner approval is the default; any exception must be authorised, case-specific, minimum necessary, time-bounded and recorded under the approved source. | A case, staff title or Founder decision on an AI denial is not blanket access. Precise grounds, legal basis and notice require independent policy/privacy review. The human exception does not automatically authorise a persona. |
| Disclosure question | CMP-19 routes a designated scoped disclosure or authorised purpose-and-lesson-specific audit to Pris only after independent access checks. Pris advises or flags uncertainty; independent authority decides and enforces. | Unpublished programme plans/prices and protected lessons remain restricted. Metadata access is not lesson access. Pris does not enforce policy, issue binding legal findings or monitor all private conversations. |
| Denied persona request | Every actual denial remains blocked and goes via Nex/Masterpod to Founder; related retries may be grouped with each event preserved and unrelated requests distinct. The user receives an honest status, and urgent underlying needs may be referred to authorised humans. | Founder approval is request-specific; privacy, consent, organisation and action checks are freshly evaluated before separately authorised execution. Missing context or a failed check is not permission and must not conceal an actual denial. |
| Incident / dispute | Route potential errors, payment disputes and safety concerns to an authorised human, preserving minimum necessary evidence and reporting pending or uncertain state. | A concern is not a proven finding; no automatic refund, penalty, curriculum change or promise of fixed resolution time. |

## Dependencies, decisions and candidate checks

SYS-01 independently checks each sensitive read/action; SYS-02 attributes persona and handoff; SYS-09 preserves minimised linked evidence and applies required failure handling; SYS-10 conveys permitted notices. Determine support capacity, limits/reset, queue recovery, withdrawal/urgency handling, review scope, privacy/retention and lawful notices later. Candidate checks, **not executed**: direct human route before AI exhaustion, allowance exhaustion, Orbi outage, learner-approved versus unauthorised private-content access, denied persona routing, scoped Pris audit and request-specific rechecks. Required permission or trace failures block affected work absent an approved safe alternative.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture detail from approved foundational sources; decisions and proposed checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-474); open decisions and unexecuted checks remain. |
