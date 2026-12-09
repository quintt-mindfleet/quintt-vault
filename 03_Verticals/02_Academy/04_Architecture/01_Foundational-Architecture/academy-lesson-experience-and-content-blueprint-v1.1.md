---
title: "Academy Lesson Experience and Content Blueprint"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-lesson-experience-and-content-blueprint-v1.0-superseded-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - masterpod
  - ctopod
  - chropod
  - ethicspod
  - legalpod
related:
  - "[[academy-learning-experience-architecture-v1.2]]"
  - "[[academy-tutor-architecture-v1.2]]"
  - "[[academy-programme-and-content-architecture-v1.3]]"
  - "[[academy-assessment-and-certification-architecture-v1.2]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[Lesson-Module-Architecture-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-lesson-experience-and-content-blueprint-v1.1.md"
tags: [academy, learning-experience, lesson-blueprint, content-as-code]
---

# Academy Lesson Experience and Content Blueprint

> **Migration pointer (2026-12-09): the audio filename dictionary is now [[academy-audio-filename-dictionary-v0.4]]. This document's original reference to `academy-audio-filename-dictionary-v0.3` is preserved unaltered under the locked-content rule.**

## 1. Purpose, scope and status

This Founder-approved blueprint specifies the intended **learner experience first**, and a proposed way to author that experience as ordered, structured content for future delivery. It applies across Quintuple Academy programmes, including AI Governance (AG) and Forward Deployed Engineer (FDE), without requiring identical subjects, activities, timings or assessments.

The Founder has approved the central principle: **learners follow the programme's guided lesson sequence; the tutor adapts explanations and practice within that sequence and does not dynamically redesign the required lesson path.** Learners may revisit material. This direction is consistent with [[academy-learning-experience-architecture-v1.2]] and [[academy-tutor-architecture-v1.2]]. The Founder has reviewed and approved this blueprint. Explicitly open decisions and illustrative details—including step types, authoring fields, software behaviour and validation examples—remain subject to later design; this is not an implemented technical specification.

Development, database changes, migrations, deployment, content release and audio generation remain paused. No SQL, frontend renderer, validator, tutor integration or publication system is created by this document. [[Lesson-Module-Architecture-v1.0]] contains legacy sequencing, time-lock, IP-protection and ingestion assumptions; its treatment requires explicit mapping and controlled review. This blueprint does not amend or supersede it, and does not assert those controls exist in the current system.

## 2. Learning design principles

- **Purpose before presentation:** every step helps the learner understand, practise or apply a defined capability; interactions are not decoration.
- **A meaningful problem:** a relevant scenario, question, task or technical challenge makes the lesson worth engaging with. A fictional or sanitised case is preferred unless actual use is verified and approved.
- **Small learning cycles:** introduce a focused idea, demonstrate it and give a suitable opportunity to think or practise; repeat where useful.
- **Active but bounded tutor:** tutor explains, questions and provides appropriate feedback within approved material and rules. It is identified as AI, acknowledges uncertainty and offers escalation where appropriate; it does not invent programme requirements or alter mandatory sequence.
- **Progressive application:** practice and project work can accumulate across lessons. Producing an artefact does not automatically make it formal assessment.
- **Human accountability:** defined milestone Tutor-led Learning Sessions receive assigned Quintuple faculty review. Ordinary private tutor support is distinct. Formal assessment and certification remain under approved human authority.
- **Useful variety, not screen inflation:** different concepts may need different step sequences. A step is not necessarily a screen, animation, interaction or mandatory gate.
- **Inclusive and clear:** use readable language, accessible alternatives and context-appropriate examples. Specific accessibility standards, accommodations and technical acceptance criteria require separate design and validation.

Immersion means being connected to a meaningful problem, making decisions, seeing consequences, receiving useful feedback and seeing one's work develop. It does not require an AI avatar, live voice, constant animation or a claim that learner engagement is proven. Any media design should justify its accessibility, maintenance and cost.

## 3. Programme-to-lesson relationship

```text
Programme → Module → Lesson → ordered learning steps
Programme capability ↔ lessons, practice, project work and assessment evidence
```

The programme defines purpose, capability outcomes, authorised sequencing and completion requirements. FDE also has units within modules; programme-specific identifiers and structures remain authoritative. A module groups related learning. A lesson teaches a coherent objective through ordered steps. A capability can span lessons and a lesson can support multiple capabilities. A project, formal assessment or Tutor-led Learning Session can span lessons or modules; it is not necessarily contained inside any one lesson.

