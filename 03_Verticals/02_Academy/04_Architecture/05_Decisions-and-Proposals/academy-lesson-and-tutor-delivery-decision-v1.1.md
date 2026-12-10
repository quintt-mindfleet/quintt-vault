---
title: "Academy Lesson and Tutor Delivery Decision"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-lesson-and-tutor-delivery-decision-v1.0-superseded-2026-11-23]]"
canon_version: v1.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-lesson-experience-and-content-blueprint-v1.1]]"
  - "[[academy-programme-and-content-architecture-v1.3]]"
  - "[[academy-tutor-architecture-v1.2]]"
  - "[[academy-learning-experience-architecture-v1.2]]"
  - "[[academy-authorization-architecture-v1.2]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-lesson-and-tutor-delivery-decision-v1.1.md"
tags: [academy, lesson-delivery, tutor, content-governance, voiceover]
---

# Academy Lesson and Tutor Delivery Decision

> **Migration pointer (2026-12-09): the audio filename dictionary is now [[academy-audio-filename-dictionary-v0.4]]. This document's original reference to `academy-audio-filename-dictionary-v0.3` is preserved unaltered under the locked-content rule.**

## 1. Founder-approved direction and scope

The Founder approved the following delivery direction. It clarifies [[academy-lesson-experience-and-content-blueprint-v1.1]], [[academy-programme-and-content-architecture-v1.3]] and [[academy-tutor-architecture-v1.2]]; it does not silently rewrite those locked documents or settle their explicitly open technical, assessment or legacy-reconciliation decisions. This decision is documentation, not proof of implementation or permission to develop, migrate databases, publish lessons or generate audio.

## 2. The lesson is the book

Each lesson contains the **complete authored English master learner content**: the actual written opening, content blocks, examples, activities, checks and closure appropriate to its approved learning sequence. Learners can read and revisit the content without the tutor generating a replacement lesson. A list of step descriptions, metadata or a tutor prompt is not a complete lesson. English is the authoritative programme-content master. Approved AG/FDE content is not thereby approved for learner release.

The learner follows the approved guided sequence. Personalised support stays within it; the tutor must not silently redesign required lesson order or invent programme requirements. Time estimates require testing; they are not mandatory time locks or proof of teaching depth.

## 3. Text tutor and prepared audio

- The AI tutor is **text-based** for the current intended experience. The approved tutor architecture and its seven behaviour families, target repertoire of 16 styles, governed memory, support and milestone boundaries remain applicable; not all styles are assumed implemented. The tutor is intended to be available around the clock, subject to actual service availability and later safeguards. Its exact usage, output/token limits, cost budgets, monitoring, fallback and exceptions remain to be designed; no one-example-per-block or other specific entitlement has been approved.
- Tutor-led Learning Sessions remain distinct, defined milestone interactions with assigned Quintuple faculty review. Ordinary private tutor support is not automatically faculty-reviewed. Formal evidence needs advance notice, defined standards, approved assigned human assessor review and appropriate feedback/challenge or reassessment. AI does not independently determine certification.
- The standard voice explanation is an approved **prepared script with pre-generated audio**, reusable across learners. It explains the authoritative lesson; it is not generated anew for each learner and is not a live voice conversation. Prepared examples or analogies may be included where useful, without imposing a fixed universal count. A learner may use the text tutor for additional relevant support within its approved rules.
- Interactive voice that listens and responds is a possible later capability after meaningful traction, not current scope or a promise. Prepared audio can inform voice quality, pronunciation, pacing and learner preferences; it cannot establish live conversational performance.
- Publicly calling the feature “Voice Tutor” is compatible with protecting the production method as Quintuple IP. The learner-facing experience must accurately distinguish prepared audio from live interaction and identify AI appropriately; do not imply that the audio listens or replies in real time. No provider or internal implementation need be disclosed merely to explain the interaction.

## 4. Separate script-only delivery to the engineering team

The Founder directs that Academy author **lesson content first**. Once the English lesson is approved, the voice-generation script can be authored as a **separate deliverable** derived from that approved lesson, then separately reviewed and approved. The Founder’s team generates, quality-checks and approves audio when separately authorised; the Founder personally uploads the approved `Audio/` folder. Uploaded files under this approved-output process are considered approved audio. [[academy-audio-filename-dictionary-v0.3]] records object keys, non-overwriting audio-revision suffixes and source-script lineage; the actual bucket and URL remain undecided. Do not share the full lesson file merely because someone generates audio.

