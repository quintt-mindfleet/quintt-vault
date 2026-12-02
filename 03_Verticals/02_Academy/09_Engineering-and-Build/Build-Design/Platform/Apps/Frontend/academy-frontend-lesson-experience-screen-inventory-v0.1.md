---
title: "Academy Frontend — Lesson Experience Screen Inventory"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# S06 — Lesson and prepared audio: proposed screen inventory

**Purpose:** translate the Founder-approved [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Experience and Content Blueprint v1.1]], related architecture, system specifications and an actual AG lesson into a practical list of learner-facing views for screen-by-screen design. The Founder approved the [[academy-lumi-ag-learning-path-study.png|S05 learning-path desktop visual]] and asked for this list **before** S06 visual design.

This is a **discussion proposal**, not an approved fixed route, mandatory screen count, implemented renderer or release decision. Since the inventory was drafted, the Founder has approved [[academy-experience-design-start-v0.1|one representative desktop visual for each of L01–L08]], at the visual scope and limitations recorded there; that does not approve the inventory as a fixed route, generated content, functionality or release. The blueprint explicitly says that a learning step is **not necessarily a separate screen**. Several steps may share a screen; a rich step may need more than one state. Exact content, page boundaries, accessibility behaviour and progression must be reviewed against each approved lesson and programme.

## 1. How the lesson is organised

```text
Programme → Module → Lesson → ordered learning steps
                         └── FDE may also have units within modules
```

A **module** groups lessons. A **lesson** has a coherent objective and an authored sequence of learning steps. The blueprint's reusable step vocabulary is **opening hook, learning purpose, content block, worked example, Tutor interaction, practice, lab/code practice, understanding check, application/project contribution and closure**. These are candidate authoring types, not a mandated screen or database schema. Learning phases such as engage, orient, learn, practise, apply, check and close are a design aid, not a mandatory template for every lesson.

The required learning sequence is governed by the programme; the learner may revisit earlier authorised material. Lumi can adapt permitted explanations and practice **within** the sequence, not silently rearrange required content. Relevant teaching precedes practice. No time lock, universal quiz, pass threshold, mandatory audio playback or compulsory AI conversation follows from this inventory.

## 2. Proposed core lesson views

The following are **screen families to discuss**, not eight compulsory separate pages or fixed ordering for every lesson. The approved lesson content determines which experiences are present and their sequence.

| ID | Potential view | What the learner experiences | Typical step types and important boundary |
|---|---|---|---|
| L01 | **Lesson opening / hook** | Enter the selected lesson and encounter a relevant situation, question or demonstration that makes the topic meaningful. | Opening hook; can share the orientation view. The case or story is not automatically an assessment. |
| L02 | **Purpose and orientation** | Understand what this lesson aims to develop, why it matters and how to start or resume. | Learning purpose; show actual authorised context, not a fabricated progress state or unapproved duration. |
| L03 | **Concept / written learning** | Read a focused teaching segment with relevant explanation, diagrams or examples; prepared audio is available alongside the authoritative text. Repeat this view as needed for the lesson's successive concepts. | Content block; audio follows the separately approved script and need not match written words verbatim. |
| L04 | **Worked example / demonstration** | Follow reasoning applied to a scenario, concept or approved technical example, with context and uncertainty made clear. | Worked example; may be presented within L03 rather than a separate screen. Use approved, fictional or appropriately sanitised material. |
| L05 | **Practice and formative feedback** | Try an activity, enter or consider a response and, where authorised and designed, receive feedback or hints and retry. | Practice activity or guided exercise; low-stakes practice is not automatically formal assessment. No assumption that every preview user has an AI Tutor or that AI feedback is mandatory. |
| L06 | **Application / project contribution** | Apply ideas to an approved scenario or develop an artefact such as a structured note. Show what is requested and, if supported, the actual saved state. | Application/project contribution; does not automatically submit formal evidence or grant a pass. |
| L07 | **Understanding check and reflection** | Consider an appropriate question, explain understanding or reflect; receive applicable guidance or a route back to material. | Understanding check/reflection; no invented pass mark, automatic failure or gate. Formal assessment requires separate designation and prior notice. |
| L08 | **Lesson close and continue** | Summarise the lesson, let the learner revisit relevant material and offer a clearly labelled next action under current programme rules. | Closure; Continue, a completed audio track or page display alone is not proof of competence or formal passing. |

