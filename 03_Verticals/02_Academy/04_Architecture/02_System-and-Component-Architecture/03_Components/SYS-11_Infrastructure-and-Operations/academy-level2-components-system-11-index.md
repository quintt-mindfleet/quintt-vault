---
title: "Academy Level 2 — SYS-11 component navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-11_Infrastructure-and-Operations/academy-level2-components-system-11-index.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-11 — Component navigation

[[academy-system-and-component-architecture-v1.1|Approved Level 2 register §6]] names the responsibilities below. [[academy-level2-system-11-index|System navigation]] provides the source map and approved logical system architecture. Grouped component specifications are **Level 3 links**, not separate component-architecture files or newly authorised designs.

| Component | Logical responsibility | Existing grouped specification (approved at stated scope) |
|---|---|---|
| CMP-24 | Protected data, files and model interfaces | [[academy-component-spec-payments-operations|component specification]] |
| CMP-25 | Monitoring, security, backup and recovery | [[academy-component-spec-payments-operations|component specification]] |

**Actual approved component responsibility definitions:** [[academy-sys-11-infrastructure-operations-architecture|SYS-11 system architecture — Purpose and components]]. The approved [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]] is the other Level 2 source. Separate source-derived architecture documents, where listed here, supplement those approved sources; see each document for status.

**Level 2 architecture:** [[academy-l2-data-service-and-operational-boundaries|Data, service and operational boundaries]] — approved at stated scope (D-474).

**Level 2 architecture:** [[academy-l2-persona-model-selection-and-fallback-boundary|Persona model selection and fallback boundary]] — approved at stated scope (D-478).

**Level 2 clarifications approved (D-490):**

- [[academy-l2-corpus-model-weight-authority-boundary|Corpus and model-weight authority boundary]] — approved at stated scope; candidate checks remain unexecuted.

## Foundational source groupings

| Component | Foundation and section | Draft source trace |
|---|---|---|
| CMP-24 | [[academy-operating-architecture|Operating]] §5–6 | [[academy-foundation-l2-l4-trace-operating|trace and open finding]] |
| CMP-24 | [[academy-operating-architecture|Operating]] §6–7 | [[academy-foundation-l2-l4-trace-operating|trace and open finding]] |
| CMP-24 | [[academy-persona-foundation-architecture|Persona]] §3 | [[academy-foundation-l2-l4-trace-persona|trace and open finding]] |
| CMP-24 | [[academy-persona-foundation-architecture|Persona]] §6–7 | [[academy-foundation-l2-l4-trace-persona|trace and open finding]] |
| CMP-24 | [[academy-learning-experience-architecture|Learning]] §5–6 | [[academy-foundation-l2-l4-trace-learning|trace and open finding]] |
| CMP-24 | [[academy-lesson-experience-and-content-blueprint|Blueprint]] §10 | [[academy-foundation-l2-l4-trace-blueprint|trace and open finding]] |
| CMP-24 | [[academy-programme-and-content-architecture|Programme]] §4 | [[academy-foundation-l2-l4-trace-programme|trace and open finding]] |
| CMP-24 | [[academy-programme-and-content-architecture|Programme]] §5–6 | [[academy-foundation-l2-l4-trace-programme|trace and open finding]] |
| CMP-24 | [[academy-programme-and-content-architecture|Programme]] §7–8 | [[academy-foundation-l2-l4-trace-programme|trace and open finding]] |
| CMP-24 | [[academy-assessment-and-certification-architecture|Assessment]] §5 | [[academy-foundation-l2-l4-trace-assessment|trace and open finding]] |
| CMP-24 | [[academy-assessment-and-certification-architecture|Assessment]] §10–11 | [[academy-foundation-l2-l4-trace-assessment|trace and open finding]] |
| CMP-25 | [[academy-operating-architecture|Operating]] §6–7 | [[academy-foundation-l2-l4-trace-operating|trace and open finding]] |
| CMP-25 | [[academy-authorization-architecture|Authorization]] §3–4.2 | [[academy-foundation-l2-l4-trace-authorization|trace and open finding]] |
| CMP-25 | [[academy-persona-foundation-architecture|Persona]] §6–7 | [[academy-foundation-l2-l4-trace-persona|trace and open finding]] |
| CMP-25 | [[academy-corpus-and-persona-knowledge-boundary|Corpus]] §2–4 | [[academy-foundation-l2-l4-trace-corpus|trace and open finding]] |
| CMP-25 | [[academy-assessment-and-certification-architecture|Assessment]] §10–11 | [[academy-foundation-l2-l4-trace-assessment|trace and open finding]] |
| CMP-25 | [[academy-tutor-architecture|Tutor]] §11–12 | [[academy-foundation-l2-l4-trace-tutor|trace and open finding]] |

Absence of a row does not establish that the component is unnecessary or has no foundation; grouped traces are incomplete. Level 4 evidence and remaining checks are linked in each trace. No deployed service or independent authority follows from a component.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Updated route after logical system architecture relocation. |
| v0.1 | 2026-11-23 | Added direct link to the existing approved component definitions in the system architecture. |
| v0.1 | 2026-11-23 | Linked new substantive Level 2 draft. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 boundary draft. |
| v0.1 | 2026-11-23 | Linked approved source-derived Level 2 clarifications (D-490). |