A proposed script-only package contains only the approved words to be spoken, a script identifier and version, language, and the minimum operational instructions genuinely needed for the assigned generation task (for example, pronunciation guidance and selected voice or format when approved). Exact fields and handling require later design. Do not include the lesson file, internal vault paths, source documents, protected assessment keys, learner data or unrelated strategy. Sharing a script necessarily discloses the **spoken content contained in it**; it is not a guarantee that lesson ideas cannot be inferred. Apply appropriate access controls, confidentiality, minimum-necessary sharing and review; file separation alone is not security.

Traceability to the approved lesson/version and review evidence should be retained in a restricted internal register rather than forcing the full lesson into the team's generation package. Regional scripts derive from the approved English tutor master script and need language/meaning review. Audio version and script lineage must be recorded; confirm rights and processing location for the selected service before reliance. Edge-TTS.com is the Founder's selected candidate, not verified proof of its operator, underlying provider, open-source status, enduring pricing, commercial terms or processing location. No audio generation or external processing is authorised by this decision alone.

## 5. Learner delivery and continuity

### Learner continuity and clear controls

When the text tutor is temporarily unavailable, authorised written content should remain readable where technically possible, with a notice; required tutor-dependent activities may wait until service returns. When audio is temporarily unavailable, written content remains accessible where authorised and technically possible, with notice. These fallbacks do not remove the first-release prepared-audio requirement or change programme sequence.

On return, offer the learner the last saved lesson position and allow earlier content to be revisited within entitlement and programme rules. If recent progress could not be saved, clearly notify the learner and offer a practical next step where possible. Define save granularity, cross-device behaviour, failure detection, retry and recovery later; do not promise to recover unsaved work or imply that a service exists.

Clearly label required and optional activities. Optional practice must not become an undisclosed prerequisite. Provide an explicit Continue action after required content and applicable activities, preserving programme-specific completion and progression rules. Showing a page, audio ending or selecting Continue alone is not evidence of competence or an automatic formal pass. Exact checks, unlocking and interface design remain open.

Allow learners to report a suspected lesson or tutor-explanation error, acknowledge the report and refer material errors for authorised review and correction under controlled content governance. A report does not itself prove an error or automatically change the curriculum; AI must not silently alter approved teaching. Define triage, authority, privacy and response time.

### Prepared audio and written lesson together

Make the authoritative written lesson and prepared audio accessible together in the lesson. The separately approved script explains the lesson faithfully but need not read it word for word. Written teaching and prepared audio are first-release requirements, and relevant teaching precedes practice. This does not require a fixed screen design, mandatory playback or a time-aligned transcript. Verified users can access each programme's first two lessons free in text and prepared audio without the AI tutor.

Provide play, pause and replay, plus seeking where practical; offer a small range of playback speeds where supported without changing the approved audio file. If the learner leaves a segment, offer to resume from a saved position where practical, with replay. Supported devices, speeds, accessibility, intelligibility, save and recovery require design and testing. Do not promise recovery of an unsaved position or suggest playback is already implemented.

## 6. Next work and open decisions

AG and FDE programme and English-master tutor-script authoring are complete as approved by the Founder; see [[academy-tutor-scripts-index-v0.1]] and the programme sources. This does not approve learner release, generate audio or verify a provider. Preserve script-only minimum-necessary handoff and controlled content change. Actual token and usage limits, voice selection, translation review, provider identity and rights, processing location, S3 bucket and URL, production controls, playback accessibility, save/recovery and technical security remain open. Update dependencies under controlled versioning; no legacy architecture is silently superseded, and implementation, audio generation and launch need separate authorisation.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Records Founder-approved complete written lesson, text tutor and prepared-audio distinction, separate script-only engineering delivery and open controls. |
| v1.1 | 2026-11-23 | Founder approved controlled lesson delivery and experience amendment; recorded completed authoring, audio handoff, learner continuity and playback direction; operational and release gates remain open. |