**Other conditional experience:** an FDE lesson may require a **technical-work / lab handoff** for authorised local application-building, testing or practice. This is not mandatory for AG, an Academy-hosted coding agent or a built-in code sandbox. Environment, evidence, safety, access and alternative experience remain for separate design. [[academy-l2-ordered-lesson-content-boundaries-v1.0|Ordered-content boundaries]] and [[academy-sys-07-assessment-faculty-specification-v1.0|assessment requirements]] remain applicable.

## 3. Shared lesson controls and supporting states

These should be designed **across the relevant views**, rather than automatically becoming separate screens:

- **Prepared-audio controls:** play, pause and replay, with seeking where practical and a small range of supported speeds where supported; saved-position resume where practical. Written English teaching and separately approved prepared audio are available together. The script explains the lesson faithfully but need not be word-for-word or time-aligned with the text. Playback is not mandatory, and interactive voice is not implied.
- **Lumi and other personas:** eligible paid users may ask Lumi for teaching explanations and help within approved content; free-preview learners may use the Founder-approved **non-teaching** Lumi introduction and navigation direction, subject to charter reconciliation. No teaching Tutor in free preview. Handoffs to other personas require independently checked authority, minimal context and applicable user approval.
- **Navigation and continuity:** identify the lesson and current place, provide an explicit Continue action when appropriate, revisit earlier authorised material, return to the learning path and offer last saved position where supported. Do not promise that unsaved work can be recovered; show saved, pending or not-saved truthfully. Exact progress granularity and unlock rules remain open.
- **Required / optional:** labels must reflect approved programme rules; optional practice is not a hidden prerequisite. Do not measure competence by clicking through.
- **Help and error reporting:** support a way to report a suspected lesson or Tutor error and request help; a report is not proof of an error, and AI does not silently alter approved content. Report, correction and support flows require separate design.
- **Unavailable / recovery states:** describe missing audio, unavailable Tutor, failed save, lost connectivity, unknown access or an unavailable check. Permit authorised written reading when technically possible; a failed required permission check must not be bypassed. No offline mode, automatic recovery or service availability is assumed.
- **Accessibility and devices:** plan semantic reading order, keyboard and screen-reader access, focus, accessible audio controls, readable responsive text and reduced/no-motion interaction. AG learning and FDE written learning target mobile and desktop; FDE application-building/testing requires desktop/laptop. Standards and actual acceptance tests remain to be specified and performed.

### Separate from ordinary lesson view

A designated **Tutor-led Learning Session** is a structured milestone with advance disclosure that assigned Quintuple faculty review relevant evidence; it is not the same as ordinary private Tutor chat. **Formal assessment** requires its own advance disclosure, authorised human assessor, protected content and applicable review/feedback rules. These may span lessons/modules and connect to S09–S11; do not silently turn normal practice into either experience. See [[academy-learning-experience-architecture-v1.2|Learning Experience Architecture]] §§7–9 and [[academy-sys-07-assessment-faculty-specification-v1.0|SPEC-07]].

## 4. Concrete example — AG Module 01, Lesson 01

The approved written lesson [[ag-m01-l01-beyond-the-model-v1.0|Beyond the Model]] contains the following **ten authored steps**. This is the actual lesson's order, not a claim that Academy needs ten screens, a required number of clicks or a finished player. Mapping to the view families above is illustrative.

| Authored step | Content or activity | Possible view family |
|---|---|---|
| 01 | The recommendation that looked like a decision — opening hook | L01 |
| 02 | What you will learn — learning purpose | L02 |
| 03 | The model is one component — content block | L03 |
| 04 | The application surrounds the model — content block | L03 |
| 05 | The organisation is wider than the application — content block | L03 |
| 06 | Suggestion, decision and action — worked example | L04 |
| 07 | Practice: see the layers — practice activity | L05 |
| 08 | Apply: make a first system note — application | L06 |
| 09 | Understanding check — check and reflection | L07 |
| 10 | What to carry forward — closure | L08 |

