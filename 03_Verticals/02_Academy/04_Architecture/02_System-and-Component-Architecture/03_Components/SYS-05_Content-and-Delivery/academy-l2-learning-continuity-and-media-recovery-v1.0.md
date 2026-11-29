---
title: "Academy Level 2 — Learning continuity and media recovery"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-learning-continuity-and-media-recovery-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-tutor-architecture-v1.2]]", "[[academy-l2-lesson-delivery-and-content-lineage-v1.0]]", "[[academy-l2-learner-onboarding-and-milestones-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-learning-continuity-and-media-recovery-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Learning continuity and media recovery

> **Founder-approved at stated scope (D-479).** Adds source-derived logical lifecycle and handoff details to existing components; does not amend locked sources, settle open decisions or authorise implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Blueprint]] §10 and [[academy-learning-experience-architecture-v1.2|Learning Experience]] §§6–7 distinguish written/audio/Tutor continuity, saved position and interrupted reviewed sessions. The approved [[academy-l2-lesson-delivery-and-content-lineage-v1.0|lesson delivery]] architecture sets the broad fallback; this draft makes the component responsibilities and affected-only failure paths explicit. It does not waive release requirements, select frontend design or promise service availability.

## Failure and recovery responsibilities

| Situation | Logical handling | Boundary |
|---|---|---|
| Normal authorised lesson | CMP-03/06 check current account, programme and entitlement; CMP-10/26 offer approved written teaching and prepared audio together in the programme-defined sequence. | First-release English written and prepared audio are required; no mandatory playback or time-aligned transcript is assumed. Play, pause and replay, seeking where practical and speed where supported need later accessibility/device verification. |
| Audio unavailable | Explain that audio is unavailable; retain authorised written reading where technically possible and offer an appropriate support route. | Outage fallback does not eliminate the prepared-audio first-release requirement. Do not silently substitute unapproved audio or claim a playback capability exists. |
| Tutor unavailable | Explain that the Tutor is unavailable; retain independently authorised written reading where technically possible. A required Tutor-dependent activity may wait under programme rules. | Do not open protected content or change the programme sequence to compensate. Free preview never includes the teaching Tutor. |
| Save failure | On return offer last saved lesson position; allow eligible revisit. If recent progress was not saved, clearly tell the learner and offer a practical next step where possible. | Do not promise recovery of unsaved work; save granularity, cross-device rules, retry, detection and recovery are open. Progress is not competence or formal passing. |
| Reviewed session interruption | CMP-13/15 preserve usable relevant evidence where possible, explain interruption and offer a fair continuation or rescheduling under programme rules. | Do not automatically fail, claim unsaved evidence is recovered or imply a human was live. Defined faculty/assessor review and advance notices continue to apply. |
| Permission or trace unavailable | Block the interaction that needs the unavailable control; do not provide protected data or act under an assumed bypass. Preserve independently authorised functions only if their own controls are available. | No safe alternative is approved by this draft. Do not claim that an unrelated feature is definitely available. |
| Capability restored | Recheck identity, entitlement, applicable organisation, permission and required tracing before affected work resumes. Show relevant known status; if a Founder kill-switch pause applied, obtain Founder restart approval. | No blanket automatic resumption or guaranteed save/review window. The current account/version and programme rules continue to govern. |

## Human handoffs and candidate checks

SYS-05 owns logical delivery and progress; SYS-06 provides permitted Tutor interaction; SYS-07 controls reviewed session/assessment evidence; SYS-08 routes human support and SYS-09 governs pause, trace and recovery. Required/optional activities must be visible, and Continue, page view or completed playback alone is not formal pass. Candidate tests, **not executed**: audio outage with authorised text, Tutor outage with and without required activity, unsaved versus saved progress, cross-account return, interrupted review, permission/trace failure, and restart after Founder pause. Device coverage, notices, accessibility criteria, support capacity and recovery mechanics remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 lifecycle architecture from approved foundational sources; decisions and proposed checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-479); open decisions and unexecuted checks remain. |
