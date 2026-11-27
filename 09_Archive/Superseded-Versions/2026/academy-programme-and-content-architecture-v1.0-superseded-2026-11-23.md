---
title: "Quintuple Academy Programme and Content Architecture"
type: vertical-kb
status: superseded
superseded_by: "[[academy-programme-and-content-architecture-v1.1]]"
version: v1.0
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
  - "[[academy-learning-experience-architecture-v1.1]]"
  - "[[academy-tutor-architecture-v1.1]]"
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[academy-assessment-and-certification-architecture-v1.0-superseded-2026-11-23]]"
  - "[[curriculum-source-map-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Programme-Blueprint-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
  - "[[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]]"
  - "[[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]]"
vault_path: "Quintuple-KB/09_Archive/Superseded-Versions/2026/academy-programme-and-content-architecture-v1.0-superseded-2026-11-23.md"
tags: [academy, programme-architecture, curriculum, content-governance, localization, voiceover]
---

# Quintuple Academy Programme and Content Architecture

> **Superseded historical version:** see Founder-approved [[academy-programme-and-content-architecture-v1.1]]. Preserved for historical reference.

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


## 1. Purpose and status

This Founder-approved architecture defines the shared foundation for designing, verifying, teaching and updating Quintuple Academy programmes. The Founder directs a substantive programme-content redesign against the new framework: retain material that fits, revise or substantially redesign what does not, and create fresh content where needed. This is neither a superficial rename nor an assumption that all legacy material must be discarded.

Locked after Founder review; explicitly open decisions and provisional details remain unresolved. It is not an approved curriculum, a release instruction or evidence of implementation. Development, infrastructure work, publishing, audio generation and external-system changes remain paused pending separate authorisation.

Academy is a governance-first, AI-native learning experience platform, not merely a programme provider. It supports multiple programmes. AI Governance (AG) and Forward Deployed Engineer (FDE) are the first two; Quintuple owns their original programme IP and controls curriculum, faculty and assessment. The [[academy-learning-experience-architecture-v1.1]] governs the learner journey; [[academy-tutor-architecture-v1.1]] governs tutor direction; [[academy-authorization-architecture-v1.1]] governs access. [[academy-assessment-and-certification-architecture-v1.0-superseded-2026-11-23]] defines the companion assessment and credential boundaries.

## 2. Programme purpose and relationship

AG and FDE are **separate programmes**, both grounded in Quintuple's governance-first principles. AG serves students and working professionals through a common foundation with context-appropriate examples and application depth. Their specific audiences, programme promises and outcomes require programme-level decisions.

The Founder explains that AG originated from practical experience developing Distributor OS and encountering limited understanding of AI governance; FDE later addressed an applied engineering and professional capability need. Reported pilot outcomes and market figures are Founder-provided context, not independently verified claims. Before using a case publicly or in teaching, verify the facts, measurement, permissions, confidentiality and any appropriate anonymisation. Do not imply every operational problem is a memory problem or that AI acts without accountable authority.

The old [FDE-Programme-Blueprint-v1.0](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/FDE-Programme-Blueprint-v1.0.md) describes AG and FDE as two semesters of one journey and requires AG completion before FDE. That is a legacy assumption to reconcile with the Founder's separate-programme direction. Whether FDE requires full AG completion, selected foundations or demonstrated equivalent knowledge remains open until the FDE content and programme purpose are reviewed. No new prerequisite is imposed here.

## 3. Shared programme structure

Both programmes require a common, understandable organisational grammar without forcing identical subject matter or silently renaming existing content.

**Proposed common conceptual hierarchy:**

```text
Academy → Programme → Module → Lesson → Learning activities and evidence
```

A programme defines its intended learner, outcome, scope, prerequisites and completion requirements. Modules group related capabilities; lessons teach concepts in a defined order; activities include instruction, practice, tutor interaction and, where designated, assessment. A capability map links programme outcomes to relevant lessons, practice and assessment evidence. Applied Projects and Professional Reviews may span lessons or modules; they are not automatically required for every programme.

The exact terms, depth, identifiers, folder paths and relationship between programme levels remain to be approved after reviewing both corpora. Existing AG **Tier 1/Tier 2** and FDE **strands/units/lessons** are legacy structures to map, not automatically equivalent levels or already migrated. Preserve existing identifiers and dependency references during review. Do not move, rename, archive or reclassify programme files based solely on this proposed hierarchy.

## 4. Content layers and access boundaries

| Layer | Content and purpose | Governance |
|---|---|---|
| Sources and evidence | Quintuple concepts, permitted third-party standards/research, regulatory sources and approved cases. | Identify origin, version/date, rights and review status; distinguish third-party IP from Quintuple's original work. |
| Programme curriculum | Approved programme definition, capability map, lesson content, examples and sequence. | Quintuple approves meaning and purpose; verify time-sensitive statements against authoritative sources and seek appropriate expert review. |
| Teaching and delivery | English master tutor scripts, regional scripts, lesson audio, diagrams and learner materials. | Derive from approved content; retain the approved meaning and traceable versions. |
| Practice | Questions, scenarios, hints and feedback used for learning. | Learner/tutor availability follows approved practice rules; practice is not formal assessment by default. |
| Formal assessment and faculty material | Assessment questions, answer keys, rubrics, project briefs and assessor guidance. | Restricted by purpose and assignment; protected answers are not ordinary tutor teaching content. |
| Internal and historical material | Drafts, operational notes, outdated or superseded material. | Not automatically learner-facing or available to the tutor merely because it is in the vault. |