Programme-specific progression and unlocking rules, failed-check handling, estimated times, paid-content weights and assessment thresholds are open. Defined order does not itself mean time locks, automatic failures or a fixed number of screens. The Founder-approved seat-credit rules depend on programme-defined weighted completed paid content, set before sale; content progress must not be conflated with mastery or assessment outcome.

## 4. Common experience phases

The approved common pattern in [[academy-learning-experience-architecture-v1.2]] is purpose, concept, tutor interaction, practice, understanding check, and continue or revisit. The phases below are a proposed design aid, not an additional mandatory screen sequence:

| Phase | Experience and purpose | Possible step types |
|---|---|---|
| Engage | Create relevance through a problem or question. | Opening hook, scenario, demonstration. |
| Orient | Explain the lesson purpose and what the learner is working towards. | Learning purpose. |
| Learn and explore | Teach concepts in focused pieces with examples and tutor help. | Content block, worked example, tutor interaction. |
| Practise | Try an idea with feedback and without undisclosed formal assessment. | Practice activity, guided lab, code practice. |
| Apply | Use knowledge in a scenario, artefact or project. | Application task, project contribution. |
| Check and reflect | Identify understanding and possible support needs. | Understanding check, reflection. |
| Close and continue | Consolidate and connect to the next lesson; offer review where useful. | Closure. |

A lesson may use teaching, examples and practice in its approved educational sequence; relevant written and prepared-audio teaching precedes practice. Its approved design must still provide the common experience appropriately. Exact mandatory components by lesson type, non-AI alternatives and accessibility requirements are to be decided and tested.

## 5. Candidate controlled step types

Step names below are proposed vocabulary, not a deployed schema or a commitment to build every type at launch. Each step has a purpose, ordered identity, learner content and relevant interaction rules; an author may combine types when appropriate.

| Type | Learner action and teaching purpose | AG example | FDE example |
|---|---|---|---|
| Opening hook | Encounter a situation or question. | An AI recommendation delays deliveries. | An over-permissioned tool causes a deployment problem. |
| Learning purpose | See what the lesson develops and why. | Identify risk, cause and consequence. | Define appropriate tool permissions. |
| Content block | Learn one focused concept. | Risk, causes and impact. | Tool interfaces and authority. |
| Worked example | Observe reasoning applied step by step. | Analyse a fictional risk scenario. | Trace an approved code example. |
| Tutor interaction | Explain, question or explore within approved guidance. | Challenge an assumption about risk. | Discuss why a permission is too broad. |
| Practice activity | Apply an idea with low-stakes feedback. | Identify affected parties and unknowns. | Choose an appropriate control. |
| Lab / code practice | Perform a structured practical or technical task. | Use only where relevant; coding is not assumed for AG. | Inspect, write or debug code in a governed lab. |
| Understanding check | Express understanding and receive appropriate feedback. | Explain why a risk description is incomplete. | Identify an error in a code sample. |
| Application / project contribution | Develop a scenario-specific artefact progressively. | Add a risk to a draft register. | Build a governed engineering component. |
| Closure | Consolidate and connect to the next step. | Review a risk and its unknowns. | Review a technical trade-off. |

Formal assessment is a separately governed purpose and may occur at a programme-defined point. It must not be disguised as ordinary practice. Specialised types such as simulations, data exercises or accessibility alternatives can be added through controlled evolution of the blueprint after learning need and implementation impact are reviewed.

## 6. Guided sequence and personalisation

1. Quintuple defines and approves the required programme, module and lesson order and the sequence of the lesson's required learning steps.
2. The learner follows that sequence and may revisit material. Exact unlock rules and treatment of checks are not decided here.
3. Within an approved step, the tutor may re-explain, use approved illustrative approaches, ask follow-up questions, provide permitted hints, suggest further practice or recommend human support. Optional practice must not become an undisclosed prerequisite or alter the required path.
4. The tutor does not skip, add or rearrange required steps, change assessment rules, decide that a learner has passed a formal assessment, or release a certificate.
5. Learner choice, optional support and any proposed adaptive branch must be labelled and remain within approved programme rules. Limits, consent and user controls require design and testing.

