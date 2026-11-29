---
title: "Academy Level 2 — SYS-08 Support and Governance Review navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-sys-08-support-governance-architecture-v1.0]]", "[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-08_Support-and-Governance/academy-level2-system-08-index-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-08 — Support and Governance Review

**Level 2 authority:** [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]]. **Approved logical system architecture (in this folder):** [[academy-sys-08-support-governance-architecture-v1.0|open system architecture]]. **Related Level 3 source:** [[academy-sys-08-support-governance-specification-v1.0|approved system specification]]. The architecture was relocated without content changes; the system specification remains in its existing location. Both retain their original scope and status.

**Components:** [[academy-level2-components-system-08-index-v0.1|component navigation for this system]].

## Foundational source mapping (draft review)

These rows come from the grouped source traces, not a verified exhaustive clause-by-clause inventory. A system reference does not independently approve an operation or imply implementation.

| Foundation and section | Mapped responsibility from prior trace | Detailed trace |
|---|---|---|
| [[academy-operating-architecture-v1.1|Operating]] §3–5 | Lumi, Orbi, Pris and Nex have distinct purposes; independent checks, human oversight and denied-request review. | [[academy-foundation-l2-l4-trace-operating-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §6–8 | Persona checks and handoffs are independent; protect data, actual denial review, pause and affected-operation failure. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §2–3 | Separate personas, humans, models, service identities and credentials; scope action, human control and AI disclosure. | [[academy-foundation-l2-l4-trace-persona-v0.1|finding and Level 4 evidence]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §5 | Handoffs require fresh recipient authorisation; every actual denial remains denied and goes to Founder via Nex. | [[academy-foundation-l2-l4-trace-persona-v0.1|finding and Level 4 evidence]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §7–8 | Human-controlled persona changes, scoped trace, corrective action and proportionate evidence underpin oversight. | [[academy-foundation-l2-l4-trace-persona-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §10–12 | Protect private learning context; permit correction, accessibility and appropriate human support. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2 | Persona knowledge, independent tool permissions, and Founder review of every denied request. | [[academy-foundation-l2-l4-trace-corpus-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §8–9 | Protect assessment material; feedback, challenges, fair treatment and human-controlled certificates. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-tutor-architecture-v1.2|Tutor]] §7 | Use approved materials and permitted general knowledge; label assumptions and uncertainty and escalate appropriately. | [[academy-foundation-l2-l4-trace-tutor-v0.1|finding and Level 4 evidence]] |

**Outstanding:** Resolve the precise source-to-responsibility mapping, gaps and conflicts before claiming Level 2 completeness. No extra architecture file, system or component is implied by this navigation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Linked approved logical architecture relocated into this Level 2 folder; its content is unchanged. |