Approved programme content establishes what is taught. The English master tutor script establishes how that content is taught conversationally. If they conflict, review and resolve the difference; do not assume a later script is authoritative. The detailed corpus and ingestion design remains open; [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] contains legacy protections that require reconciliation, not silent removal.

## 5. Content lineage and master language

**English is the Founder-approved authoritative master language for all programme content.** Approved English programme content is the source of meaning; an approved English master tutor script is created after that content is stable and is the source for regional-language tutor scripts. Translations must preserve the intent and factual substance while being natural and intelligible in their locale. Translation does not replace verification of the English source.

```text
Programme purpose → capability map → verified sources → approved English lesson
   → approved English master tutor script → reviewed regional scripts → reviewed audio
Capability map → practice / formal assessment → assigned human review → credential
```

Each meaningful item should be traceable to its programme, capability, source, version, owner, approval/review status and dependent material. A lesson correction may require review of its scripts, translations, voiceovers, tutor corpus, practice, assessments and learner packs. Assess the impact; do not assume all assets require regeneration for every change. The eventual implementation of identifiers, metadata, dependencies and publishing remains open and must follow vault conventions.

## 6. Regional language and pre-generated voiceovers

The Founder selected **Edge-TTS** for pre-generated lesson voiceovers after reporting that the previously selected Indic TTS did not meet implementation needs. Indic-related [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0]] and the related [[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0]] require controlled reconciliation; existing scripts and voice assets are evidence to assess, not automatically approved for the new content.

Pre-generated audio teaches an approved script and can be reused; it is not a live conversational voice tutor. Interactive tutor sessions may use an appropriate format to be decided later. Real-time voice is a possible future capability, not a current commitment. Voice-generation cost is only one cost: text inference, storage, delivery, quality control and faculty review also matter.

Before finalising the workflow, identify the exact Edge-TTS tool/site and provider, commercial rights and terms, script-processing geography and service configuration. No learner personal data should be sent for pre-generation. Production follows the Founder's AWS-first direction and India-only learner-data storage and AI-processing target; how any external pre-production content processing relates to that target requires explicit verification and, if necessary, Founder decision. Do not claim external service location, licence, voice count or language count without evidence.

Review each locale through three checks:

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

A file existing, a translation being generated or an audio render completing does not by itself pass a quality gate. Review roles and frequency are open. Legal and regulatory statements need appropriate subject-matter/legal review; an architecture document is not a legal opinion.

## 8. Controlled redesign process

1. Finalise programme/content and assessment architectures before detailed programme redesign.
2. Define each programme's audience, purpose, boundaries, capability map, proposed shared hierarchy and completion direction.
3. Inventory existing AG and FDE sources, lessons, practice, assessments, scripts, translations, voiceovers, learner packs and references. Treat the older [[curriculum-source-map-v1.0]] as a starting reference, not verified current truth.
4. Classify each unit: retain, revise, substantially redesign, create new, or propose controlled retirement/supersession. Check outdated Academy branding and terms such as MindFleet and Thaarai in context; names may describe a real concept or historical fact, not simply a brand. No blind global replacement.
5. Review one logical content unit at a time, verify authoritative sources, align it to capability outcomes and obtain appropriate approval. Track review date and unresolved claims.
6. Design or reconcile practice and assessment in parallel with content, preserving answer-key boundaries.
7. Produce or update approved English master scripts, then reviewed regional scripts and affected audio assets only after source content is approved. Publishing and generation require separate approval.
8. Assess cross-references, audio manifests, source maps, tooling and historical records before any move or retirement; follow canonical versioning and supersession rules.

A representative AG lesson is a recommended future pilot for the full content-to-script-to-one-locale workflow, not an instruction to start it now. Sequence and scale require Founder approval.

## 9. Open decisions and dependencies

- Programme-specific audiences, capability maps, subject scope, entry requirements and AG/FDE prerequisite relationship.
- Shared hierarchy names and mapping of AG tiers and FDE strands/units; no file structure changes authorised here.
- First regional validation language, voice selection and language review resources.
- Exact Edge-TTS provider/tool terms, commercial rights, processing geography and AWS/India policy implications.
- Curriculum approval authority/delegation, review cadence, standards/legal review and quality-gate evidence.
- Assessment requirements per programme and certificate policy under the companion architecture.
- Legacy corpus, lesson, tutor script and voiceover ADR reconciliation and controlled supersession; no old document is superseded by this architecture.
- Content publication, tutor ingestion, local development and any production work require separate approved work units.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records Founder-approved programme redesign and English master direction, shared structure proposal, content lineage, Edge-TTS voiceover direction, review gates and unresolved decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking this document; explicitly open decisions remain unresolved. |

| v1.0 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
