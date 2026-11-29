---
title: "Academy Level 2 — Learner onboarding and milestone experience"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-learner-onboarding-and-milestones-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-learning-experience-architecture-v1.2]]", "[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[academy-tutor-architecture-v1.2]]", "[[academy-sys-05-content-delivery-architecture-v1.0]]", "[[academy-sys-07-assessment-faculty-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-learner-onboarding-and-milestones-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Learner onboarding and milestone experience

> **Founder-approved at stated scope (D-473).** Extends the existing logical components without changing approved sources, selecting screens or authorising implementation.

## Source and need

[[academy-learning-experience-architecture-v1.2|Learning Experience]] §§5–12 describes onboarding, programme-specific milestone sessions, human review and first-release FDE scenario choices. The initial SYS-05 architecture assigns CMP-26 experience surfaces, but does not describe these handoffs. This document adds the logical learner journey across CMP-26, CMP-13, CMP-15 and CMP-16. The [[academy-l2-lesson-delivery-and-content-lineage-v1.0|lesson delivery draft]] covers lesson and media delivery; [[academy-l2-formal-assessment-and-certification-v1.0|assessment draft]] covers formal outcome decisions.

## Journey and boundaries

| Stage | Logical responsibility and outcome | Limits and failure |
|---|---|---|
| Onboarding | After signup, offer a guided introduction and meaningful recommendations. Clarify purpose and applicable notice for each requested input, including optionality when determined. Let the learner explore eligible alternatives. | Onboarding questions, purposes and optionality remain open. Learner-supplied context and diagnostics are revisable, not a diagnosis or automatic entry barrier. B2C and B2B contexts remain separate. |
| Starting point and destination | Explain programme capability, objectives and applicable completion expectations. If an approved diagnostic is offered, use it to suggest help or review. | Recommendations do not change programme order or create an undisclosed prerequisite. Programme-specific criteria and exact diagnostic are not selected. |
| FDE scenario choice | Present approved FDE scenario packs and an industry-based suggested default while permitting free choice. If an authorised controlled change occurs, explain consequences and preserve relevant evidence. | Do not invent scenario-change rules or alter approved scenario packs. Consequences and version handling require specification. |
| Learning and progress | Surface authorised lesson status, upcoming programme requirements, practice and relevant progress; support revisit under programme rules. | Content completion, practice, demonstrated competence and formal outcome are different. Free progress can carry forward after purchase within the same account and programme version; do not transfer across accounts. Mobile/desktop support for AG and FDE written learning is intended; FDE build/test work needs desktop or laptop. |
| Milestone reached | Check the applicable programme's actual milestone conditions; offer an available session window and inform the learner of AI identity, purpose, faculty review and whether it counts formally before the interaction. | Do not invent milestone count, universal review-before-progression rule, staff capacity or guaranteed time. Programmes determine and disclose any required wait. |
| Session and interruption | CMP-13 conducts the AI-led interaction under approved rules; preserve available relevant evidence on interruption and offer continuation/rescheduling according to programme rules. | A later human review is not a live human session. Do not automatically fail a learner or promise recovery of unsaved work. |
| Human review and feedback | Route relevant evidence to assigned Quintuple faculty; brief separates learner statements/actions, AI observations and uncertainty. Human can inspect supporting evidence, challenge the brief, provide feedback and arrange follow-up. Show status and notify delays appropriately. | Each designated session receives faculty review; private ordinary tutoring is not automatically shared. Formal assessment requires disclosure and separately approved/assigned assessor as set out in the assessment architecture. |
| Support and degraded experience | When Tutor or audio is unavailable, retain authorised written reading where technically possible, explain the affected function and offer an appropriate support route. | Do not waive first-release prepared audio, bypass failed required permission/trace, or claim a particular human response time. |

## Dependencies and validation

SYS-01/04 check current account and entitlement; SYS-05 presents the experience; SYS-06 provides permitted Tutor interaction; SYS-07 manages assignments and human review; SYS-08 provides human support and SYS-10 permitted notices. Exact onboarding fields, consent/legal basis, accessibility criteria, scenario change consequences, milestone windows, faculty capacity, notification timing and retention remain open. Candidate checks—not executed—include revisable onboarding, choice among approved FDE scenarios, no cross-account progress carryover, up-front review notice, separation of evidence from AI interpretation, interrupted session, programme-specific progression and appropriate outage notice.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 onboarding and milestone handoffs from the approved learning foundation. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
