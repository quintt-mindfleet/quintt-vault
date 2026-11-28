---
title: "Quintuple Academy — Programme and Content Architecture Amendment Proposal"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, chropod, ctopod, designpod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-programme-and-content-architecture-v1.0-superseded-2026-11-23]]"
  - "[[academy-learning-experience-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-tutor-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-authorization-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]"
  - "[[academy-audio-filename-dictionary-v0.2-superseded-2026-11-23]]"
  - "[[academy-tutor-scripts-index-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/Approved-Proposals/academy-programme-content-amendment-proposal-v0.1.md"
tags: [academy, programme, content, architecture, amendment, approved]
---

# Academy — Programme and Content Architecture Amendment Proposal

> **Founder-approved proposal, incorporated into [[academy-programme-and-content-architecture-v1.1-superseded-2026-11-23]].** This proposal specified a controlled update to [[academy-programme-and-content-architecture-v1.0-superseded-2026-11-23|Programme and Content Architecture v1.0]] following the completed AG/FDE authoring and later decisions. The approved changes are incorporated in v1.1; the proposal does not itself alter programme content or scripts, authorise audio generation or S3 access, establish provider rights, or approve learner release.

## 1. Authority and preserved principles

English written programme content is the authoritative source of teaching meaning; the separately approved English master tutor script describes delivery. Preserve curriculum, scripts, activities, assessment evidence and protected answer-key boundaries. If content and script conflict, review and resolve the difference rather than assuming the later asset governs. The vault is internal-only, not automatically learner-facing or a general tutor corpus.

AG and FDE are distinct programmes, both owned and governed by Quintuple. The Founder declared AG/FDE programme and English-master tutor-script authoring complete. That is not proof of audio creation, operational availability, legal review, tested functionality or learner-release approval. Approved programme-specific sources remain authoritative; this proposal does not redesign the programmes or change the separate AG FQP qualification proposal.

## 2. Approved source changes

| v1.0 section | Later approved direction to incorporate | Preserved boundary / open work |
|---|---|---|
| §2 programme purpose and entry | AG and FDE are separate, not legacy semesters. No prior AI/governance experience is a general AG learner-entry requirement; no prior programming experience is a general FDE learner-entry requirement. | Preserve programme-specific requirements, required equipment and activities. FDE learner purchase requires AG + FDE bundle, but purchase does not itself make AG completion a prerequisite for FDE learning. FDE FQP experienced-entry route has its own application and practical pre-check. |
| §3 structure and capability maps | Replace historical claims that programme authoring and hierarchy remain to be determined with the approved programme structures, capability maps and authored content as recorded in the programme sources. AG and FDE use their approved modules and lessons; FDE has units. | Preserve programme-specific identifiers, hierarchy and dependencies. Do not move or rename files or infer equivalence between historical tiers and FDE strands. Any remaining programme-specific design detail is resolved from its approved source. |
| §4–§5 content layers and lineage | Retain English content as teaching authority and English master scripts as delivery source; assess meaningful change impact on lessons, scripts, activities, audio, assessments and dependent material. Record changes and obtain appropriate approval. | Traceability does not require automatic regeneration of every asset. Keep answer keys and internal material restricted. Learners remain on their enrolled programme version unless an approved transition is arranged; controlled necessary corrections require a change record and appropriate notice. |
| §6 and §7 English audio | English written lessons and prepared English audio are intended for first release. Founder’s team will generate, quality-check and approve audio; **the Founder uploads approved files**, and audio uploaded to the S3 bucket is considered approved audio. Use the Founder-approved [[academy-audio-filename-dictionary-v0.2-superseded-2026-11-23|filename and object-path dictionary]] to map files under the `Audio/` root. | This is an approved-output handoff, not evidence that audio exists, S3 has been accessed, provider rights/location have been verified, or release is approved. The dictionary is locked and maps source script headings to initial keys; naming alone is not playback mapping. Bucket identity, base URL and playback integration remain open. |
| §6 and §7 audio correction | When an uploaded audio error is found, the team corrects and approves a replacement and keeps a traceable change record. The Founder uploads the approved replacement. When audio is temporarily unavailable, written content remains accessible where authorised and technically available, with a notice. | Follow the locked filename dictionary's no-overwrite and audio-revision suffix rules; record source script version separately and define operational replacement, notices and affected enrolled versions. Fallback does not remove the first-release audio requirement. |
| §6 regional languages | Regional-language scripts and audio are later work; retain English-first source lineage, reviewed translation and faithful spoken code standards. | Locale choice, reviewers, rights, production and release cadence remain open. The selected Edge-TTS.com operator, licence, terms and processing location remain unverified; do not generate audio until applicable approval. |
| §7 quality and §8 controlled change | Founder or expressly delegated Quintuple content authority approves substantive programme-content changes after impact review. Review potentially inaccurate or outdated claims and sources; correct or replace appropriately and assess dependent material. | Team audio QC/approval is distinct from approval of changes to underlying teaching. Identify source rights and obtain appropriate subject/legal review. An approved audio upload represents team QC/approval under the Founder-directed process, not proof of all other quality or production gates. |
| §8–§9 earlier authoring and dependencies | Mark AG/FDE programme authoring and English master scripts as completed per Founder; use fresh authoring for the rebuild rather than a repair/reuse-first process. | Do not assume old code, files or audits are production-ready. Preserve the legacy records and separately controlled reconciliation; do not silently retire any protected content. AG FQP study timing remains a separate controlled amendment. |