No numerical mastery estimate, automatic gate, compulsory AI conversation or guarantee of particular tutor behaviour is established here. AI-generated explanations are governed applications of approved curriculum, not new authority. Learners need an appropriate way to report an error and request help.

## 7. Worked AG lesson: illustrative only

**Working title:** Identifying AI Risks. **Capability:** identify a risk, distinguish cause and consequence, identify potentially affected parties and state unknowns. The distributor scenario below is fictional and does not disclose or establish Quintuple's actual operations.

| Order | Step type | What the learner experiences | Purpose / boundary |
|---:|---|---|---|
| 1 | Opening hook | A fictional distributor's AI recommends postponing deliveries to smaller shops. Ask: “What would you investigate before accepting these recommendations?” | Notice a consequential decision; do not imply unknown facts are established. |
| 2 | Tutor interaction | Tutor asks what evidence would be needed and distinguishes the learner's observation from assumption. | Ordinary private support, not automatically faculty-reviewed. |
| 3 | Learning purpose | Explain that the learner will identify a risk, possible cause, consequence and affected party. | Make the destination clear. |
| 4 | Content block | Introduce risk, event, cause and consequence in accessible language. | Teach a focused concept; tutor can re-explain within approved content. |
| 5 | Worked example | Possible risk: consistently delayed deliveries; possible cause: inappropriate weighting; possible consequence: lost sales. Explicitly identify what remains unknown. | Demonstrate evidence-based reasoning rather than a single asserted truth. |
| 6 | Practice activity | In a second fictional scenario identify a possible risk, cause, consequence, affected party and what needs investigation. | Low-stakes feedback; hints are permitted as defined by the activity. |
| 7 | Content block | Explain how severity and acceptable treatment depend on context and decision authority. | Add depth; avoid presenting a copied checklist as judgment. |
| 8 | Project contribution | Add one risk and its assumptions to a working register for the selected scenario. | Application only unless the programme separately designates formal evidence. |
| 9 | Understanding check | Explain why “AI made a recommendation” is not a complete description of a risk. | Feedback may recommend review; no pass mark or gate is assumed. |
| 10 | Closure | Summarise cause, consequence, affected parties and unknowns; bridge to prioritisation and controls. | Connect this lesson to the next. |

This is a concept example, not approved lesson content, an actual delivered session or evidence that its timing works. Actual content requires source, rights, accessibility, learning and programme review. AG coding is not required by this example or assumed for the programme.

## 8. FDE applicability and lab boundaries

An illustrative FDE lesson pattern is engineering problem → focused concept → worked code → guided code practice → debugging lab → design trade-off → closure. This illustration does not replace the approved FDE curriculum or determine its prerequisites.

Code and lab execution introduce extra requirements: supported environment, permissions, isolation, data and secrets handling, safe examples, error handling, cost limits and accessible alternatives. These are **open technical and safety designs**, not authorisation to run learner code or provision infrastructure. The blueprint should represent an activity without asserting a particular sandbox, AWS service or database implementation.

## 9. Authoring ordered content: proposed contract

The Founder wants content authored so that the frontend can later reproduce the intended experience and database ingestion is reliable. The recommended starting approach is version-controlled, readable Markdown with machine-readable metadata and ordered step definitions. The vault is the proposed authoring and review source; an approved release would be published to delivery systems. Exact format and authority for any future editor require confirmation and implementation design.

At minimum, a future lesson contract should define, subject to review:

- Stable programme, module, lesson and step identities; title, sequence and language independent of filenames.
- Content version and authoring/review state; separate publication approval and release identity.
- Capability and objective references; expected learner time as a tested estimate.
- Ordered step identity, type and content or content reference; accessible presentation and activity instructions.
- Tutor permissions and support boundaries; hints and feedback appropriate to the activity.
- Whether a step is required or optional only when programme rules define it; practice versus formal assessment designation and prior notice.
- Source, rights, reviewer and approval lineage; links to scripts, translations, media and affected assessment material.
- Clear visibility classification and an explicit learner/tutor/assessor access boundary; private learner data is not authored into curriculum files.

The illustration below shows **sequence only**; it is not a complete valid schema, approved field names, database layout or evidence of a working validator:

