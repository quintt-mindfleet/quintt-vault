---
title: "Quintuple Academy — Lesson Delivery and Experience Amendment Proposal"
type: vertical-kb
status: archived
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, chropod, ctopod, designpod, ethicspod, pmopod]
related:
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0-superseded-2026-11-23]]"
  - "[[academy-lesson-experience-and-content-blueprint-v1.0-superseded-2026-11-23]]"
  - "[[academy-learning-experience-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-programme-and-content-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-tutor-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-assessment-and-certification-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]"
  - "[[academy-audio-filename-dictionary-v0.2-superseded-2026-11-23]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/Approved-Proposals/academy-lesson-delivery-experience-amendment-proposal-v0.1.md"
tags: [academy, lesson-delivery, experience, amendment, draft]
---

# Academy — Lesson Delivery and Experience Amendment Proposal

> **Founder-approved proposal, archived after incorporation into [[academy-lesson-and-tutor-delivery-decision-v1.1]] and [[academy-lesson-experience-and-content-blueprint-v1.1]].** Proposed controlled amendments to the locked [[academy-lesson-and-tutor-delivery-decision-v1.0-superseded-2026-11-23|Lesson and Tutor Delivery Decision v1.0]] and [[academy-lesson-experience-and-content-blueprint-v1.0-superseded-2026-11-23|Lesson Experience and Content Blueprint v1.0]]. The approved changes are incorporated into the controlled v1.1 documents; this proposal does not change programme lessons or scripts, approve release or live services, authorise audio generation, S3 access, development or infrastructure, or prove any feature works.

## 1. Preserve the approved learning experience

The written English lesson is the authoritative, complete teaching source, not a list of prompts or a tutor-generated replacement. Approved English tutor scripts separately explain the lesson and need not be word-for-word readings. Learners follow the fixed programme sequence and may revisit earlier material within their entitlement and programme rules. The text tutor personalises explanations and practice within approved boundaries, not by silently redesigning the curriculum. Approved teaching, including written content and prepared audio, precedes relevant practice; do not infer that every lesson or modality must use an identical screen or unsupported gate.

Prepared audio is not an interactive voice conversation. Paid learners may use the governed text tutor under applicable programme rules. Verified users receive the first two lessons of each programme free in written and prepared-audio form without the AI tutor. English written lessons and prepared audio remain first-release requirements. Design for honest availability notices, not a claim that audio, the tutor, a frontend or any save service exists today.

AG/FDE programme and English-master script authoring are complete as approved by the Founder; that approval does not itself release content to learners, establish audio production, verify a provider or approve the operating system. Preserve programme-specific activities, identifiers and requirements rather than reopening or rewriting them through this amendment.

## 2. Proposed changes to both locked documents

