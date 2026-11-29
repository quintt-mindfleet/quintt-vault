---
title: "Academy Level 2 — SYS-10 component navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-10_Payments-and-Communications/academy-level2-components-system-10-index-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-10 — Component navigation

[[academy-system-and-component-architecture-v1.1|Approved Level 2 register §6]] names the responsibilities below. [[academy-level2-system-10-index-v0.1|System navigation]] provides the source map and approved logical system architecture. Grouped component specifications are **Level 3 links**, not separate component-architecture files or newly authorised designs.

| Component | Logical responsibility | Existing grouped specification (approved at stated scope) |
|---|---|---|
| CMP-22 | Payment confirmation and disputes | [[academy-component-spec-payments-operations-v1.0|component specification]] |
| CMP-23 | Authorised notices | [[academy-component-spec-payments-operations-v1.0|component specification]] |

**Actual approved component responsibility definitions:** [[academy-sys-10-payments-communications-architecture-v1.0|SYS-10 system architecture — Purpose and components]]. The approved [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]] is the other Level 2 source. Separate source-derived architecture documents, where listed here, supplement those approved sources; see each document for status.

**Level 2 architecture:** [[academy-l2-payment-status-and-learner-communications-v1.0|Payment status and learner communications]] — approved at stated scope (D-474).

**Approved source-derived architecture (D-483):** [[academy-l2-learning-reminder-eligibility-and-stop-v1.0|Optional learning reminders]].

**New Level 2 handoff drafts for Founder review:** [[academy-l2-organisation-seat-quote-and-payment-verification-v0.1|Organisation seat quote and payment]].

## Foundational source groupings

| Component | Foundation and section | Draft source trace |
|---|---|---|
| CMP-22 | [[academy-authorization-architecture-v1.2|Authorization]] §4.5–4.6; §5 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-23 | [[academy-authorization-architecture-v1.2|Authorization]] §2.3–2.5 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-23 | [[academy-tutor-architecture-v1.2|Tutor]] §10 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |

Absence of a row does not establish that the component is unnecessary or has no foundation; grouped traces are incomplete. Level 4 evidence and remaining checks are linked in each trace. No deployed service or independent authority follows from a component.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Updated route after logical system architecture relocation. |
| v0.1 | 2026-11-23 | Added direct link to the existing approved component definitions in the system architecture. |
| v0.1 | 2026-11-23 | Linked new substantive Level 2 draft. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary draft(s) for review. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 handoff draft(s) for review. |