```yaml
lesson_id: example-risk-identification
version: draft-example
master_language: en
steps:
  - {id: opening, type: opening_hook, order: 1}
  - {id: follow_up, type: tutor_interaction, order: 2}
  - {id: purpose, type: learning_purpose, order: 3}
  - {id: concept, type: content_block, order: 4}
  - {id: worked_example, type: worked_example, order: 5}
  - {id: practice, type: practice_activity, order: 6}
  - {id: context, type: content_block, order: 7}
  - {id: application, type: project_contribution, order: 8}
  - {id: check, type: understanding_check, order: 9}
  - {id: close, type: closure, order: 10}
```

A future testable contract must specify content payloads/references, ordering and uniqueness, supported field types, optionality, locale and fallback behaviour, validation messages and evolution rules. Do not assume a single flag captures assessment policy or access control. A step need not map one-to-one to a frontend screen or a database table.

## 10. English master, tutor and media lineage

English is the authoritative master language for all programme content. Approved English programme content establishes what is taught; an approved English master tutor script determines how a scripted teaching delivery presents it. Reviewed regional scripts derive from the English master script; reviewed pre-generated audio derives from the relevant approved script. The AI tutor may provide interactive text explanations within governed boundaries; pre-generated audio is not real-time interactive voice.

Track programme/lesson/step and source versions, script language, review, voice/tool and dependent audio as appropriate. A meaningful source change requires impact review of practice, tutor material, regional scripts, audio and assessment; it does not automatically require regenerating everything. Edge-TTS provider, rights, processing geography and compliance with the Founder's AWS-first/India-only learner-data and AI-processing direction remain to be verified before a production workflow is approved.

The Founder’s team generates, quality-checks and approves prepared audio; the Founder personally uploads the approved `Audio/` folder. Uploaded files under this approved-output process are considered approved audio. [[academy-audio-filename-dictionary-v0.3]] specifies approved initial object paths, non-overwriting revision suffixes and linked source-script versions; actual bucket and base URL remain undecided. Script-only sharing must be minimum necessary and excludes full lesson files, internal source material, protected keys and learner data. Audio quality approval does not approve underlying teaching changes, provider terms or learner release. No production or upload is claimed here.

### Learner continuity and clear controls

When the text tutor is temporarily unavailable, authorised written content should remain readable where technically possible, with a notice; required tutor-dependent activities may wait until service returns. When audio is temporarily unavailable, written content remains accessible where authorised and technically possible, with notice. These fallbacks do not remove the first-release prepared-audio requirement or change programme sequence.

On return, offer the learner the last saved lesson position and allow earlier content to be revisited within entitlement and programme rules. If recent progress could not be saved, clearly notify the learner and offer a practical next step where possible. Define save granularity, cross-device behaviour, failure detection, retry and recovery later; do not promise to recover unsaved work or imply that a service exists.

Clearly label required and optional activities. Optional practice must not become an undisclosed prerequisite. Provide an explicit Continue action after required content and applicable activities, preserving programme-specific completion and progression rules. Showing a page, audio ending or selecting Continue alone is not evidence of competence or an automatic formal pass. Exact checks, unlocking and interface design remain open.

Allow learners to report a suspected lesson or tutor-explanation error, acknowledge the report and refer material errors for authorised review and correction under controlled content governance. A report does not itself prove an error or automatically change the curriculum; AI must not silently alter approved teaching. Define triage, authority, privacy and response time.

### Prepared audio and written lesson together

Make the authoritative written lesson and prepared audio accessible together in the lesson. The separately approved script explains the lesson faithfully but need not read it word for word. Written teaching and prepared audio are first-release requirements, and relevant teaching precedes practice. This does not require a fixed screen design, mandatory playback or a time-aligned transcript. Verified users can access each programme's first two lessons free in text and prepared audio without the AI tutor.

Provide play, pause and replay, plus seeking where practical; offer a small range of playback speeds where supported without changing the approved audio file. If the learner leaves a segment, offer to resume from a saved position where practical, with replay. Supported devices, speeds, accessibility, intelligibility, save and recovery require design and testing. Do not promise recovery of an unsaved position or suggest playback is already implemented.

## 11. Privacy, knowledge boundaries and assessment