| Subject and affected source | Proposed amendment | Boundary and open detail |
|---|---|---|
| **Completed authoring** — Delivery Decision §4–5; Blueprint §7, §8 and §14 | Replace obsolete next-step wording directing authors to start AG M1 L1 or design AG/FDE programmes anew. Point to completed approved programme sources and [[academy-tutor-scripts-index-v0.1|script index]]. Illustrative examples remain examples, not replacements for approved lessons. | Do not alter lessons, scripts or assessments. Detailed quality, accessibility, contract, publishing and release work remains open. |
| **Audio ownership** — Delivery Decision §4–5; Blueprint §10 | Preserve lesson-first and minimum-necessary script-only sharing. Founder’s team generates, quality-checks and approves audio; the Founder uploads the approved `Audio/` folder. Use [[academy-audio-filename-dictionary-v0.2-superseded-2026-11-23|audio dictionary v0.2]] for object paths, revision suffixes and linked source-script versions. | Do not assume the engineering team alone performs production. Script content is disclosed to its recipient; protect access and keep internal source/lesson material and learner data out of the script-only package. Audio approval does not approve underlying curriculum changes or provider/release gates. Bucket/URL, Edge-TTS.com rights, operator and processing geography remain open. No production or upload is authorised by this document. |
| **Tutor outage** — Delivery Decision §3; Blueprint §6 and §12 | If the text tutor is temporarily unavailable, allow reading of authorised lesson content where technically possible, with a notice. Required tutor-dependent activities may wait until service returns. | Preserve guided sequence and programme rules; no guarantee of access, uptime or progress-saving. Written fallback during audio outages remains separately directed. |
| **Return and save failure** — Blueprint §6 and §13; Delivery Decision §3 | Offer return to the last saved lesson position, while allowing earlier material to be revisited within entitlement and programme rules. Warn clearly when recent progress could not be saved and offer a practical next step where possible. | Do not promise recovery of unsaved data or allow skipping a required step. Specify save granularity, cross-device behaviour, detection, retry and recovery later. |
| **Required and optional work** — Blueprint §4–6; Delivery Decision §2–3 | Clearly label required and optional activities. Optional practice must not become an undisclosed prerequisite. Provide a clear Continue action after required lesson content and applicable activities, preserving programme-specific completion and progression rules. | A displayed page, audio end or Continue action alone is not evidence of competence or an automatic formal pass. Exact checks, unlock rules and screen design remain open. |
| **Error reporting** — Blueprint §6 and §12; Delivery Decision §2–3 | Allow a learner to report a suspected lesson or tutor-explanation error, acknowledge the report and refer material errors for authorised review and correction through controlled content governance. | Reporting does not automatically change teaching or prove the report correct. Define triage, privacy, response times and content authority; the AI must not silently change approved curriculum. |
| **Written content and audio together** — Delivery Decision §3; Blueprint §10 | Make the written lesson and prepared audio accessible together in the lesson. The script faithfully explains approved teaching, but need not read it verbatim. | Decide layout, alignment, accessibility and testing later. Do not imply that learners are listening to a live voice tutor or that time-aligned transcripts exist. |
| **Playback control** — Delivery Decision §3; Blueprint §10 and §12 | Provide play, pause and replay; enable seeking where practical. Offer a small range of playback speeds where supported without changing the approved audio. If the learner leaves a segment, offer resume from the saved position where practical, with replay. | No specific speed range, device, player or implementation is chosen. Test intelligibility, accessibility and save handling. Do not promise recovery of unsaved positions or imply audio controls already exist. |

## 3. Preserved safeguards and remaining design

- Practice remains formative unless an approved programme designates evidence as formal and discloses this beforehand. Tutor-led milestone sessions, ordinary private chat and recorded Professional Review are distinct; assigned faculty or approved human assessors have their respective responsibilities. AI does not independently decide certification.
- Retain the concept that steps are educational building blocks, not an approved schema, a mandatory fixed number of screens or an instruction to create a table per paragraph. Fresh requirements authoring and later separately authorised local development remain the direction; old repositories are not the default blueprint.
- Keep English source lineage, version and dependent-material impact review, protected assessment boundaries, limited script-only sharing, legal/source review, India learner-data storage and processing target, and learner privacy. The limited US/EU exception concerns fictional educational project processing, not learner records or review conversations.
- Decide supported devices, playback speeds, accessibility acceptance criteria, content contract and validation, progression checks, error-report handling, save/failure recovery and publishing/version transition before implementation or release. FDE practical application-building and testing need a desktop or laptop; written learning supports mobile and desktop. No offline capability, mandatory playback, specific screen layout, test result or service-level guarantee is assumed.
- Existing locked learning, tutor, programme/content, authorization and assessment architectures continue to apply; this proposal does not silently amend them. Assess any legacy lesson, voiceover, corpus and ingestion constraints individually under controlled governance; no blanket supersession is proposed.

## 4. Decision requested

Approve both proposed amendments, request changes, or reject them. On approval, create controlled new locked versions of the two affected documents, preserve the earlier versions and the approved proposal, and update inbound links without altering programme or script content. Approval of document amendments does not authorise implementation, audio generation, upload or release.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted controlled amendments to the lesson delivery decision and lesson experience blueprint from Founder-approved lesson, audio and resilience directions; open design and release gates retained. |
| v0.1 | 2026-11-23 | Founder approved both amendments; incorporated in the two controlled locked v1.1 documents and archived for traceability. |
