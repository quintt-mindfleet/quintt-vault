---
title: "Academy Level 2 — Learning Experience architecture view"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-lesson-experience-and-content-blueprint-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/04_Learning-Experience/academy-level2-view-learning-v0.1.md"
tags: [academy, architecture, navigation, level-2, draft]
---

# Learning Experience — Level 2 view

This navigation brings existing Level 1 and Level 2 sources together. Mappings below repeat the **draft grouped trace** as an index, not a new approved architecture, exhaustive reconciliation or proof of coverage.

**Level 2 architecture:** [[academy-l2-lesson-delivery-and-content-lineage-v1.0]] supplements the existing system architecture.

**Related Level 2 architecture documents:** [[academy-l2-learner-onboarding-and-milestones-v1.0]], [[academy-l2-formal-assessment-and-certification-v1.0]].

**Approved architecture (D-474):** [[academy-l2-governed-learner-journey-v1.0]].

**Approved Level 2 lifecycle architecture (D-475):** [[academy-l2-learner-memory-and-record-boundaries-v1.0]], [[academy-l2-reviewed-learning-session-evidence-v1.0]].

**Tutor Level 2 architecture (D-476):** [[academy-l2-tutor-style-selection-and-safeguards-v1.0|Style selection and safeguards]].

**Approved Level 2 architecture (D-477):** [[academy-l2-ordered-lesson-content-boundaries-v1.0]], [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]].

**Approved Level 2 architecture (D-479):** [[academy-l2-learning-continuity-and-media-recovery-v1.0]], [[academy-l2-assessment-fairness-and-review-handoffs-v1.0]].

**New Level 2 drafts:** [[academy-l2-current-context-and-revocation-v0.1]], [[academy-l2-content-release-dependency-and-withdrawal-v0.1]].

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
