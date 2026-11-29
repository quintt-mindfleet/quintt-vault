---
title: "Academy Level 2 — Lesson delivery and content lineage"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-lesson-delivery-and-content-lineage-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-programme-and-content-architecture-v1.3]]", "[[academy-sys-05-content-delivery-architecture-v1.0]]", "[[academy-sys-06-ai-teaching-knowledge-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-lesson-delivery-and-content-lineage-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Lesson delivery and content lineage

> **Founder-approved at stated scope (D-473).** This adds logical detail to approved sources without amending or superseding them. It creates no component, permission, implementation, schema or release approval. If a conflict is found, the approved foundation controls pending a documented decision.

## Why this Level 2 detail is needed

The approved [[academy-sys-05-content-delivery-architecture-v1.0|SYS-05 initial architecture]] assigns content lineage, lesson delivery, progress and surfaces to CMP-09, CMP-10 and CMP-26. It does not itself describe how the blueprint's ordered lesson, distinct media, learner controls and progress boundaries work together. This draft supplies that cross-component logical architecture, drawing on [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Blueprint]] §§3–6, 9–13, [[academy-learning-experience-architecture-v1.2|Learning Experience]] §§5–10 and [[academy-programme-and-content-architecture-v1.3|Programme and Content]] §§3–8. Existing programmes and scripts remain authoritative; no new curriculum is proposed.

## Logical responsibilities and handoffs

| Boundary | Inputs → responsibility → output | Constraint and failure |
|---|---|---|
| Programme authority → CMP-09 content admission | Approved programme structure, ordered lesson and capability relationships → maintain eligible version and source lineage → publishable lesson package. | Programme defines order; FDE may include units. A capability can span lessons, and evidence can span modules. Never let a tutor invent a new required sequence. |
| CMP-09 → CMP-10 lesson delivery | Approved English written master, separately approved script and quality-checked prepared audio with matching source lineage → deliver the authorised version. | English written teaching is authoritative; script is not necessarily verbatim. Team generates/QCs audio and Founder uploads approved output; preserve prior assets and revision lineage, no overwrite. Upload does not approve changed teaching or provider terms. |
| SYS-01 / SYS-04 → CMP-10 and CMP-26 | Current account, programme and entitlement → independent decision for requested material → permitted content or an honest denial. | First two AG and FDE lessons are free for eligible verified users in text and prepared audio, without teaching Tutor; FDE study beyond preview requires verified AG completion. A metadata listing is not permission to read a lesson. |
| CMP-10 / CMP-26 → learner | Approved ordered experience → show written and prepared audio together, required versus optional activities, Continue and revisit. | Relevant teaching precedes practice; common experience is not a fixed number of screens. Playback controls include play, pause and replay, seek and speed where supported. Audio playback is not mandatory. Accessibility and device support require design and testing. |
| CMP-10 ↔ SYS-06 | Current authorised lesson and learning request → separately authorised tutoring within fixed sequence → explanation or practice. | A style or example may adapt, not the required programme order. Private tutoring is not automatically shared with faculty or sponsor. |
| CMP-10 ↔ SYS-07 | Distinct practice, progress and formal evidence → route only disclosed and authorised formal evidence to assigned human review. | Page display, playback completion or Continue alone is neither competence nor formal pass. Programme completion and paid-content weighting are distinct; no thresholds or universal unlock rules invented. |
| CMP-09 ↔ authorised reviewers | Learner report or dependency change → preserve source/version and route for human review → approved correction, withdrawal or explicit unresolved status. | A report is not proof of error; tutor cannot silently rewrite teaching. Review authority, learner version transition and rollback remain open. |

## Continuity and protective boundaries

Offer a return to a saved position and revisit subject to entitlement. If progress was not saved, tell the learner rather than claiming recovery. When Tutor or audio is unavailable, keep authorised reading available where technically possible and explain limitations; this does not waive the prepared-audio release requirement. Required authorisation or trace failures block the affected protected interaction unless an approved safe process exists. Distinguish learner-visible teaching, permitted Tutor context, faculty material and protected assessment keys; content location or metadata is not enforcement.

## Decisions and candidate checks

Open: publication authority and severity rules; structure and stable identifiers; change handling for enrolled learners; save granularity, devices, accessibility and recovery; programme-specific progression and weights; audio provider identity, terms, rights and location. India data and AI-processing direction remains controlling; provider use is not approved by this draft.

Before release, human review and unexecuted checks should cover approved order and source lineage; free preview with no Tutor; FDE gate beyond preview; text/audio version match and no overwrite; optional versus required labelling; practice versus formal evidence; saved and unsaved progress on outage; scoped access including assessment keys; and controlled correction without silently changing learner conditions. These are proposed checks, not test results.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted missing Level 2 logical detail from the named foundations; open decisions and checks remain unapproved and unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
