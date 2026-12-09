---
title: "Academy — Prepared Audio Source and Lineage Checklist"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-audio-source-lineage-checklist-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-audio-filename-dictionary-v0.4]]", "[[academy-tutor-scripts-index-v0.1]]", "[[academy-content-learning-delivery-detailed-specification-v1.3]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/06_Programme-Reviews/academy-audio-source-lineage-checklist-v1.0.md"
tags: [academy, programme, source-trace, authoring, locked]
---

# Academy — Prepared Audio Source and Lineage Checklist

> **Founder-approved selected authoring artifact (D-443), not a change to approved teaching or assessment, nor authorisation to operate or release.** This is a selected source trace rather than exhaustive review. Proposed checks have not been executed. Apply D-435: Academy legacy is historical by default; current approved sources and applicable non-legacy canon remain.

## Verified source inventory — filenames, not audio

A structural inspection of [[academy-audio-filename-dictionary-v0.4|approved audio dictionary v0.4]] finds **918 distinct planned MP3 keys** (639 segments, 231 branches and 48 common cues) and **77 script headings**. This counts named source paths in the dictionary only: no audio, bucket, listening approval, S3 access or generation is evidenced. [[academy-tutor-scripts-index-v0.1|Script index]] lists 25 AG, eight AG FQP, 36 FDE and eight FDE FQP approved written scripts; cues are a separate approved cue script/register. Written English remains authoritative.

| Stage | Required existing boundary | Evidence to prepare later — not a claim it exists |
|---|---|---|
| Source | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-01/02/15]]: approved written lesson and separately approved script/version; material changes need impact and approval. | Record exact lesson, script, version, permitted spoken segment and affected dependent assets. No full lessons or protected assessment material in an operator package. |
| Provider | CD-18 and [[academy-infrastructure-operations-detailed-specification-v1.1|IO-03–05]]: selected Edge-TTS.com direction is not proof of its operator, commercial rights, terms or processing location. | Verify exact service, licence/rights and terms, geography, security and suitability; no learner personal data in pre-generation. No vendor qualification is claimed. |
| Generate and QC | CD-12/14/19: team generates, listens, quality-checks and approves prepared audio after separate authority. | Record selected voice/settings, output, complete listening/QC, corrections and authorised approval; no output or listening performed here. |
| Version and upload | Dictionary v0.4: first approved audio uses unsuffixed key, replacement uses `-v02`/next revision without overwriting; script version and audio revision are distinct. | Preserve prior output, record actual source version and approved key; Founder uploads approved `Audio/` to intended S3 after authoring and separate authority. |
| Learner release | CD-03/11 and applicable Gate Plan: free first two lessons have text and prepared audio without teaching Tutor; independently authorised reading may continue on outage where possible. | Validate entitlement, permitted access, audio/QC and rights before a separate release decision; no path string alone grants access. |

**Unexecuted check:** a script correction after an approved recording requires impact review and, if audio changes, a new revision/key; the old file is not overwritten. Confirm actual operator and any recordings only with separately authorised evidence.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected current-source authoring trace; no system or learner operation performed. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact at stated scope (D-443); further work, tests and release remain separate. |
| v1.0.1 | 2026-12-09 | Re-pointed to dictionary v0.4; the 918-key count, 639/231/48 split and 77 script headings are unchanged by the language-last reorganisation (English keys re-mapped, other languages by token swap). No audio created. |
