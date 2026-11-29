---
title: "Academy Level 2 — Content release dependencies and withdrawal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-content-release-dependency-and-withdrawal-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-programme-and-content-architecture-v1.3]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-l2-programme-content-change-and-localisation-v1.0]]", "[[academy-l2-ordered-lesson-content-boundaries-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-content-release-dependency-and-withdrawal-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Content release dependencies and withdrawal

> **Founder-approved at stated scope (D-480).** Adds source-derived logical boundary and handoff detail without amending locked sources or authorising implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-programme-and-content-architecture-v1.3|Programme and Content]] §§4–8 and [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] §§1–2 require source/version lineage, controlled publication, impact review and withdrawal of materially wrong material where appropriate. [[academy-l2-programme-content-change-and-localisation-v1.0|Content change and localisation]] defines the broad lifecycle; this draft details how CMP-09, CMP-14 and CMP-15 coordinate dependency review and release/withdrawal without inventing a publishing system or revising locked AG/FDE content.

## Dependency boundaries

| Situation | Logical handling | Limit |
|---|---|---|
| Material proposed for admission | CMP-09 relates source, rights, programme/capability, English written lesson version, review and intended audience; an authorised human evaluates the item before use. | Vault presence, classification or source reference alone is not publication approval; unknown approval/access is denied. English written content is the master meaning and Tutor script is separate. |
| Release candidate and dependent assets | Review applicable script, prepared audio, translation, practice, Tutor corpus and assessment relationships against the approved source and intended learner version. CMP-14 retrieves only the released/authorised scope; CMP-15 protects formal standards and keys. | This is a logical dependency, not a fixed storage schema or claim that all assets must be regenerated. Each release, access and assessment decision remains separately governed. |
| Proposed material correction | Record report, affected source/version and reason; an authorised human assesses accuracy, rights and impacts on lessons, scripts, translations, audio, practice, formal assessment and learner materials. | A report or AI suggestion is not a proven error or authorisation to rewrite content. Substantive changes need Founder or expressly delegated content approval. |
| Assessment or translation impacted | Refer changes that could affect assessment meaning, evidence or standards to authorised review; translations preserve assessed meaning and require appropriate language fairness review. | Do not let Tutor silently alter assessment rules, keys or learner conditions. Specific reviewer, tests, standard version and impact procedure remain open. |
| Withdrawal or correction approved | If appropriate, an authorised human directs withdrawal of a materially wrong item from future use or a controlled correction. Maintain source/release lineage and applicable status and communicate appropriately. | Do not silently move all learners to another version, erase earlier evidence or imply a completed rollback. Learner version transition, notice, delivery and verification remain open. |
| Audio replaced | Team corrects, reviews and approves replacement prepared audio; Founder uploads approved output under the stated process, with source-script version and non-overwriting audio revision. | Audio QC does not approve changed curriculum or provider terms. Edge-TTS.com operator, rights and geography remain unverified; no audio generation, upload or S3 access is authorised here. |

## Verification and outstanding choices

Candidate checks, **not executed**: source/script conflict; unapproved content admission; changed lesson with affected assessment and audio; language meaning impact; withdrawal with an enrolled learner; protected key excluded from Tutor; no overwrite of earlier audio; a correction notice without revealing private data. Publication authority/delegation, exact version identifiers, learner transitions, legal/rights review and production release mechanism remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture from approved foundational sources; open decisions and unexecuted checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-480); open decisions and unexecuted checks remain. |
