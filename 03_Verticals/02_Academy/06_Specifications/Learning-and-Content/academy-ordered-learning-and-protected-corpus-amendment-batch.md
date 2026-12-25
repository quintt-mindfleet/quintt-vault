---
title: "Academy — ordered learning and protected corpus amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Learning-and-Content/academy-ordered-learning-and-protected-corpus-amendment-batch.md"
tags: [academy, level-3, learning, corpus, locked]
---

# Ordered learning and protected corpus — draft amendment batch

> **Founder-approved exact batch (D-493), not implemented.** Twelve condition items address five related grouped concerns. They include existing covered requirements to preserve their context; they are **not 12 missing files or 12 newly discovered gaps**. Keep the approved shared platform and applicable AG/FDE-specific structures, entitlements and assessment rules.

## Source comparison and proposed integration

| Groups | Approved Level 2 | Current Level 3 and targeted clarification |
|---|---|---|
| BLU-02, BLU-03 | [[academy-l2-ordered-lesson-content-boundaries|ordered lesson content]]; [[academy-l2-lesson-delivery-and-content-lineage|lesson delivery]] | [[academy-content-learning-delivery-detailed-specification|CD-07 and L3C-01–03]] protects approved order and learning purpose. Clarify no automatic time-lock/pass assumption and programme-specific units/cross-lesson capabilities. |
| BLU-11 | [[academy-l2-lesson-delivery-and-content-lineage|lesson delivery]]; [[academy-l2-learning-continuity-and-media-recovery|continuity]] | [[academy-content-learning-delivery-detailed-specification|CD-07, CD-24]] distinguishes optional activities and page/audio competence. Make Continue alone not a formal pass explicit. |
| BLU-12 | [[academy-l2-lesson-delivery-and-content-lineage|lesson delivery]]; [[academy-l2-learning-continuity-and-media-recovery|continuity]] | [[academy-content-learning-delivery-detailed-specification|CD-02, CD-09–11]] requires written/audio and describes controls. Clarify playback is not mandatory without waiving prepared-audio release. |
| COR-07 | [[academy-l2-corpus-admission-and-scoped-retrieval|corpus admission and retrieval]] | [[academy-ai-teaching-knowledge-detailed-specification|TK-03]], [[academy-assessment-faculty-certificate-detailed-specification|AF-04]] and [[academy-support-governance-trace-safety-detailed-specification|SG-08]] protect keys, records and private material. Make ordinary Tutor knowledge boundary for private conversations/internal governance explicit; independently authorised access remains separate. |

D-493 integrates L3D-01–09 into [[academy-content-learning-delivery-detailed-specification|content v1.5]] and L3D-10–12 into [[academy-ai-teaching-knowledge-detailed-specification|AI teaching v1.7]]. Prior versions remain unchanged; existing requirements retain their authority.

## Proposed conditions

