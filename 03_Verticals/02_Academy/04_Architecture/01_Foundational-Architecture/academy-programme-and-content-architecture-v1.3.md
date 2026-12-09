---
title: "Quintuple Academy Programme and Content Architecture"
type: vertical-kb
status: locked
version: v1.3
supersedes: "[[academy-programme-and-content-architecture-v1.2-superseded-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - masterpod
  - chropod
  - ctopod
  - ethicspod
  - legalpod
related:
  - "[[academy-learning-experience-architecture-v1.2]]"
  - "[[academy-tutor-architecture-v1.2]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-assessment-and-certification-architecture-v1.2]]"
  - "[[curriculum-source-map-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Programme-Blueprint-v1.0]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]"
  - "[[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-programme-and-content-architecture-v1.3.md"
tags: [academy, programme-architecture, curriculum, content-governance, localization, voiceover]
---

# Quintuple Academy Programme and Content Architecture

> **Migration pointer (2026-12-09): the audio filename dictionary is now [[academy-audio-filename-dictionary-v0.4]]. This document's original reference to `academy-audio-filename-dictionary-v0.3` is preserved unaltered under the locked-content rule.**

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


## 1. Purpose and status

This Founder-approved architecture defines the shared foundation for designing, verifying, teaching and updating Quintuple Academy programmes. AG and FDE programme and English master tutor-script authoring are complete as approved by the Founder. Fresh requirements authoring and development are the direction for the rebuild, not repair or reuse first. Historic material remains evidence and is not silently retired, assumed production-ready or made a build blueprint.

Locked after Founder review; explicitly open decisions and provisional details remain unresolved. It is not an approved curriculum, a release instruction or evidence of implementation. Development, infrastructure work, publishing, audio generation and external-system changes remain paused pending separate authorisation.

Academy is a governance-first, AI-native learning experience platform, not merely a programme provider. It supports multiple programmes. AI Governance (AG) and Forward Deployed Engineer (FDE) are the first two; Quintuple owns their original programme IP and controls curriculum, faculty and assessment. The [[academy-learning-experience-architecture-v1.2]] governs the learner journey; [[academy-tutor-architecture-v1.2]] governs tutor direction; [[academy-authorization-architecture-v1.2]] governs access. [[academy-assessment-and-certification-architecture-v1.2]] defines the companion assessment and credential boundaries.

## 2. Programme purpose and relationship

AG and FDE are **separate programmes**, both grounded in Quintuple's governance-first principles. AG serves students and working professionals through a common foundation with context-appropriate examples and application depth. Their audiences, promises, outcomes and capability maps are recorded in their approved programme sources. No prior AI or governance experience is a general AG learner-entry requirement; no prior programming experience is a general FDE learner-entry requirement. FDE learner purchase is an AG + FDE bundle. The first two FDE lessons remain available in the free written and prepared-audio preview before AG completion, without teaching Tutor and subject to applicable free-access rules. Before FDE learner study beyond that preview, verified completion of all Quintuple AG programme requirements, including applicable formal assessment and completion requirements, is required. The AG certificate need not have been issued once full completion is verified. No external-credential or prior-learning substitute is approved for now. Verification evidence, process and handling of unclear records remain to be defined. The experienced-entry FDE faculty qualification route has a separate application and practical pre-check.

The Founder explains that AG originated from practical experience developing Distributor OS and encountering limited understanding of AI governance; FDE later addressed an applied engineering and professional capability need. Reported pilot outcomes and market figures are Founder-provided context, not independently verified claims. Before using a case publicly or in teaching, verify the facts, measurement, permissions, confidentiality and any appropriate anonymisation. Do not imply every operational problem is a memory problem or that AI acts without accountable authority.

The historical [FDE programme blueprint](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/FDE-Programme-Blueprint-v1.0.md) described AG and FDE as semesters and required AG completion before FDE. The semester structure is not adopted. The Founder has separately selected verified full AG completion before FDE study beyond the free preview, with the boundaries stated above; this does not automatically adopt the historical blueprint. The approved separate AG faculty qualification study gate requires verified full AG completion including formal requirements before study; certificate issuance may follow verified completion. Verification arrangements remain open.

## 3. Shared programme structure

Both programmes require a common, understandable organisational grammar without forcing identical subject matter or silently renaming existing content.

