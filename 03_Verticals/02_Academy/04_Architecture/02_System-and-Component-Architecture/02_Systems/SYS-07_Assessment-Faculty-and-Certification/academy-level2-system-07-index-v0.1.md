---
title: "Academy Level 2 — SYS-07 Assessment, Faculty and Certification navigation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-sys-07-assessment-faculty-architecture-v1.0]]", "[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-07_Assessment-Faculty-and-Certification/academy-level2-system-07-index-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# SYS-07 — Assessment, Faculty and Certification

**Level 2 authority:** [[academy-system-and-component-architecture-v1.1|integrated system/component architecture §6]]. **Approved logical system architecture (in this folder):** [[academy-sys-07-assessment-faculty-architecture-v1.0|open system architecture]]. **Related Level 3 source:** [[academy-sys-07-assessment-faculty-specification-v1.0|approved system specification]]. The architecture was relocated without content changes; the system specification remains in its existing location. Both retain their original scope and status.

**Components:** [[academy-level2-components-system-07-index-v0.1|component navigation for this system]].

## Foundational source mapping (draft review)

These rows come from the grouped source traces, not a verified exhaustive clause-by-clause inventory. A system reference does not independently approve an operation or imply implementation.

| Foundation and section | Mapped responsibility from prior trace | Detailed trace |
|---|---|---|
| [[academy-operating-architecture-v1.1|Operating]] §2–3 | Quintuple owns programme, faculty and assessment; direct and sponsored learner relationships stay separate. | [[academy-foundation-l2-l4-trace-operating-v0.1|finding and Level 4 evidence]] |
| [[academy-operating-architecture-v1.1|Operating]] §3–4 | Manage the learner journey from account/invitation, entitlement and learning to assessment and certificate. | [[academy-foundation-l2-l4-trace-operating-v0.1|finding and Level 4 evidence]] |
| [[academy-authorization-architecture-v1.2|Authorization]] §4.5–4.6; §5 | Quintuple assigns faculty/assessors; payment, invitation, programme entitlement, seat and credit are distinct. | [[academy-foundation-l2-l4-trace-authorization-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §7 | Distinguish private Tutor support from disclosed faculty-reviewed milestones and formal evidence. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §8–9 | Keep practice, assessment, progress and competence separate; fair feedback and challenge. | [[academy-foundation-l2-l4-trace-learning-v0.1|finding and Level 4 evidence]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §7–9 | Examples are illustrative; FDE activity and ordered content follow approved curriculum, not dynamic redesign. | [[academy-foundation-l2-l4-trace-blueprint-v0.1|finding and Level 4 evidence]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §11–13 | Distinguish learner context, protected assessment and authorised content publication. | [[academy-foundation-l2-l4-trace-blueprint-v0.1|finding and Level 4 evidence]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §2–3 | AG and FDE have programme-specific objectives; verified full AG completion gates FDE study beyond free preview. | [[academy-foundation-l2-l4-trace-programme-v0.1|finding and Level 4 evidence]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §4 | Separate source evidence, curriculum, teaching assets, practice, protected assessment and internal drafts. | [[academy-foundation-l2-l4-trace-programme-v0.1|finding and Level 4 evidence]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2 | Exclude unapproved, unpublished and protected assessment materials from ordinary Tutor knowledge. | [[academy-foundation-l2-l4-trace-corpus-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §2–4 | Distinguish practice, reviewed Tutor session and formal assessment; notify beforehand when evidence counts. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §5–7 | Programme standards and evidence support explicitly assigned human decisions; AI advice is not a pass. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §5 | FDE ZIP evidence includes at least one relevant actual run/test; asynchronous AI Professional Review followed by human decision. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §6 | Separate paid-content progress and B2B credit bands from mastery, practice and assessment. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §8–9 | Protect assessment material; feedback, challenges, fair treatment and human-controlled certificates. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §10–11 | Govern assessment changes, evidence retention, reviewer capacity, location and release evidence. | [[academy-foundation-l2-l4-trace-assessment-v0.1|finding and Level 4 evidence]] |
| [[academy-tutor-architecture-v1.2|Tutor]] §8 | Separate private tutoring from disclosed faculty-reviewed sessions and formal assessment with human decision. | [[academy-foundation-l2-l4-trace-tutor-v0.1|finding and Level 4 evidence]] |
| [[academy-tutor-architecture-v1.2|Tutor]] §9 | Keep private conversation, optional memory, progress, formal evidence and audit distinct; authorised learner controls. | [[academy-foundation-l2-l4-trace-tutor-v0.1|finding and Level 4 evidence]] |

**Outstanding:** Resolve the precise source-to-responsibility mapping, gaps and conflicts before claiming Level 2 completeness. No extra architecture file, system or component is implied by this navigation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Linked approved logical architecture relocated into this Level 2 folder; its content is unchanged. |