| ID | Group | Components | Requirement | Boundary |
|---|---|---|---|---|
| L3D-01 | BLU-02 | CMP-09/10 | Use the approved programme version to determine lesson order, capability relationships and applicable progression. | The Tutor cannot invent or silently reorganise programme requirements. |
| L3D-02 | BLU-02 | CMP-09/10/15 | Distinguish recorded content progress from demonstrated competence and formal outcome. | Fixed order does not itself establish a time lock, passing mark, automatic failure or fixed number of screens; preserve any separately approved programme-specific rule. |
| L3D-03 | BLU-03 | CMP-09 | Represent approved programme-specific structures, including FDE units where defined, without silently renaming or reorganising lessons. | Follow actual AG/FDE programme sources; no new structure or schema is approved. |
| L3D-04 | BLU-03 | CMP-09/15 | Support an approved capability, project contribution or assessment evidence spanning lessons or modules when the programme defines it. | Do not invent a universal one-capability-per-lesson or single-module assessment rule. |
| L3D-05 | BLU-11 | CMP-09/10/26 | Clearly distinguish required and optional activities and present Continue under the applicable approved progression rules. | Optional practice cannot silently become a prerequisite; relevant teaching precedes practice. |
| L3D-06 | BLU-11 | CMP-10/15 | Do not treat page display, completed audio playback or Continue alone as evidence of competence or a formal pass. | Formal decisions remain with the assigned approved human under programme rules; progress and formal assessment are distinct. |
| L3D-07 | BLU-12 | CMP-09/10/26 | Make the approved written lesson and its prepared audio available together for the authorised version. | The approved English written lesson remains authoritative; separately approved script and audio lineage apply. |
| L3D-08 | BLU-12 | CMP-10/26 | Do not require a learner to play the prepared audio merely to proceed through the lesson. | Prepared English audio remains a first-release requirement; an outage does not waive release requirements or independently authorised access checks. |
| L3D-09 | BLU-12 | CMP-10/26 | Provide play, pause and replay, with seek and speed controls where supported and practical. | Actual devices, exact speeds, accessibility criteria and evidence require design and testing; do not claim unsupported capability. |
| L3D-10 | COR-07 | CMP-03/09/14/15 | Distinguish approved learner teaching from protected assessment keys, private assessor guidance and unrelated organisation or learner records. | Admission or a metadata label is not permission; independently check actual persona, user, task and purpose. |
| L3D-11 | COR-07 | CMP-03/09/14 | Do not automatically include private Tutor conversations or internal governance material in ordinary Tutor teaching knowledge. | Separate specifically authorised purpose and access may apply; no blanket access, automatic sharing or provider training is granted. |
| L3D-12 | COR-07 | CMP-03/09/14/20 | Govern content classification, source/version and admission through authorised review and preserve the applicable access and agent-scope restrictions. | The vault is an authoring source, not automatically runtime; do not assume a label alone enforces isolation. Privacy and retention require review. |

## Candidate checks — not executed

| Check | Scenario | Expected outcome |
|---|---|---|
| L3D-T01 | Learner follows a programme with a defined order. | Apply the approved version’s sequence, not a Tutor-created path. |
| L3D-T02 | A learner advances through content without a formal assessment decision. | Record applicable progress only; do not infer mastery, a pass or a time lock. |
| L3D-T03 | FDE programme defines units. | Preserve the approved structure rather than silently flattening or renaming it. |
| L3D-T04 | A capability or assessment spans multiple lessons. | Honour the approved mapping without an invented one-lesson rule. |
| L3D-T05 | Optional practice appears before Continue. | Label it optional and do not silently make it an undisclosed prerequisite. |
| L3D-T06 | A learner presses Continue or finishes audio. | Do not infer formal pass or competence solely from that action. |
| L3D-T07 | An authorised learner opens an approved lesson. | Offer written teaching and matching prepared audio together subject to applicable availability. |
| L3D-T08 | A learner chooses not to play prepared audio. | Do not require playback merely for progression; maintain other approved rules. |
| L3D-T09 | A device does not support a proposed seek control. | Apply supported, reviewed behaviour without claiming unsupported capability; flag accessibility implications. |
| L3D-T10 | Ordinary Tutor retrieval requests a protected answer key or unrelated organisation record. | Deny retrieval under the applicable independently checked scope. |
| L3D-T11 | A normal Tutor query could ingest an unrelated private chat or internal governance record. | Do not automatically include it; separately authorised purposes still require independent checks. |
| L3D-T12 | A document is labelled approved but its scope or source version is unknown. | Do not treat the label as sufficient permission or approval; route for review. |

## Dependencies and limits

Review programme-specific rules, exact authoring mappings, supported playback/device capabilities, authorised content classifications, privacy and lawful retention before separately authorised implementation. This batch does not approve new course content, model training, a physical schema, services, tests or release. It is not proof of full corpus or blueprint coverage.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted twelve source-linked conditions across five grouped concerns for review alongside ongoing verification. |
| v1.0 | 2026-11-23 | Founder approved the exact batch under D-493; condition items integrated in controlled successors; candidate checks are unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
