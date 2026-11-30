---
title: "Academy Level 2 — SYS-01 component navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-01_Identity-and-Access/academy-level2-components-system-01-index-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-01 — Component navigation

[[academy-system-and-component-architecture-v1.1|Approved Level 2 register §6]] names the responsibilities below. [[academy-level2-system-01-index-v0.1|System navigation]] provides the source map and approved logical system architecture. Grouped component specifications are **Level 3 links**, not separate component-architecture files or newly authorised designs.

| Component | Logical responsibility | Existing grouped specification (approved at stated scope) |
|---|---|---|
| CMP-01 | Human sign-in | [[academy-component-spec-identity-context-v1.0|component specification]] |
| CMP-02 | Persona/agent/service identity | [[academy-component-spec-identity-context-v1.0|component specification]] |
| CMP-03 | Independent authorisation | [[academy-component-spec-policy-enforcement-v1.0|component specification]] |

**Actual approved component responsibility definitions:** [[academy-sys-01-identity-access-architecture-v1.0|SYS-01 system architecture — Purpose and components]]. The approved [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]] is the other Level 2 source. Separate source-derived architecture documents, where listed here, supplement those approved sources; see each document for status.

**Additional substantive Level 2 architecture:**

- [[academy-l2-identity-and-address-lifecycle-v1.0|Identity and address lifecycle]] — approved at stated scope (D-473)
- [[academy-l2-scoped-authorisation-boundaries-v1.0|Scoped authorisation and protected actions]] — approved at stated scope (D-473)

**Authorisation action architecture:** [[academy-l2-platform-administration-and-sensitive-access-v1.0|Platform administration and sensitive access]] — approved at stated scope (D-474).

**Level 2 architecture:** [[academy-l2-secondary-email-verification-and-recovery-v1.0|Secondary email verification and recovery]] — approved at stated scope (D-479).

**Level 2 architecture:** [[academy-l2-current-context-and-revocation-v1.0|Current context and access revocation]] — approved at stated scope (D-480).

**Level 2 clarifications approved (D-490):**

- [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|Authorisation exact source-matrix action boundary]] — approved at stated scope; candidate checks remain unexecuted.

## Foundational source groupings

| Component | Foundation and section | Draft source trace |
|---|---|---|
| CMP-01 | [[academy-authorization-architecture-v1.2|Authorization]] §2–2.2 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-01 | [[academy-authorization-architecture-v1.2|Authorization]] §2.3–2.5 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-01 | [[academy-learning-experience-architecture-v1.2|Learning]] §3–5 | [[academy-foundation-l2-l4-trace-learning-v0.1|trace and open finding]] |
| CMP-02 | [[academy-authorization-architecture-v1.2|Authorization]] §2–2.2 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-02 | [[academy-persona-foundation-architecture-v1.0|Persona]] §2–3 | [[academy-foundation-l2-l4-trace-persona-v0.1|trace and open finding]] |
| CMP-03 | [[academy-authorization-architecture-v1.2|Authorization]] §2–2.2 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-03 | [[academy-authorization-architecture-v1.2|Authorization]] §2.3–2.5 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-03 | [[academy-authorization-architecture-v1.2|Authorization]] §3–4.2 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-03 | [[academy-authorization-architecture-v1.2|Authorization]] §4.3–4.4 | [[academy-foundation-l2-l4-trace-authorization-v0.1|trace and open finding]] |
| CMP-03 | [[academy-persona-foundation-architecture-v1.0|Persona]] §2–3 | [[academy-foundation-l2-l4-trace-persona-v0.1|trace and open finding]] |
| CMP-03 | [[academy-persona-foundation-architecture-v1.0|Persona]] §3 | [[academy-foundation-l2-l4-trace-persona-v0.1|trace and open finding]] |
| CMP-03 | [[academy-persona-foundation-architecture-v1.0|Persona]] §4 | [[academy-foundation-l2-l4-trace-persona-v0.1|trace and open finding]] |
| CMP-03 | [[academy-learning-experience-architecture-v1.2|Learning]] §3–5 | [[academy-foundation-l2-l4-trace-learning-v0.1|trace and open finding]] |
| CMP-03 | [[academy-learning-experience-architecture-v1.2|Learning]] §10–12 | [[academy-foundation-l2-l4-trace-learning-v0.1|trace and open finding]] |
| CMP-03 | [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §11–13 | [[academy-foundation-l2-l4-trace-blueprint-v0.1|trace and open finding]] |
| CMP-03 | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2 | [[academy-foundation-l2-l4-trace-corpus-v0.1|trace and open finding]] |
| CMP-03 | [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §8–9 | [[academy-foundation-l2-l4-trace-assessment-v0.1|trace and open finding]] |

Absence of a row does not establish that the component is unnecessary or has no foundation; grouped traces are incomplete. Level 4 evidence and remaining checks are linked in each trace. No deployed service or independent authority follows from a component.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Updated route after logical system architecture relocation. |
| v0.1 | 2026-11-23 | Added direct link to the existing approved component definitions in the system architecture. |
| v0.1 | 2026-11-23 | Linked new source-derived component architecture drafts. |
| v0.1 | 2026-11-23 | Linked new Level 2 action-architecture draft. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle draft. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 boundary draft. |
| v0.1 | 2026-11-23 | Linked approved source-derived Level 2 clarifications (D-490). |
