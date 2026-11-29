---
title: "Academy Level 2 — Learning Experience architecture view"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-level2-view-learning-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-lesson-experience-and-content-blueprint-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/04_Learning-Experience/academy-level2-view-learning-v1.0.md"
tags: [academy, architecture, navigation, level-2, locked]
---

# Learning Experience — Level 2 view

This **Founder-approved Level 2 architecture view** synthesises existing source-linked system and component responsibilities at stated scope (D-481); its linked grouped trace is not exhaustive reconciliation or evidence of implementation.

**Level 2 architecture:** [[academy-l2-lesson-delivery-and-content-lineage-v1.0]] supplements the existing system architecture.

**Related Level 2 architecture documents:** [[academy-l2-learner-onboarding-and-milestones-v1.0]], [[academy-l2-formal-assessment-and-certification-v1.0]].

**Approved architecture (D-474):** [[academy-l2-governed-learner-journey-v1.0]].

**Approved Level 2 lifecycle architecture (D-475):** [[academy-l2-learner-memory-and-record-boundaries-v1.0]], [[academy-l2-reviewed-learning-session-evidence-v1.0]].

**Tutor Level 2 architecture (D-476):** [[academy-l2-tutor-style-selection-and-safeguards-v1.0|Style selection and safeguards]].

**Approved Level 2 architecture (D-477):** [[academy-l2-ordered-lesson-content-boundaries-v1.0]], [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]].

**Approved Level 2 architecture (D-479):** [[academy-l2-learning-continuity-and-media-recovery-v1.0]], [[academy-l2-assessment-fairness-and-review-handoffs-v1.0]].

**Approved Level 2 architecture (D-480):** [[academy-l2-current-context-and-revocation-v1.0]], [[academy-l2-content-release-dependency-and-withdrawal-v1.0]].

## Level 2 learning experience architecture — approved at stated scope

[[academy-learning-experience-architecture-v1.2|Learning Experience]] and the [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Blueprint]] define the experience and approved boundaries. This view synthesises the shared components and does not amend approved lessons or select an interface design.

| Learner stage | Component handoff and result | Boundary |
|---|---|---|
| Onboard and choose | CMP-26 presents a guided introduction and relevant recommendations; CMP-03/06 check account and programme eligibility. FDE can suggest an approved scenario by industry while allowing free choice. | Onboarding fields, notice and optionality remain open. Diagnostics are revisable, not diagnoses or default barriers. Controlled scenario changes need consequences/evidence handling, still to be specified. |
| Learn lesson | CMP-09 supplies approved lesson/script/audio lineage; CMP-10 delivers authorised written and prepared audio in the approved order. | Written English is authoritative; teaching precedes practice. Free preview is two lessons per AG/FDE with no teaching Tutor. No mandatory playback or fixed screen count is assumed. |
| Ask and practise | CMP-13/14 provide independently authorised paid Tutor help and approved relevant content; learner can request another explanation or approach. | Tutor adapts support, not required programme order; private help is not automatically formal evidence or sent to faculty/sponsor. Content progress, practice and competence remain distinct. |
| Milestone learning session | CMP-26 offers a programme-defined available window and advance disclosure; CMP-13 conducts the AI interaction and CMP-15/16 route relevant evidence to assigned faculty. | Brief separates learner response, AI observation and uncertainty; faculty may inspect underlying evidence and challenge it. Every designated session is reviewed; whether progression waits is programme-specific, not a universal gate. |
| Formal assessment and outcome | CMP-15/17 apply programme-defined notice, standards and protected evidence and route to an approved assigned human assessor. | A session counts formally only with prior notice, defined evidence/standards, assigned approved assessor and applicable feedback/challenge route. AI cannot independently certify. |
| Continuity and support | CMP-10 offers last saved position and revisit subject to entitlement; SYS-08 offers appropriate support. | Inform learner if progress was not saved; do not promise recovery. During Tutor/audio outage, authorised reading may continue where technically possible. Required permission/trace failure blocks the affected interaction. |