- Quintuple's vault and substrate remain internal; learner-facing lessons use approved purpose-written methods, diagrams and fictional or sanitised cases. A real case requires evidence, permission and review. Learners and the ordinary tutor do not receive general internal vault access.
- Separate learner-facing teaching, ordinary tutor context, protected formal questions/keys, and assigned faculty/assessor materials. Location and metadata alone do not enforce permissions; future implementation and verification are required.
- Distinguish ordinary private tutor support, a disclosed faculty-reviewed Tutor-led Learning Session and formal assessment. A designated session may count as formal evidence only if disclosed beforehand, standards defined, an approved assigned human assessor reviews it and appropriate feedback/challenge or reassessment is available. AI does not independently determine certification.
- Keep B2C and B2B identities and records separate. Sponsor reporting is limited to approved status and outcomes; private tutor conversations, raw answers and private faculty notes are not visible by default under [[academy-authorization-architecture-v1.2]].
- Define notices, retention, corrections, consent/legal basis where applicable, assignment scope and evaluation safeguards separately; this blueprint does not establish these policies or implement security controls.

## 12. Quality and future publishing gates

Before a proposed lesson release, check:

| Gate | What must be established |
|---|---|
| Learning | Purpose, capability alignment, useful sequence, correct examples, suitable practice and accessible alternatives. |
| Structure | Supported step types, stable unique identifiers, explicit ordering, required metadata and valid capability/content references. |
| Authority | Accurate and traceable sources, rights, currentness, appropriate subject/legal review and approval of English master content. |
| Boundaries | Proper learner/tutor/faculty/assessor classification; no internal secrets, unapproved vault material or protected assessment keys in learner/tutor content. |
| Lineage | Scripts, translations, audio and assessment point to reviewed source versions; changed dependencies flagged. |
| Delivery | Programme sequence and applicable accessibility/notice rules are represented; tests establish that the delivered sequence matches the approved version. |

Automated validation can detect structural and some reference errors, not establish factual accuracy, pedagogy, fairness, legal validity or operating controls. A future workflow should validate before publishing; rejected material should not be released, releases should be traceable and corrections or rollback should be designed. The review, publication authority, change severity and handling of learners already studying an earlier version remain open.

## 13. Conceptual implementation boundary

Potential future records include programme/module/lesson and ordered content versions, media lineage, enrolment/progress, milestone assignments and review, and protected assessment data. They are conceptual categories, **not a table design or instruction to migrate**. Compare with the existing local applications and database when development is authorised before deciding which tables, constraints, APIs, renderers or migrations are needed. Avoid a separate table for every paragraph as an assumption, and do not assume a single opaque field meets access and versioning needs.

Learner progress, paid-content completion for sponsored-seat rules, practice evidence, competence and formal assessment are distinct. Publishing a new lesson version must not silently change a learner's progress or assessment conditions. Version pinning, changes during enrolment, correction, rollback and accessibility/media fallback require explicit design and testing. No current database or frontend compliance is claimed.

## 14. Open decisions and next steps

AG/FDE programme and English-master script authoring is complete as approved by the Founder; use the approved programme sources and [[academy-tutor-scripts-index-v0.1]]. The AG and FDE examples in this blueprint are illustrative, not replacements for those lessons. Continue to validate and design the following before separately authorised implementation and release:

1. Activity labels, required sequencing and completion checks, non-AI alternatives and accessibility acceptance criteria, without imposing an unapproved universal gate or screen count.
2. Programme-defined milestone sessions, faculty capacity and assessment notices, standards and human review under the companion architectures.
3. Testable content and publication contracts, identifiers, payloads, references, permissions, versioning and validation. Steps are conceptual educational building blocks, not an approved schema or one table per paragraph.
4. Playback and supported speeds/devices, delivery, save and failure recovery, error-report handling and intelligibility testing; provider identity, rights and processing location, bucket and base URL remain open. No offline capability or mandatory audio playback is assumed.
5. Version transition, learner notice, quality records, tutoring tests and human review costs. Respect controlled correction and enrolled-version rules.
6. Individually review legacy lesson, corpus and tutor constraints, including time locks, anti-piracy, source access and sequencing; obtain approval for any change or supersession. No legacy decision is silently discarded. Fresh requirements authoring and separately authorised local development are the direction; historical repositories are not the default blueprint.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft captures the Founder-approved guided sequence and proposes experience phases, ordered step types, AG and FDE examples, structured-content principles, privacy boundaries and unresolved implementation decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking this document; explicitly open decisions remain unresolved. |
| v1.1 | 2026-11-23 | Founder approved controlled lesson delivery and experience amendment; recorded completed authoring, audio handoff, learner continuity and playback direction; operational and release gates remain open. |
