---
title: "Academy — Learner in-lesson prompt preference"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-learner-in-lesson-prompt-preference-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related: ["[[academy-tutor-architecture-v1.2]]", "[[academy-l2-tutor-teaching-and-context-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-06_AI-Teaching-and-Knowledge/academy-l2-learner-in-lesson-prompt-preference-v1.0.md"
tags: [academy, architecture, level-2, requirements, locked]
---

# Learner in-lesson prompt preference

> **Founder-approved at stated scope (D-490).** Source-derived architecture only; no implementation, completed tests or release is authorised.

## Source and comparison

[[academy-tutor-architecture-v1.2|Approved Level 1 foundation]]; [[academy-l2-tutor-teaching-and-context-v1.0|existing approved Level 2 boundary]].

Tutor Foundation §3 says learners may reduce or turn off optional prompts without suppressing required milestone sessions or essential account, programme and assessment notices. The existing teaching boundary supports selection of teaching approach; [[academy-l2-learning-reminder-eligibility-and-stop-v1.0|optional email reminders]] governs a different communication. Neither establishes this full in-lesson distinction in the reviewed wording.

| Stage | Logical handling | Boundary |
|---|---|---|
| Classify | CMP-13 distinguishes optional contextual in-lesson prompts from a learner-requested response, programme-required milestone session and essential account/programme/assessment notice; CMP-09 supplies applicable programme rules. | Do not label a required item optional merely to suppress it, or turn optional prompts into hidden prerequisites. |
| Choose and apply | CMP-13 and CMP-26 present an understandable learner choice to reduce or turn off optional prompts; check the current preference before offering them in the relevant authorised account and context. | A choice affects optional prompts, not essential notices or required milestone sessions. The learner may still ask for help. Preference details, scope, defaults and storage remain open. |
| Change or unavailable | Respect a later revised choice in subsequently evaluated optional prompts; where preference cannot be established, do not assert a choice was applied, and present an honest next step subject to later policy. | Do not assume email opt-out and in-lesson preference are the same; access, identity and privacy checks remain independent. |

Candidate checks, not executed: opt-out with required milestone still presented; reduced versus off; learner-initiated help; essential notice; preference change; separate email opt-out; unavailable preference. Exact presentation, preference semantics, timing and accessibility require review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived clarification for review; open decisions and proposed checks remain. |
| v1.0 | 2026-11-23 | Founder approved this source-derived Level 2 clarification at its stated scope (D-490); open choices and candidate checks remain. |