This approved lesson uses the fictional Harbour Dairy Distribution scenario. The blueprint’s separate **“Identifying AI Risks”** example is illustrative and is not a substitute for this lesson. Internal authoring notes and separate tutor guidance are not automatically learner-facing. Its timing is unvalidated. The first two AG lessons are in free preview after verification, with text and prepared audio but no teaching Tutor; release and audio readiness still need separate evidence.

## 5. Architecture and system specifications reviewed

| Source | Relevance to the screen discussion |
|---|---|
| [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Experience and Content Blueprint v1.1]] §§3–8, 10–11 | Programme/lesson/step hierarchy, learning phases, candidate step types, audio, continuity and privacy. |
| [[academy-learning-experience-architecture-v1.2|Learning Experience Architecture v1.2]] §§6–9 | Common lesson pattern; private Tutor, faculty-reviewed sessions, assessment and progress are distinct. |
| [[academy-programme-and-content-architecture-v1.3|Programme and Content Architecture v1.3]] and [[academy-tutor-architecture-v1.2|Tutor Architecture v1.2]] | Content authority, sequence and independently governed Tutor behaviour. |
| [[academy-sys-05-content-delivery-specification-v1.0|SPEC-05 Content and Learning Delivery]]; [[academy-content-learning-delivery-detailed-specification-v2.1|Content and Learning Delivery detailed specification v2.1]] | Written/audio delivery, order, status, preview, access and recovery requirements. |
| [[academy-l2-ordered-lesson-content-boundaries-v1.0|Ordered lesson content boundaries]] and [[academy-l2-prepared-audio-segment-and-branch-boundary-v1.0|Prepared audio segment and branch boundary]] | Step and media lineage are logical responsibilities, not proof of a separate screen, schema, player or audio asset. |
| [[academy-sys-04-programme-entitlements-specification-v1.0|SPEC-04 Entitlements]] and [[academy-authorization-architecture-v1.6|Authorization v1.6]] | Verified user, account, programme, entitlement and FDE prerequisites are independent checks. |
| [[academy-sys-06-ai-teaching-knowledge-specification-v1.0|SPEC-06 AI Teaching and Knowledge]] and [[academy-experience-tutor-memory-v1.0|Tutor interaction and memory]] | Paid teaching, relevant context, privacy and appropriate personalisation; reconcile later non-teaching Lumi direction. |
| [[academy-sys-07-assessment-faculty-specification-v1.0|SPEC-07 Assessment, Faculty and Certification]] and [[academy-experience-assessment-certification-v1.0|Assessment interaction]] | Human assessment, protected evidence and separate formal pathways; not a default lesson screen. |
| [[academy-experience-lesson-delivery-v1.0|Lesson delivery interaction requirements]] and [[academy-lesson-and-tutor-delivery-decision-v1.1|Lesson and Tutor Delivery Decision]] | Text and prepared audio together, controls, continuity, reporting and experience constraints. |

The listed specifications are approved at their stated scopes, not proof of implemented services, actual audio production, successful tests or learner release. Later applicable controlled decisions also apply.

## 6. Suggested first design discussion

Begin with a **shared lesson reading view** that can accommodate the opening/purpose and teaching segments, with written content, prepared-audio controls and appropriately scoped Lumi navigation. Then discuss how worked examples, practice, application, checking and closure should appear, keeping each lesson's actual sequence. This is a recommendation, not an approved screen layout or requirement that all phases use one layout.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Reviewed the lesson blueprint, relevant architecture and system specifications; mapped proposed S06 view families, shared controls, boundaries and actual AG Lesson 01 steps. | Draft for Founder discussion at that stage; no additional gates, screen layouts, implementation or release approved by the inventory. |
| Visual studies | Linked the later Founder-approved representative L01–L08 desktop studies and retained the inventory's content and governance boundaries. | Static visuals approved at stated scope; inventory, interaction states, implementation and release remain separate. |