## 3. Audio handoff and traceability

1. **Authoritative source:** use the approved English written lesson and corresponding approved English master script. The dictionary maps linked script headings and source versions to initial object paths; filenames no longer encode source script version. Programme and script registers supply lineage, and production records must capture the source version.
2. **Generation and QC:** the Founder's team performs generation, quality control and audio approval. Check the applicable provider identity, terms, rights and processing geography separately; no provider approval or audio production is claimed here.
3. **Founder upload:** the Founder uploads approved audio files to S3; under this direction, uploaded audio is considered approved. Access, upload procedure, exact bucket/prefix reference, permissions and operational checks still need design and separate authorisation. No S3 listing or live verification has been performed.
4. **Mapping:** use the approved object paths and linked source scripts to match programme, lesson, segment and source version; preserve source version separately. Filename alone does not establish branch-entry/return or playback sequencing; use the existing script registers and define the application mapping later. Do not invent an S3 path or bucket name.
5. **Correction:** team corrects, QCs and approves a replacement; the Founder uploads it through a controlled, traceable process. Do not overwrite an earlier audio file contrary to the locked filename dictionary; retake identity, version history and effects on enrolled learners remain to be defined.
6. **Release:** written content can remain available during audio outages where possible and authorised, with notice; prepared English audio remains intended for first release. Audio approval is separate from programme, accessibility, security, provider, governance and release gates.

The Founder approved the `Audio/` object-key structure and examples, now recorded in [[academy-audio-filename-dictionary-v0.2-superseded-2026-11-23|dictionary v0.2]]. The actual bucket and base URL will be decided later; no S3 path was independently verified and no upload occurred.

## 4. Open decisions and dependencies

- Confirm actual bucket/base URL, playback/branch mapping and operational retake/version handling using the approved source/version and object-path dictionary. Protect access and preserve previous assets and evidence.
- AG/FDE learner-entry direction does not settle FQP qualification or assignment; controlled AG FQP prerequisite reconciliation remains outstanding.
- Regional language selection, reviews, translation and audio rights, provider identity/terms and processing location remain open. The US/EU exception is limited to fictional educational project processing, not learner records or review conversations.
- Define content-change delegation, source and rights review, learner notice, version transitions, audio QC records and release evidence. No new claim of compliance or an automatic publication is implied.
- Review other locked architectures and any legacy corpus, lesson or voiceover constraints individually; no blanket supersession or implementation reuse.

## 5. Review and controlled next step

On Founder approval, incorporate the agreed changes into a controlled new locked version of the programme and content architecture; preserve the old version and approved proposal, update affected links and remaining open decisions. Then continue reviewing the other locked architectures before listing additional architectures. No audio generation, S3 upload, database work, product development or deployment follows from document approval alone.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted programme/content amendment from Founder entry, authoring, correction and team-managed audio directions. |
| v0.1 | 2026-11-23 | Reflected Founder-approved Audio object paths and independent source-version tracking; proposal otherwise remains draft. |
| v0.1 | 2026-11-23 | Founder approved this proposal; incorporated in controlled locked Programme and Content Architecture v1.1. Open dependencies remain open. |
