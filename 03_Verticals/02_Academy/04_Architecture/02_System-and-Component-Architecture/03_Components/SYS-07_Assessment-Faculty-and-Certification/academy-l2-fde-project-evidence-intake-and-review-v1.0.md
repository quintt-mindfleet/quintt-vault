---
title: "Academy Level 2 — FDE project evidence intake and human review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-fde-project-evidence-intake-and-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[academy-l2-formal-assessment-and-certification-v1.0]]", "[[academy-l2-fde-scenario-choice-and-evidence-continuity-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-fde-project-evidence-intake-and-review-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# FDE project evidence intake and human review

> **Founder-approved at stated scope (D-484).** Logical boundaries only; no operational controls, execution or release are authorised.

## Source and identified gap

[[academy-assessment-and-certification-architecture-v1.2|Assessment]] §5 and §11 specifies FDE's continuing fictional project, ZIP, evidence walkthrough, actual run/test evidence and asynchronous Professional Review. [[academy-l2-formal-assessment-and-certification-v1.0|Formal assessment architecture]] lists these programme-specific boundaries but leaves their intake-to-review relationships and safe-handling decision points implicit. This draft joins CMP-15/16 and independently controlled file interfaces, without creating an assessment standard, execution environment or technical file-handling design.

## Logical flow

| Transition | Responsibility and evidence | Boundary |
|---|---|---|
| Disclose formal activity | SYS-07 relates the applicable approved programme standard, required project evidence, permitted assistance, review and recording conditions to the learner's work. | Explain formal purpose and human role before evidence counts. A project contribution or practice activity is not automatically a submission or a pass. No capstone, viva or mandatory live demonstration is introduced. |
| Submit evidence | CMP-15 receives a learner's authorised project ZIP and relevant walkthrough/evidence with applicable programme/scenario context. CMP-03 checks actor and current permitted submission scope; CMP-24 is the independently protected file boundary. | The ZIP's mere receipt does not prove it is safe, complete, reviewable or passing. Safe file handling and integrity verification require design and separately authorised testing; do not automatically execute uploaded code. Acceptance, cutoff and submission-validity procedure remain open. |
| Professional Review | Under the applicable rules the initial review is an asynchronous recorded AI-conducted conversation; CMP-15 relates relevant review evidence to the submitted work. | Disclose AI, recording, standards and human decision. Do not automatically add ordinary private Tutor chats or misrepresent the interaction as live human review. AI observations remain distinguishable from learner evidence. |
| Human evaluation | CMP-16 establishes approved assessor assignment; CMP-03 checks current role, work and conflict before CMP-15 provides relevant authorised underlying evidence. The assigned human applies the approved FDE standard and records outcome and reasons. | A reviewable record of at least one actual relevant application run or test is required for certification, not proof of a pass or production readiness. OpenCode 0–4 ratings and unable-to-assess are advisory; no automatic average or certificate. Faculty status alone is not an assessor grant; no self-assessment. |
| Incomplete, interrupted or after expiry | Route unreadable or insufficient evidence to an authorised human; preserve available evidence and communicate pending or unable-to-assess where appropriate. A valid timely submission may be reviewed and communicated after expiry. | Interruption is not automatic failure; post-expiry review does not automatically extend general course access or submission/reassessment deadlines. Resolution, safe file handling, retention and capacity remain open. |

## Dependencies and candidate checks

SYS-01 enforces independent permissions, SYS-05 supplies approved content and scenario context, SYS-07 governs assessment, SYS-09 records minimised trace and SYS-11 supplies separately controlled file interfaces. Candidate checks, **not executed**: unassigned assessor denied, unsafe or unreadable ZIP held for appropriate review, missing run/test evidence not certified, AI score not automatic outcome, learner response versus AI interpretation, timely submission after expiry, cross-organisation access denied and trace failure. India learner-data/AI-processing direction applies; the fictional-project exception does not automatically extend to learner records or review conversations. No ZIP upload, code execution, model call, database or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 architecture for Founder review; proposed checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-484); open decisions and unexecuted checks remain. |
