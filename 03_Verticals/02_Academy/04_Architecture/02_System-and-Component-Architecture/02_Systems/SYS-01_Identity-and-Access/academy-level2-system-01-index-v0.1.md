---
title: "Academy Level 2 — SYS-01 Identity and Access navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-sys-01-identity-access-architecture-v1.0]]", "[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-01_Identity-and-Access/academy-level2-system-01-index-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-01 — Identity and Access

**Level 2 authority:** [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]]. **Approved logical system architecture (in this folder):** [[academy-sys-01-identity-access-architecture-v1.0|open system architecture]]. **Related Level 3 source:** [[academy-sys-01-identity-access-specification-v1.0|approved system specification]]. The architecture was relocated without content changes; the system specification remains in its existing location. Both retain their original scope and status.

**Components:** [[academy-level2-components-system-01-index-v0.1|component navigation for this system]].

## Foundational source mapping (draft review)

These rows come from the grouped source traces, not a verified exhaustive clause-by-clause inventory. A system reference does not independently approve an operation or imply implementation.

| Foundation and section | Mapped responsibility from prior trace | Detailed trace |
|---|---|---|
| [[academy-authorization-architecture-v1.2|Authorization]] §2–2.2 | Independently evaluate actor, purpose, scope and current context; separate B2C and each B2B account and records. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §2.3–2.5 | One associated email/account, at most two addresses and one active; verified addition, expiry, recovery and organisation conditions. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §3–4.2 | Platform roles, privileged actions and oversight are purpose-scoped; audit rights do not grant unrestricted learner access. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §4.3–4.4 | Organisation administration, delegated cohorts and sponsor reporting exclude unrelated records, private chats and raw answers by default. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §2–3 | Separate personas, humans, models, service identities and credentials; scope action, human control and AI disclosure. | [[academy-foundation-l2-l4-trace-persona-v0.1|finding and Level 4 evidence]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §3 | Allow routine authorised work; independently check reads, advice, handoffs and action, with no self-grant. | [[academy-foundation-l2-l4-trace-persona-v0.1|finding and Level 4 evidence]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §4 | Use approved knowledge and relevant, optional, learner-controlled memory; do not automatically share private context. | [[academy-foundation-l2-l4-trace-persona-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §3–5 | Beginner access, programme outcomes, verified identity and distinct purchase/eligibility/study journey. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §10–12 | Protect private learning context; permit correction, accessibility and appropriate human support. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §11–13 | Distinguish learner context, protected assessment and authorised content publication. | [[academy-foundation-l2-l4-trace-blueprint-v0.1|finding and Level 4 evidence]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2 | Exclude unapproved, unpublished and protected assessment materials from ordinary Tutor knowledge. | [[academy-foundation-l2-l4-trace-corpus-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §8–9 | Protect assessment material; feedback, challenges, fair treatment and human-controlled certificates. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |

**Outstanding:** Resolve the precise source-to-responsibility mapping, gaps and conflicts before claiming Level 2 completeness. No extra architecture file, system or component is implied by this navigation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Linked approved logical architecture relocated into this Level 2 folder; its content is unchanged. |
