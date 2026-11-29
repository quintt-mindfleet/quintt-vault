---
title: "Academy Level 2 — Learner memory and record boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-learner-memory-and-record-boundaries-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-tutor-architecture-v1.2]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-l2-tutor-teaching-and-context-v1.0]]", "[[academy-l2-scoped-authorisation-boundaries-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-06_AI-Teaching-and-Knowledge/academy-l2-learner-memory-and-record-boundaries-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Learner memory and record boundaries

> **Founder-approved at stated scope (D-475).** Adds logical detail to existing components without amending locked sources, selecting unresolved policies or authorising implementation. Candidate checks have not been executed.

## Purpose and source

[[academy-tutor-architecture-v1.2|Tutor]] §9, [[academy-learning-experience-architecture-v1.2|Learning Experience]] §10 and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §4 distinguish learning memory from other evidence. The approved [[academy-l2-tutor-teaching-and-context-v1.0|Tutor Level 2 architecture]] states these protections but does not set out the lifecycle of learner inspection, correction, removal and stopping optional personalisation. This draft assigns those actions to existing CMP-13, CMP-03 and relevant evidence owners; it is not a schema, legal policy or permission to collect learner data.

## Separate purposes and authority

| Record/context | Purpose and logical owner | Boundary |
|---|---|---|
| Optional personalisation memory | CMP-13 uses relevant, authorised and revisable learner preferences/context to support teaching within the approved sequence. | Not a full chat transcript, diagnosis or automatically durable sensitive circumstance. Do not silently share across personas, B2C/B2B accounts or organisations. |
| Private conversation | CMP-13 provides authorised conversation continuity where retention is separately justified. | Ordinary conversation is not automatically sent to faculty or sponsor or converted into durable memory, formal assessment or blanket audit content. Retention and legal basis are open. |
| Programme progress | CMP-10 records authorised programme content/activity status according to programme rules. | Not synonymous with optional memory, mastery or formal assessment outcome; account and programme versions remain distinct. |
| Disclosed session evidence | CMP-15 supports relevant evidence for a designated Tutor-led session after advance notice and faculty assignment; brief separates actual responses, AI observation and uncertainty. | Assigned human can inspect relevant underlying material and challenge the brief. Private ordinary chats are not automatically included. |
| Formal assessment and audit | CMP-15/17 maintain authorised formal evidence and decisions; CMP-20 maintains minimised purpose-appropriate trace. | Their purposes, permitted access and lawful retention differ from optional memory. Removing optional memory does not automatically delete or alter independently governed assessment, progress or audit records. |

## Memory lifecycle

1. **Establish context and choice:** CMP-03 checks the actual learner, separate account, purpose, current entitlement, applicable consent and each access boundary. Explain the intended optional personalisation purpose and controls; precise notice, lawful basis, fields and timing require separate policy and review. Do not infer durable consent from account creation or sponsorship.
2. **Propose and use relevant context:** CMP-13 may use permitted preferences or learner-provided context only for the applicable learning purpose. Distinguish what the learner supplied from AI inference. An inference remains revisable, is not a diagnosis or an automatic restriction on programme entry, and is not automatically disclosed to a sponsor.
3. **Inspect:** Give the learner an authorised way to inspect applicable saved personalisation context in the correct account. Identity and resource scope are checked independently; display only appropriate information without exposing other people's data.
4. **Correct or remove:** Accept an authorised request to correct or remove applicable saved context and communicate the supported status. Apply a controlled, traceable process appropriate to the request. Do not promise a specific deletion deadline or treatment of separately governed records before policy is decided.
5. **Stop optional personalisation:** Honour the learner's choice to stop optional personalisation; do not infer consent to further use because other learning continues. Required progress, formal evidence and minimised audit handling remain governed by their distinct purposes, lawful basis and controls.
6. **Handoff or change of access:** Independently check recipient, purpose, consent, account and organisation before sharing any necessary information. When entitlement or relationship ends, stop further access dependent on it; preserve independently authorised functions. No automatic transfer follows between accounts or personas.

## Failures and candidate checks

A required permission or trace failure blocks the affected interaction absent an approved alternative; explain uncertainty without promising an outcome. CMP-20 records minimised request/action/outcome, not a full chat by default. Open: precise rights and notices, retention/disposal, identity verification, permissible fields, correction handling and human review. Candidate checks, **not executed**: inspect own memory, correct inference, stop optional personalisation, preserve separate assessment evidence, deny sponsor access to raw memory/chat, cross-organisation isolation, revoked entitlement and failed trace. Use synthetic information unless separately authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 lifecycle and handoff responsibilities; decisions and checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-475); open decisions and unexecuted checks remain. |