**Programme distinctions:** AG and FDE are separate programmes; FDE learner purchase is an AG+FDE bundle, and beyond free FDE preview full AG completion is verified, certificate may be pending. FDE build/test work uses local desktop/laptop and approved programme evidence; written learning is intended for mobile/desktop. No legacy capstone/viva or mandatory live demo is introduced.

**Open:** programme-specific progression, milestones, onboarding notice and optionality, accessibility, saving, support/review capacity and lawful data handling. See [[academy-l2-learner-onboarding-and-milestones-v1.0|onboarding and milestones]] and [[academy-l2-learning-continuity-and-media-recovery-v1.0|continuity]]. No learner journey or test has been run.

## Foundational inputs and draft traces

- [[academy-learning-experience-architecture-v1.2|Learning source]] → [[academy-foundation-l2-l4-trace-learning-v0.1|Level 2/4 trace and open findings]]
- [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint source]] → [[academy-foundation-l2-l4-trace-blueprint-v0.1|Level 2/4 trace and open findings]]

## Mapped responsibilities

| Source section | Requirement grouping | Logical systems and component navigation |
|---|---|---|
| [[academy-learning-experience-architecture-v1.2|Learning]] §3–5 | Beginner access, programme outcomes, verified identity and distinct purchase/eligibility/study journey. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-01, CMP-03]]; [[academy-level2-system-04-index-v0.1|SYS-04]] / [[academy-level2-components-system-04-index-v0.1|CMP-06, CMP-08]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-10, CMP-26]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §5–6 | Deliver approved written lesson, prepared audio, progress and learner-controlled continuity. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10, CMP-26]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §7 | Distinguish private Tutor support from disclosed faculty-reviewed milestones and formal evidence. | [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-26]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §8–9 | Keep practice, assessment, progress and competence separate; fair feedback and challenge. | [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15, CMP-17]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-10]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] §10–12 | Protect private learning context; permit correction, accessibility and appropriate human support. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-18]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-26]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §2–6 | Use governed lesson phases and fixed programme sequence with appropriate practice and learner control. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10, CMP-26]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §7–9 | Examples are illustrative; FDE activity and ordered content follow approved curriculum, not dynamic redesign. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §10 | Keep written English, Tutor script and audio lineage, preserving versions and continuity. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §11–13 | Distinguish learner context, protected assessment and authorised content publication. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-26]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]] |

The corpus boundary and lesson blueprint appear in all applicable views without copying their source files. Level 4 requirements remain in their current authoritative locations, referenced from the linked traces; Level 4 organisation is not performed in this Level 2 work. Any genuinely missing responsibility or conflict is an open finding to discuss with the Founder, not permission to redraft.

## Approved logical system architecture files

The actual approved files are stored once in their respective Level 2 system folders; these links do not imply exclusive ownership by this foundation.

- [[academy-sys-01-identity-access-architecture-v1.0|SYS-01 system architecture]]
- [[academy-sys-04-programme-entitlements-architecture-v1.0|SYS-04 system architecture]]
- [[academy-sys-05-content-delivery-architecture-v1.0|SYS-05 system architecture]]
- [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 system architecture]]
- [[academy-sys-07-assessment-faculty-architecture-v1.0|SYS-07 system architecture]]
- [[academy-sys-08-support-governance-architecture-v1.0|SYS-08 system architecture]]
- [[academy-sys-11-infrastructure-operations-architecture-v1.0|SYS-11 system architecture]]

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Added direct links to relocated approved system architecture files. |
| v0.1 | 2026-11-23 | Linked newly drafted Level 2 architecture detail. |
| v0.1 | 2026-11-23 | Linked additional source-derived Level 2 drafts for review. |
| v0.1 | 2026-11-23 | Linked next batch of source-derived Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked style-specific Level 2 architecture draft. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Expanded this navigation into a substantive source-linked Level 2 architecture view for Founder review. |
| v1.0 | 2026-11-23 | Founder approved this view at stated scope (D-481); open decisions and unexecuted checks remain. |