The approved programme sources define each programme’s outcomes, capability map, identifiers, modules, lessons and dependencies. FDE also uses units within modules. Activities and evidence follow programme-specific rules; Applied Projects and Professional Reviews may span lessons or modules. Do not infer equivalence between historical AG tiers and FDE strands, or move or rename existing files based on a conceptual hierarchy. Consult [[academy-tutor-scripts-index-v0.1]] and the relevant programme sources for current approved teaching and delivery.

## 4. Content layers and access boundaries

| Layer | Content and purpose | Governance |
|---|---|---|
| Sources and evidence | Quintuple concepts, permitted third-party standards/research, regulatory sources and approved cases. | Identify origin, version/date, rights and review status; distinguish third-party IP from Quintuple's original work. |
| Programme curriculum | Approved programme definition, capability map, lesson content, examples and sequence. | Quintuple approves meaning and purpose; verify time-sensitive statements against authoritative sources and seek appropriate expert review. |
| Teaching and delivery | English master tutor scripts, regional scripts, lesson audio, diagrams and learner materials. | Derive from approved content; retain the approved meaning and traceable versions. |
| Practice | Questions, scenarios, hints and feedback used for learning. | Learner/tutor availability follows approved practice rules; practice is not formal assessment by default. |
| Formal assessment and faculty material | Assessment questions, answer keys, rubrics, project briefs and assessor guidance. | Restricted by purpose and assignment; protected answers are not ordinary tutor teaching content. |
| Internal and historical material | Drafts, operational notes, outdated or superseded material. | Not automatically learner-facing or available to the tutor merely because it is in the vault. |

Approved programme content establishes what is taught. The English master tutor script establishes how that content is taught conversationally. If they conflict, review and resolve the difference; do not assume a later script is authoritative. The detailed corpus and ingestion design remains open; [[academy-corpus-and-persona-knowledge-boundary-v1.1]] contains legacy protections that require reconciliation, not silent removal.

## 5. Content lineage and master language

**English is the Founder-approved authoritative master language for all programme content.** Approved English programme content is the source of meaning; an approved English master tutor script is created after that content is stable and is the source for regional-language tutor scripts. Translations must preserve the intent and factual substance while being natural and intelligible in their locale. Translation does not replace verification of the English source.

```text
Programme purpose → capability map → verified sources → approved English lesson
   → approved English master tutor script → reviewed regional scripts → reviewed audio
Capability map → practice / formal assessment → assigned human review → credential
```

Each meaningful item should be traceable to its programme, capability, source, version, owner, approval/review status and dependent material. A lesson correction may require review of its scripts, translations, voiceovers, tutor corpus, practice, assessments and learner packs. Assess the impact; do not assume all assets require regeneration for every change. The eventual implementation of identifiers, metadata, dependencies and publishing remains open and must follow vault conventions.

## 6. Regional language and pre-generated voiceovers

The Founder selected **Edge-TTS.com** for pre-generated lesson voiceovers after reporting that the previously selected Indic TTS did not meet implementation needs. Indic-related [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]] and the related [[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]] require controlled reconciliation; existing scripts and voice assets are evidence to assess, not automatically approved for the new content.

Pre-generated audio teaches an approved script and can be reused; it is not a live conversational voice tutor. Interactive tutor sessions may use an appropriate format to be decided later. Real-time voice is a possible future capability, not a current commitment. Voice-generation cost is only one cost: text inference, storage, delivery, quality control and faculty review also matter.

Before finalising the workflow, identify the exact Edge-TTS tool/site and provider, commercial rights and terms, script-processing geography and service configuration. No learner personal data should be sent for pre-generation. Production follows the Founder's AWS-first direction and India-only learner-data storage and AI-processing target; how any external pre-production content processing relates to that target requires explicit verification and, if necessary, Founder decision. Do not claim external service location, licence, voice count or language count without evidence.

English written lessons and prepared English audio are first-release requirements. The Founder’s team generates, quality-checks and approves audio based on the approved script; the Founder personally uploads the approved `Audio/` folder to S3. Files uploaded through this approved-output process are considered approved audio. [[academy-audio-filename-dictionary-v0.3]] maps source-script headings and versions to initial object keys, with separate segment and branch identifiers and non-overwriting revision suffixes. The script version must be recorded separately from the audio revision. The actual bucket and base URL remain to be decided at development readiness; playback/branch mapping, permissions, records and operational handoff remain to be designed. No audio creation, bucket access or upload is claimed here.

