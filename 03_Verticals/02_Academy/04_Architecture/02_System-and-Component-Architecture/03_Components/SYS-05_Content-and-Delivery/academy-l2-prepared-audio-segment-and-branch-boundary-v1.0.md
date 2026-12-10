---
title: "Academy Level 2 — Prepared audio segment and branch boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-prepared-audio-segment-and-branch-boundary-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-programme-and-content-architecture-v1.3]]", "[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[academy-audio-filename-dictionary-v0.4]]", "[[academy-l2-lesson-delivery-and-content-lineage-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-prepared-audio-segment-and-branch-boundary-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Prepared audio segment and branch boundary

> **Migration pointer (2026-12-09): the audio filename dictionary is now [[academy-audio-filename-dictionary-v0.4]]. This document's original reference to `academy-audio-filename-dictionary-v0.3` is preserved unaltered under the locked-content rule.**

> **Founder-approved at stated scope (D-483).** This is source-derived logical architecture, not an implementation or approval of open choices.

## Source-derived gap and scope

[[academy-programme-and-content-architecture-v1.3|Programme and Content]] §6 distinguishes source script versions, audio revisions and approved output. The locked [[academy-audio-filename-dictionary-v0.3|audio filename dictionary]] maps script headings to initial keys and states that entry/return and cue selection are governed by their existing registers, not filenames. [[academy-l2-lesson-delivery-and-content-lineage-v1.0|Lesson delivery]] records source-to-audio lineage but does not describe the logical boundary between ordered lesson, segment/branch/cue selection and a permitted audio asset. This draft makes that handoff explicit without designing a player, generating audio or changing approved scripts.

## Logical handoff

| Stage | Responsibility | Constraint |
|---|---|---|
| Establish approved teaching source | CMP-09 relates authorised English written lesson, separately approved Tutor script, version, heading and programme context. | Written English is authoritative for meaning; an audio script is not a new source of curriculum authority. Approved script headings and branch/cue registers remain unchanged. |
| Identify intended asset | Relate the script's exact segment, split segment, optional branch or common cue to its approved dictionary mapping and applicable source version. | The dictionary's object paths are planned, case-sensitive relative keys, not evidence of an existing bucket or audio. A filename alone does not decide branch entry, return, cue selection or entitlement. |
| Review and upload boundary | The Founder's team generates, quality-checks and approves audio from the approved script; Founder uploads approved `Audio/` output under the stated process. Record source version independently from audio revision and preserve earlier assets with non-overwriting replacement keys. | This architecture performs no audio production or upload. Provider/operator, licence, rights and processing location remain unverified; no learner personal data is sent for pre-generation. Uploaded approved output is not proof of content change approval or learner release readiness. |
| Select and deliver | CMP-10/26 follows the approved lesson sequence and applicable entry/return and cue rules, relates the selected heading to the applicable approved asset, and independently checks learner, programme and entitlement at the content/file boundary. | Do not infer sequence from a filename or silently replace an enrolled version. Prepared audio is not live conversational voice. First-release English text and prepared audio are required; playback itself is not mandatory. |
| Missing, mismatched or corrected asset | Do not present an unapproved or mismatched asset as the requested approved version; explain the affected availability and allow independently authorised reading where technically possible. Route corrections for human review, preserve lineage and use a new audio revision when replaced. | Missing audio does not waive release gates. Exact mapping, playback, recovery, version transition, bucket and base URL remain open. Required permission or trace failure blocks the affected protected interaction absent an approved safe process. |

## Candidate checks

Not executed: script version differs from audio revision; split segments remain distinct; a branch or cue is not inferred from filename; wrong-lesson or unapproved asset is not served; replacement preserves previous key; verified free preview versus paid lesson; audio outage with independently authorised text; missing permission or trace. No storage, upload, release or production controls are claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for review; checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved at stated scope (D-483); open decisions and unexecuted checks remain. |
