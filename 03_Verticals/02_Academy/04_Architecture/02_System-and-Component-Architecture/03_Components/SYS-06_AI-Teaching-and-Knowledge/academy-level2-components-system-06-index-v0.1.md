---
title: "Academy Level 2 — SYS-06 component navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-06_AI-Teaching-and-Knowledge/academy-level2-components-system-06-index-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-06 — Component navigation

[[academy-system-and-component-architecture-v1.1|Approved Level 2 register §6]] names the responsibilities below. [[academy-level2-system-06-index-v0.1|System navigation]] provides the source map and approved logical system architecture. Grouped component specifications are **Level 3 links**, not separate component-architecture files or newly authorised designs.

| Component | Logical responsibility | Existing grouped specification (approved at stated scope) |
|---|---|---|
| CMP-13 | Tutor interaction and optional learner context | [[academy-component-spec-tutor-retrieval-v1.0|component specification]] |
| CMP-14 | Scoped content retrieval | [[academy-component-spec-tutor-retrieval-v1.0|component specification]] |

**Actual approved component responsibility definitions:** [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 system architecture — Purpose and components]]. The approved [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]] is the other Level 2 source. Separate source-derived architecture documents, where listed here, supplement those approved sources; see each document for status.

**Level 2 detail approved at stated scope:** [[academy-l2-tutor-teaching-and-context-v1.0]] (approved at stated scope; supplements but does not supersede the earlier source).

**Shared Level 2 architecture:** [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0]] describes cross-system responsibilities; stored once in its primary component folder.

**Level 2 architecture:** [[academy-l2-learner-memory-and-record-boundaries-v1.0|Learner memory and record boundaries]] — approved at stated scope (D-475).

**Level 2 architecture:** [[academy-l2-tutor-style-selection-and-safeguards-v1.0|Tutor style selection and safeguards]] — approved at stated scope (D-476).

**Approved Level 2 handoff (D-488):** [[academy-l2-tutor-usage-and-cost-attribution-v1.0|Tutor cost attribution]].

**Level 2 clarifications approved (D-490):**

- [[academy-l2-learner-in-lesson-prompt-preference-v1.0|Learner in-lesson prompt preference]] — approved at stated scope; candidate checks remain unexecuted.

## Foundational source groupings

| Component | Foundation and section | Draft source trace |
|---|---|---|
| CMP-13 | [[academy-operating-architecture-v1.1|Operating]] §3–5 | [[academy-foundation-l2-l4-trace-operating-v0.1|trace and open finding]] |
| CMP-13 | [[academy-persona-foundation-architecture-v1.0|Persona]] §4 | [[academy-foundation-l2-l4-trace-persona-v0.1|trace and open finding]] |
| CMP-13 | [[academy-learning-experience-architecture-v1.2|Learning]] §7 | [[academy-foundation-l2-l4-trace-learning-v0.1|trace and open finding]] |
| CMP-13 | [[academy-learning-experience-architecture-v1.2|Learning]] §8–9 | [[academy-foundation-l2-l4-trace-learning-v0.1|trace and open finding]] |
| CMP-13 | [[academy-learning-experience-architecture-v1.2|Learning]] §10–12 | [[academy-foundation-l2-l4-trace-learning-v0.1|trace and open finding]] |
| CMP-13 | [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §2–6 | [[academy-foundation-l2-l4-trace-blueprint-v0.1|trace and open finding]] |
| CMP-13 | [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §7–9 | [[academy-foundation-l2-l4-trace-blueprint-v0.1|trace and open finding]] |
| CMP-13 | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §1–2 | [[academy-foundation-l2-l4-trace-corpus-v0.1|trace and open finding]] |
| CMP-13 | [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §2–4 | [[academy-foundation-l2-l4-trace-assessment-v0.1|trace and open finding]] |
| CMP-13 | [[academy-tutor-architecture-v1.2|Tutor]] §3–6 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |
| CMP-13 | [[academy-tutor-architecture-v1.2|Tutor]] §7 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |
| CMP-13 | [[academy-tutor-architecture-v1.2|Tutor]] §8 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |
| CMP-13 | [[academy-tutor-architecture-v1.2|Tutor]] §9 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |
| CMP-13 | [[academy-tutor-architecture-v1.2|Tutor]] §10 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |
| CMP-13 | [[academy-tutor-architecture-v1.2|Tutor]] §11–12 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |
| CMP-14 | [[academy-operating-architecture-v1.1|Operating]] §3–5 | [[academy-foundation-l2-l4-trace-operating-v0.1|trace and open finding]] |
| CMP-14 | [[academy-operating-architecture-v1.1|Operating]] §5–6 | [[academy-foundation-l2-l4-trace-operating-v0.1|trace and open finding]] |
| CMP-14 | [[academy-persona-foundation-architecture-v1.0|Persona]] §4 | [[academy-foundation-l2-l4-trace-persona-v0.1|trace and open finding]] |
| CMP-14 | [[academy-programme-and-content-architecture-v1.3|Programme]] §4 | [[academy-foundation-l2-l4-trace-programme-v0.1|trace and open finding]] |
| CMP-14 | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §1–2 | [[academy-foundation-l2-l4-trace-corpus-v0.1|trace and open finding]] |
| CMP-14 | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2 | [[academy-foundation-l2-l4-trace-corpus-v0.1|trace and open finding]] |
| CMP-14 | [[academy-tutor-architecture-v1.2|Tutor]] §7 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |
| CMP-14 | [[academy-tutor-architecture-v1.2|Tutor]] §11–12 | [[academy-foundation-l2-l4-trace-tutor-v0.1|trace and open finding]] |

Absence of a row does not establish that the component is unnecessary or has no foundation; grouped traces are incomplete. Level 4 evidence and remaining checks are linked in each trace. No deployed service or independent authority follows from a component.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Updated route after logical system architecture relocation. |
| v0.1 | 2026-11-23 | Added direct link to the existing approved component definitions in the system architecture. |
| v0.1 | 2026-11-23 | Linked new draft Level 2 component architecture detail. |
| v0.1 | 2026-11-23 | Linked shared cross-system architecture draft. |
| v0.1 | 2026-11-23 | Linked next source-derived Level 2 lifecycle draft. |
| v0.1 | 2026-11-23 | Linked new style-selection Level 2 architecture draft. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 handoff draft for review. |
| v0.1 | 2026-11-23 | Linked approved source-derived Level 2 clarifications (D-490). |
