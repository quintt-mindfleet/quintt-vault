---
title: "Academy Level 2 — Programme content change and localisation"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-programme-content-change-and-localisation-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-programme-and-content-architecture-v1.3]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[academy-sys-05-content-delivery-architecture-v1.0]]", "[[academy-l2-lesson-delivery-and-content-lineage-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-programme-content-change-and-localisation-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Programme content change and localisation

> **Founder-approved at stated scope (D-474).** Extends existing logical responsibilities without amending locked sources, approving open decisions or authorising implementation. Candidate checks are not test results.

## Purpose and source

The approved SYS-05 architecture and [[academy-l2-lesson-delivery-and-content-lineage-v1.0|lesson delivery architecture]] establish written/script/audio lineage and learner delivery. [[academy-programme-and-content-architecture-v1.3|Programme and Content]] §§4–8 and [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] §§1–2 additionally require a controlled change and localisation lifecycle. This draft specifies logical ownership and dependent review without revising approved lessons or scripts.

## Controlled source-to-release path

1. **Establish authority and source:** CMP-09 associates a proposed item with its programme, capability, source, version, rights, owner and applicable approval. Quintuple controls AG/FDE curriculum, faculty and assessment. Approved programme sources govern meaning; the later English Tutor script does not silently override conflicting teaching. A conflict goes for authorised human resolution.
2. **Assess change:** A material correction or proposed substantive change is reviewed for accuracy, rights, appropriate subject/legal input and its impact on lessons, scripts, practice, assessment, translations, audio, corpus and learner materials. Obtain Founder or expressly delegated content-authority approval. Do not regenerate every dependent asset automatically or treat an error report as proven.
3. **Protect learner version:** Keep learners on their enrolled programme version unless an approved transition is arranged. Record necessary corrections, affected versions and appropriate notice; define publication, rollback and enrolled-learner handling later. Do not silently change assessment conditions or transfer progress across accounts.
4. **Produce teaching assets:** English written lesson is authoritative. Separately approved English Tutor scripts are source for later regional scripts; translations preserve intent and factual meaning. Prepared audio follows its approved script and is not live conversational voice. Written and prepared English audio are first-release requirements.
5. **Quality and upload:** The Founder's team generates, quality-checks and approves prepared audio; Founder uploads the approved `Audio/` output to S3 under the approved process. Preserve source-script version and non-overwriting audio revisions. Actual bucket/base URL, upload access and recording remain open; this draft performs no generation or upload. Audio QC is not approval of changed curriculum or proof of provider rights.
6. **Review localisation:** For a later locale, review meaning and completeness, language/register/glossary and intelligibility, then audio pacing, pronunciation, numerals, acronyms and code speech. Keep source, locale, tool/voice and review lineage. Language, voice, reviewers and cadence remain open; no mass generation is authorised.
7. **Publish or withdraw:** Human-controlled release applies capability, accuracy, teaching, language/audio, assessment/access and approval/lineage checks. A materially wrong item may be withdrawn from future use through authorised action. Enforce separate access for learner content, ordinary Tutor material and protected assessment rather than relying on labels alone.

## Dependencies and unexecuted checks

SYS-06 admits only authorised content for a persona/task; SYS-07 assesses changes affecting formal standards; SYS-09 traces relevant decisions; SYS-11 provides independently controlled future storage interfaces. Edge-TTS.com is the selected direction for prepared audio, but its operator, terms, commercial rights and processing geography remain unverified; no learner data is sent for pre-generation. India learner-data/AI-processing direction and separately assessed content-processing obligations apply. Candidate checks, **not executed**: conflicting script and lesson; material change with affected assessment; unapproved translation; no overwrite; mismatched audio/source version; learner-version transition; restricted keys; withdrawal and authorised rollback.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture detail from approved foundational sources; decisions and proposed checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-474); open decisions and unexecuted checks remain. |
