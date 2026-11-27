---
title: "Academy Lesson and Tutor Delivery Decision"
type: vertical-kb
status: superseded
superseded_by: "[[academy-lesson-and-tutor-delivery-decision-v1.1]]"
version: v1.0
canon_version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-lesson-experience-and-content-blueprint-v1.0-superseded-2026-11-23]]"
  - "[[academy-programme-and-content-architecture-v1.1]]"
  - "[[academy-tutor-architecture-v1.1]]"
  - "[[academy-learning-experience-architecture-v1.1]]"
  - "[[academy-authorization-architecture-v1.1]]"
vault_path: "Quintuple-KB/09_Archive/Superseded-Versions/2026/academy-lesson-and-tutor-delivery-decision-v1.0-superseded-2026-11-23.md"
tags: [academy, lesson-delivery, tutor, content-governance, voiceover]
---

# Academy Lesson and Tutor Delivery Decision

> **Superseded historical version:** see Founder-approved [[academy-lesson-and-tutor-delivery-decision-v1.1]]. Preserved for historical reference.

## 1. Founder-approved direction and scope

The Founder approved the following delivery direction. It clarifies [[academy-lesson-experience-and-content-blueprint-v1.0-superseded-2026-11-23]], [[academy-programme-and-content-architecture-v1.1]] and [[academy-tutor-architecture-v1.1]]; it does not silently rewrite those locked documents or settle their explicitly open technical, assessment or legacy-reconciliation decisions. This decision is documentation, not proof of implementation or permission to develop, migrate databases, publish lessons or generate audio.

## 2. The lesson is the book

Each lesson contains the **complete authored English master learner content**: the actual written opening, content blocks, examples, activities, checks and closure appropriate to its approved learning sequence. Learners can read and revisit the content without the tutor generating a replacement lesson. A list of step descriptions, metadata or a tutor prompt is not a complete lesson. English is the authoritative programme-content master. Draft lessons are not yet approved for learner release.

The learner follows the approved guided sequence. Personalised support stays within it; the tutor must not silently redesign required lesson order or invent programme requirements. Time estimates are tested estimates, not mandatory time locks or proof of teaching depth.

## 3. Text tutor and prepared audio

- The AI tutor is **text-based** for the current intended experience. The approved tutor architecture and its seven behaviour families, target repertoire of 16 styles, governed memory, support and milestone boundaries remain applicable; not all styles are assumed implemented. The tutor is intended to be available around the clock, subject to actual service availability and later safeguards. Its exact usage, output/token limits, cost budgets, monitoring, fallback and exceptions remain to be designed; no one-example-per-block or other specific entitlement has been approved.
- Tutor-led Learning Sessions remain distinct, defined milestone interactions with assigned Quintuple faculty review. Ordinary private tutor support is not automatically faculty-reviewed. Formal evidence needs advance notice, defined standards, approved assigned human assessor review and appropriate feedback/challenge or reassessment. AI does not independently determine certification.
- The standard voice explanation is an approved **prepared script with pre-generated audio**, reusable across learners. It explains the authoritative lesson; it is not generated anew for each learner and is not a live voice conversation. Prepared examples or analogies may be included where useful, without imposing a fixed universal count. A learner may use the text tutor for additional relevant support within its approved rules.
- Interactive voice that listens and responds is a possible later capability after meaningful traction, not current scope or a promise. Prepared audio can inform voice quality, pronunciation, pacing and learner preferences; it cannot establish live conversational performance.
- Publicly calling the feature “Voice Tutor” is compatible with protecting the production method as Quintuple IP. The learner-facing experience must accurately distinguish prepared audio from live interaction and identify AI appropriately; do not imply that the audio listens or replies in real time. No provider or internal implementation need be disclosed merely to explain the interaction.

## 4. Separate script-only delivery to the engineering team

The Founder directs that Academy author **lesson content first**. Once the English lesson is approved, the voice-generation script can be authored as a **separate deliverable** derived from that approved lesson, then separately reviewed and approved. The engineering team handles audio generation when separately authorised. Do not share the full lesson file merely because someone generates audio.

A proposed script-only package contains only the approved words to be spoken, a script identifier and version, language, and the minimum operational instructions genuinely needed for the assigned generation task (for example, pronunciation guidance and selected voice or format when approved). Exact fields and handling require later design. Do not include the lesson file, internal vault paths, source documents, protected assessment keys, learner data or unrelated strategy. Sharing a script necessarily discloses the **spoken content contained in it**; it is not a guarantee that lesson ideas cannot be inferred. Apply appropriate access controls, confidentiality, minimum-necessary sharing and review; file separation alone is not security.

Traceability to the approved lesson/version and review evidence should be retained in a restricted internal register rather than forcing the full lesson into the team's generation package. Regional scripts derive from the approved English tutor master script and need language/meaning review. Audio version and script lineage must be recorded; confirm rights and processing location for the selected service before reliance. Edge-TTS.com is the Founder's selected candidate, not verified proof of its operator, underlying provider, open-source status, enduring pricing, commercial terms or processing location. No audio generation or external processing is authorised by this decision alone.

## 5. Next work and open decisions

Draft and review complete English learner content first, starting with AG Module 1 Lesson 1. Then agree the specific script-only package and author scripts only after the relevant lesson is approved. Actual token and usage limits, voice selection, translation review, audio production method, delivery and technical security remain open. Update dependencies through applicable controlled versioning; do not treat this decision as formal supersession of legacy architecture or as a programme launch approval.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Records Founder-approved complete written lesson, text tutor and prepared-audio distinction, separate script-only engineering delivery and open controls. |
