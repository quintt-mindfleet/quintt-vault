---
title: "Academy Level 2 — SYS-05 Content and Delivery navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-sys-05-content-delivery-architecture-v1.0]]", "[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-05_Content-and-Delivery/academy-level2-system-05-index-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-05 — Content and Delivery

**Level 2 authority:** [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]]. **Approved logical system architecture (in this folder):** [[academy-sys-05-content-delivery-architecture-v1.0|open system architecture]]. **Related Level 3 source:** [[academy-sys-05-content-delivery-specification-v1.0|approved system specification]]. The architecture was relocated without content changes; the system specification remains in its existing location. Both retain their original scope and status.

**Components:** [[academy-level2-components-system-05-index-v0.1|component navigation for this system]].

## Foundational source mapping (draft review)

These rows come from the grouped source traces, not a verified exhaustive clause-by-clause inventory. A system reference does not independently approve an operation or imply implementation.

| Foundation and section | Mapped responsibility from prior trace | Detailed trace |
|---|---|---|
| [[academy-operating-architecture-v1.1|Operating]] §3–4 | Manage the learner journey from account/invitation, entitlement and learning to assessment and certificate. | [[academy-foundation-l2-l4-trace-operating-v0.1|finding and Level 4 evidence]] |
| [[academy-operating-architecture-v1.1|Operating]] §5–6 | Govern knowledge, permitted disclosure, trace, human corrections and production lineage. | [[academy-foundation-l2-l4-trace-operating-v0.1|finding and Level 4 evidence]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §4 | Use approved knowledge and relevant, optional, learner-controlled memory; do not automatically share private context. | [[academy-foundation-l2-l4-trace-persona-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §3–5 | Beginner access, programme outcomes, verified identity and distinct purchase/eligibility/study journey. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §5–6 | Deliver approved written lesson, prepared audio, progress and learner-controlled continuity. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §7 | Distinguish private Tutor support from disclosed faculty-reviewed milestones and formal evidence. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §8–9 | Keep practice, assessment, progress and competence separate; fair feedback and challenge. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §10–12 | Protect private learning context; permit correction, accessibility and appropriate human support. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §2–6 | Use governed lesson phases and fixed programme sequence with appropriate practice and learner control. | [[academy-foundation-l2-l4-trace-blueprint-v0.1|finding and Level 4 evidence]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §7–9 | Examples are illustrative; FDE activity and ordered content follow approved curriculum, not dynamic redesign. | [[academy-foundation-l2-l4-trace-blueprint-v0.1|finding and Level 4 evidence]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §10 | Keep written English, Tutor script and audio lineage, preserving versions and continuity. | [[academy-foundation-l2-l4-trace-blueprint-v0.1|finding and Level 4 evidence]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §11–13 | Distinguish learner context, protected assessment and authorised content publication. | [[academy-foundation-l2-l4-trace-blueprint-v0.1|finding and Level 4 evidence]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §2–3 | AG and FDE have programme-specific objectives; verified full AG completion gates FDE study beyond free preview. | [[academy-foundation-l2-l4-trace-programme-v0.1|finding and Level 4 evidence]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §4 | Separate source evidence, curriculum, teaching assets, practice, protected assessment and internal drafts. | [[academy-foundation-l2-l4-trace-programme-v0.1|finding and Level 4 evidence]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §5–6 | English written lessons authoritative; derive versioned scripts and prepared audio; controlled translation and media. | [[academy-foundation-l2-l4-trace-programme-v0.1|finding and Level 4 evidence]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §7–8 | Quality, approval, traceability and authorised content change; assess impacts and preserve versions. | [[academy-foundation-l2-l4-trace-programme-v0.1|finding and Level 4 evidence]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §1–2 | Tutor uses authorised programme material and permitted general knowledge with appropriate source boundaries. | [[academy-foundation-l2-l4-trace-corpus-v0.1|finding and Level 4 evidence]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2 | Exclude unapproved, unpublished and protected assessment materials from ordinary Tutor knowledge. | [[academy-foundation-l2-l4-trace-corpus-v0.1|finding and Level 4 evidence]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2–4 | Human-approved corrections, withdrawal, version lineage and scoped allow/deny safety evidence. | [[academy-foundation-l2-l4-trace-corpus-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §2–4 | Distinguish practice, reviewed Tutor session and formal assessment; notify beforehand when evidence counts. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §6 | Separate paid-content progress and B2B credit bands from mastery, practice and assessment. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-tutor-architecture-v1.2|Tutor]] §3–6 | Lumi uses seven behaviour families and 16 styles as appropriate; learners can ask for alternative explanations. | [[academy-foundation-l2-l4-trace-tutor-v0.1|finding and Level 4 evidence]] |
| [[academy-tutor-architecture-v1.2|Tutor]] §9 | Keep private conversation, optional memory, progress, formal evidence and audit distinct; authorised learner controls. | [[academy-foundation-l2-l4-trace-tutor-v0.1|finding and Level 4 evidence]] |
| [[academy-tutor-architecture-v1.2|Tutor]] §10 | Reminders and re-engagement should be balanced, contextual and under learner control. | [[academy-foundation-l2-l4-trace-tutor-v0.1|finding and Level 4 evidence]] |

**Outstanding:** Resolve the precise source-to-responsibility mapping, gaps and conflicts before claiming Level 2 completeness. No extra architecture file, system or component is implied by this navigation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Linked approved logical architecture relocated into this Level 2 folder; its content is unchanged. |