If an uploaded audio error is found, the team corrects, reviews and approves a replacement; the Founder uploads it with traceable records without overwriting earlier audio. When audio is temporarily unavailable, authorised written lessons remain accessible where technically possible, with a notice. This fallback does not remove the first-release prepared-audio requirement. Audio approval is not approval of changes to underlying teaching, nor proof of provider rights, security or learner-release readiness.

Regional-language scripts and audio are later work. Review each locale through three checks:

1. **Meaning:** preserve approved claims, objectives and examples; identify additions or omissions.
2. **Language:** review native intelligibility and register, a per-language terminology glossary, appropriate technical loanwords, abbreviations and locally suitable examples.
3. **Audio:** evaluate selected neural voice, pacing and pronunciation, acronym and initialism spacing, code-to-speech transformation, regional currency/numeral/date vocalisation and consistency with the approved script.

Founder-described normalization and acoustic evaluation work is useful evidence but requires a fresh review across selected languages. Spoken explanations of code must remain faithful to the lesson. Record script and locale versions, voice/tool identity, source-to-audio lineage, review evidence and approval. First regional validation language, voice selection, human-language review, model/service terms and release cadence remain open; do not mass-regenerate existing audio before lesson content is approved.

## 7. Quality gates

| Gate | Required question |
|---|---|
| Capability | Does the content support a defined programme outcome? |
| Accuracy | Are claims, sources, examples, versions and time-sensitive information checked for the intended context? |
| Teaching | Do the lesson and English tutor script explain and practise the approved concept clearly? |
| Language/audio | Do each approved translation and voiceover preserve meaning and communicate clearly? |
| Assessment/access | Are practice and formal assessment aligned to outcomes, and are protected materials kept out of ordinary tutor access? |
| Approval and traceability | Are appropriate Quintuple approvals, source versions and dependent assets recorded? |

Substantive programme-content changes require impact review and approval by the Founder or explicitly delegated Quintuple content authority. Review inaccurate or outdated claims and sources, correct or replace them as appropriate, record the change and assess affected lessons, scripts, activities, audio, assessments and other dependencies. Team audio QC does not itself approve underlying teaching changes. Learners remain on their enrolled programme version unless an approved transition is arranged; controlled necessary corrections require a change record and appropriate notice.

A file existing, a translation being generated or an audio render completing does not by itself pass a quality gate. Review roles and frequency are open. Legal and regulatory statements need appropriate subject-matter/legal review; an architecture document is not a legal opinion.

## 8. Controlled content change process

AG/FDE programme and English tutor-script authoring is complete as directed by the Founder. For a proposed substantive change, identify its source and scope, verify claims and rights, assess effects on lessons, scripts, practice, assessments, translations and audio, and obtain Founder or expressly delegated content-authority approval. Record the decision, affected versions, necessary changes and appropriate learner notice. Do not automatically regenerate every asset, retire protected material or transfer learners to another version. Controlled publication, translation, audio generation and implementation have separate prerequisites and authorisation.

## 9. Open decisions and dependencies

- AG FQP study requires verified full AG completion including formal requirements; certificate issuance may follow verified completion. Verification arrangements remain open. FDE FQP experienced-entry checks and role qualification remain separately governed.
- Select regional validation language, voices, qualified reviewers and release cadence. Verify Edge-TTS.com operator, terms, commercial rights and processing location; no learner personal data should be sent for pre-generation.
- Define content-authority delegation, source and rights review, review cadence, learner notices, version transitions and quality-gate evidence.
- Decide actual S3 bucket and base URL, upload controls, playback/branch mapping, operational correction handling and release evidence. The approved `Audio/` naming structure does not establish a live system.
- Assessment requirements and credential processes follow approved programme sources and companion architecture; reconcile remaining conflicts through controlled amendments.
- Reconcile legacy corpus, lesson, script and voiceover constraints individually; no blanket supersession. Content publication, tutor ingestion, local development and production work require separate approved work units.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records Founder-approved programme redesign and English master direction, shared structure proposal, content lineage, Edge-TTS voiceover direction, review gates and unresolved decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking this document; explicitly open decisions remain unresolved. |

| v1.0 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
| v1.1 | 2026-11-23 | Founder approved the programme/content amendment: incorporated completed authoring, learner entry, governed change, English audio handoff and remaining dependencies; preserved v1.0. |
| v1.2 | 2026-11-23 | Incorporated Founder-approved AG completion before FDE study beyond the free preview; prior version preserved, verification implementation remains open. |
| v1.3 | 2026-11-23 | Incorporated Founder-approved historical-status corrections for existing seat-credit and AG FQP decisions; substantive rules and open implementation preserved. |
