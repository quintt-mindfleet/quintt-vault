---
title: "Quintuple Academy Learning Experience Architecture"
type: vertical-kb
status: locked
version: v1.2
supersedes: "[[academy-learning-experience-architecture-v1.1-superseded-2026-11-23]]"
canon_version: v1.2
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - masterpod
  - chropod
  - ctopod
  - designpod
  - ethicspod
related:
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-repository-audit-summary-v1.0]]"
  - "[[academy-repository-audit-tutor-v1.0]]"
  - "[[Lesson-Module-Architecture-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-learning-experience-architecture-v1.2.md"
tags: [academy, learning-experience, teacher-in-the-loop, ai-tutor, mastery, governance]
---

# Quintuple Academy Learning Experience Architecture

## 1. Purpose and status

This Founder-approved v1.1 architecture records the direction for the learner experience. It incorporates the [[academy-learning-experience-amendment-proposal-v0.1|approved amendment proposal]]; [[academy-learning-experience-architecture-v1.0-superseded-2026-11-23|v1.0]] is preserved in the vault archive. It sets out the intended journey, the governed role of the AI tutor and Quintuple faculty, and the distinction between practice and formal assessment. Detailed programme, assessment, tutor and technical specifications remain to be designed.

Quintuple Academy is an AI-native learning experience platform built as **Intelligence as a Governed System (IaaGS)**. Its value is not simply delivering content with AI. It is the governed relationship between approved curriculum, personalised support, demonstrated learning and accountable human judgment. Sophistication means purposeful and trustworthy adaptation; immersion means learners actively think and apply, not merely consume content or encounter visual effects.

**Status:** locked after Founder review. The approved direction is frozen; explicitly listed open decisions remain unresolved. This is not proof of implementation, an approval of every operational detail, or permission to resume development, modify infrastructure or run migrations. Academy development remains paused.

## 2. Boundaries and related documents

- [[academy-authorization-architecture-v1.2]] defines identity, scoped authority, sponsor visibility, entitlements and seat-credit direction. This learning architecture does not replace it.
- [[academy-repository-audit-summary-v1.0]] and [[academy-repository-audit-tutor-v1.0]] are historical source-only audit evidence, not proof that the target experience exists or works. The Founder selected fresh development and fresh authoring rather than repair or automatic reuse. Old MVP implementation documents are references, not the fresh-build blueprint; leave old repositories untouched until a separately authorised later decision.
- [[Lesson-Module-Architecture-v1.0]], [[Academy-Platform-Tutor-Architecture-v1.0]] and [[academy-corpus-and-persona-knowledge-boundary-v1.1]] are earlier Academy documents intended for later reconciliation and, where approved, controlled supersession by the appropriate redesigned documents. The lesson document includes time-lock and content-protection rules; the tutor and corpus documents specify legacy constraints. Their treatment requires an explicit mapping and the applicable amendment and supersession process. This document does not silently amend, archive or supersede them. Earlier specifications may conflict with this direction; no blanket authority resolution is implied.
- The new Academy System Architecture has been discussed but has not yet been authored. This document does not assert a parent link to a nonexistent document.

## 3. Learning promise and programme ownership

Quintuple Academy aims to give each learner a governed, personalised journey that helps them understand concepts, practise in context and demonstrate the capability a programme promises. Content exposure alone is not proof of competence.

AI Governance and Forward Deployed Engineer (FDE) are the first two programmes, not the boundaries of the platform. Quintuple owns their programme IP and controls their curriculum, faculty and assessment. Future programmes may be introduced; their ownership and governance are not assumed. Learners include B2C individuals and B2B organisation-sponsored learners, with separate accounts and privacy boundaries under the authorization architecture.

## 4. Founder-approved experience principles

1. **Defined programme order:** learners follow the programme's defined sequence. Personalisation changes explanation and practice, not an unapproved reordering. Learners may revisit earlier material within valid entitlement and programme rules without skipping required order; detailed progression and unlocking rules follow approved programme content and remain to be specified where open.
2. **Active tutor companion:** the AI tutor accompanies learning and helps when useful. The learner can control engagement with it; the tutor is clearly identified as AI, not a human teacher.
3. **Personalisation within governed curriculum:** the tutor can explain an approved concept differently and offer relevant practice without silently changing curriculum or presenting unsupported material as Quintuple doctrine.
4. **Learning through application:** learners should understand, practise and demonstrate capability, not merely watch or mark content complete.
5. **Teacher-in-the-loop:** at defined programme milestones, the AI conducts a structured Tutor-led Learning Session and assigned Quintuple faculty reviews relevant evidence. Faculty also intervenes on appropriate escalation. Ordinary tutor interactions are not all automatically faculty-reviewed.
6. **Practice and assessment are distinct:** sessions provide learning and feedback by default. A programme may designate a specific session as formal assessment evidence under §8.
7. **Accountable assessment:** Quintuple-approved, explicitly assigned human assessors remain responsible for formal Applied Project, Professional Review and certification assessment decisions for the first two programmes. AI can assist an approved process but does not independently determine certification or issue a certificate.
8. **Visible, revisable reasoning:** distinguish learner evidence from AI observations and uncertainty. Do not treat an AI inference as an unquestionable verdict or a diagnosis of the learner.

## 5. The governed learning journey

| Stage | Learner experience | Governance and design boundary |
|---|---|---|
| Understand the starting point | Provide relevant background, goals and, where used, a short self-assessment or diagnostic. | The purpose is clear; the learner can correct the profile. Early inferences are revisable and must not become a barrier to entry by default. Exact diagnostic design is open. |
| Establish the destination | Understand the capability, learning objectives, practice and completion expectations. | Each programme should connect objectives to practice and assessment evidence through a capability map. Programme-specific maps remain to be authored. |
| Learn the concept | Engage with approved lesson content and examples; paid learners may seek explanations from the text tutor. | English written lessons are authoritative; prepared English audio is intended for first release. Provider approval, audio production and listening review are separate. Free previews have no AI tutor. |
| Check understanding | Answer questions, explain ideas or consider a scenario. | Clearly distinguish low-stakes practice from formal assessment. |
| Adapt support | Receive suggestions for alternative explanations, practice, prerequisite review or faculty escalation. | Guided recommendations stay within the approved programme and remain understandable and revisable. Sequencing and required programme rules do not change autonomously. |
| Apply capability | Use the concepts in practical work relevant to the programme. | The programme defines the activity and evidence. Illustrative scenarios are not approved assessment specifications. |
| Human assessment and completion | Where required, an assigned human assessor reviews the relevant evidence and determines the outcome under programme rules. | Completion and certification require the programme's defined conditions; no certificate is earned through partial progress alone. |

An onboarding wizard follows sign-up for each user, with a guided introduction and meaningful recommendations. Onboarding questions, information, purposes, notice and optionality remain ongoing requirements until wider Academy authoring is complete. Learner-supplied context and any self-assessment are revisable inputs for support, not permanent diagnoses or automatic entry barriers. Explain recommendations and allow exploration of eligible alternatives.

The journey is a repeatable loop: **understand → teach → practise → observe evidence → adapt support → apply → assess through an accountable process**. The amount of support and the concrete steps are determined by the approved programme, not a universal scoring algorithm.

## 6. Common lesson experience

Each programme should use a coherent lesson pattern while selecting examples and activities suited to its subject:

1. **Purpose:** make the intended capability and its relevance clear.
2. **Concept:** present approved content and relevant examples.
3. **Tutor interaction:** let the learner ask questions, request another explanation or explore an appropriate scenario.
4. **Practice:** provide a low-stakes opportunity to apply the concept and receive feedback.
5. **Understanding check:** offer an appropriate way to demonstrate understanding in line with programme rules.
6. **Continue or revisit:** recommend proceeding, review, more practice or support as appropriate.

Present written teaching, prepared audio, relevant approved activities and applicable paid text tutor as a coherent lesson experience. Approved activities follow relevant teaching; formative retries are permitted under programme rules. This is not a specification that every step is a separate screen, every interaction must be mandatory, or a particular score or automated gate is already decided. Programme-specific sequencing, thresholds, accessibility and failed-check handling remain to be specified where open.

Initial delivery is online. AG learning and FDE written learning support mobile and desktop; FDE application-building, testing and related work require a desktop or laptop. Written lessons may remain usable when audio or tutor service is unavailable, subject to actual service and access conditions. Explain the affected capability and provide an appropriate support route; specify and test degraded service.

## 7. Tutor-led Learning Sessions and teacher-in-the-loop

### 7.1 Interaction types

| Interaction | Purpose | Human access and learner expectation |
|---|---|---|
| Private tutor support | Learner-led questions, explanations and ordinary practice. | Not automatically sent to faculty. Relevant material may be shared or escalated under an approved process. Organisations do not automatically receive private tutor conversations. |
| Tutor-led Learning Session | Scheduled, structured AI-led questioning and support at defined milestones. | Learner is told beforehand that relevant session evidence will be reviewed by assigned Quintuple faculty. The AI is identified as AI. |
| Formal assessment | Evidence for a defined assessment or certification decision. | Learner is told beforehand when a designated session counts as assessment evidence. An approved, assigned Quintuple assessor reviews it under programme rules. |

A Tutor-led Learning Session and its later human faculty review are distinct activities. Do not describe an AI conversation as if the learner spoke live to a human teacher. Milestones are programme-defined; after reaching one, the learner selects an available session window. Specific milestones, windows, faculty capacity, response times and the minimum guaranteed level of direct human interaction remain to be defined or checked against approved programme content.

### 7.2 Milestone session flow

1. **Reach the milestone:** the learner meets the relevant programme's conditions and selects an available window. Explain the session's purpose, AI identity, relevant faculty review and whether any evidence counts formally **before** it begins.
2. **AI-led interaction:** the AI conducts the structured learning interaction under approved programme rules. This does not claim that a human faculty member is live with the learner.
3. **Interruption:** preserve evidence where possible, tell the learner what happened and route continuation or rescheduling fairly under programme rules. Evidence integrity and exact recovery mechanics remain open.
4. **Assigned human review:** every designated session receives review by assigned Quintuple faculty. The brief separates what the learner said or did, AI observations and uncertainty; faculty can inspect relevant underlying evidence and challenge the AI interpretation. Ordinary private tutor conversations are not automatically included.
5. **Feedback and next action:** show review status, notify delays where appropriate, and provide suitable faculty feedback and next steps. Whether the learner may continue before review is decided by the programme/milestone and disclosed, not by an assumed global rule. No fixed turnaround, minimum live human interaction or programme-specific count is invented.

Formal Professional Review is a separate asynchronous recorded AI-conducted assessment interaction within an available window after prerequisites, with an assigned approved human assessor making the independent decision. The assessment architecture and approved programme content govern its evidence, standards, feedback and challenge; the session flow above does not silently replace them.


### 7.3 Human review responsibilities

| Responsibility | AI tutor | Assigned Quintuple faculty / assessor |
|---|---|---|
| Structured questions and personalised follow-up | Performs within approved curriculum and session boundaries. | Quintuple defines or approves teaching approach; faculty may intervene. |
| Summarise evidence and recommend practice | Assists, clearly separating evidence, inference and uncertainty. | Reviews, challenges, confirms or changes recommendations. |
| Human judgment on reviewed learning | Does not claim human judgment. | Assigned faculty applies judgment; human follow-up where needed. |
| Formal Applied Project / Professional Review assessment | May assist only under an approved assessment process. | A separately approved and assigned assessor is accountable. |
| Certificate issuance or revocation | No independent authority. | The separately designated certificate authority and process remain open; faculty/assessor status alone does not grant issuance. |

Every designated milestone session receives faculty review; the programme defines which milestones are designated. Ordinary tutor practice is not automatically reviewed. Review workload, quality, faculty capacity and turnaround are to be measured and defined, not assumed. No numerical saving or review time is guaranteed.

## 8. Practice and formal assessment

Tutor-led Learning Sessions are **learning and feedback by default**. A programme may designate a specific session as assessment evidence only where:

- The learner is informed before the session that it counts.
- The programme defines what capability is assessed and the relevant evidence and standards.
- A Quintuple-approved assessor is explicitly assigned to review the evidence.
- The learner receives a defined route to feedback and, where appropriate, challenge or reassessment.
- AI does not independently determine the certification outcome.

The assessment design must also prevent an assessor from assessing their own work and respect the authorization architecture. Details of assessor certification, conflict handling, appeal, reassessment and certificate issuance are deferred to the appropriate assessment architecture and programme design.

## 9. Progress, practice and competence

| Measure | Purpose | Boundary |
|---|---|---|
| Content progress | Records completion of paid or other programme content under defined rules. | Not equivalent to mastery. For B2B seat credit, the Founder-approved weighted paid-content bands in the authorization architecture apply. |
| Practice evidence | Records relevant low-stakes attempts, guidance and feedback. | Mistakes in practice must not silently be represented as a formal assessment result. |
| Demonstrated competence | Records evidence against defined programme assessment requirements. | Formal decisions follow approved standards and accountable human assessment where required. |

Show lesson and module status, completed activities and upcoming requirements, with formal assessment and certificate status separate. Do not collapse these into one unexplained AI-generated mastery score. AI may suggest practice or help interpret evidence, but formal requirements remain explicit. The data model, metrics, retention and any numerical thresholds remain open.

## 10. Learning privacy and data boundaries

- B2C and B2B identities and records remain separate; a sponsor cannot see personal B2C learning or another organisation's records.
- Sponsors receive the approved enrolment, progress, completion and assessment-outcome reporting described in the authorization architecture, not private tutor conversations, raw answers or private faculty notes by default.
- Private tutor support is distinct from a session disclosed as subject to faculty review. Faculty access is limited to assigned work and the relevant evidence; escalation and sharing require defined processes.
- Learners should understand the purpose of profile information and session review. Privacy notices, legal basis, retention, correction and deletion rules require separate policy and appropriate legal review.
- AI observations about a learner are revisable, must not be represented as a diagnosis, and should not be shared with an organisation by default. Learners can inspect and request correction or removal of applicable saved tutor learning context under governed rules. Saved memory is distinct from conversations and formal records; legal basis and retention remain to be reviewed.

## 11. Governance and quality of the experience

The tutor is a governed learning companion: explain, guide, question and support practice within approved programme material; acknowledge uncertainty and offer another explanation, approved practice, Quintuple support or faculty escalation when appropriate. It must not invent or change programme requirements, reveal protected assessment answers, expose another learner's data, grant authority or independently issue certificates. Approved corpus boundaries, session-evidence controls, evaluation and monitoring require detailed future architecture; this document does not claim these controls already operate.

The learner must know when they are interacting with AI and when a session will be reviewed or used as formal evidence. Faculty must be able to challenge AI summaries and access relevant source evidence. Programme outcomes and the learner's experience should be understandable even when AI assistance is used.

Future validation should examine learner understanding and practical capability, tutor grounding and review-brief quality, escalation appropriateness, faculty review time and capacity, and the accuracy of assessment evidence. Measures, methods and acceptance thresholds are open. Do not equate AI usage or content completion with learning effectiveness.

## 12. First-release boundary and open decisions

First release is intended to support B2C and B2B, AG and FDE together, and AG/FDE FQP access and qualification workflows. After email verification, the first two lessons of each AG and FDE are free in text and prepared English audio, without AI tutor access. Free progress carries forward after purchase within the same account and programme version. All approved FDE scenario packs are intended for first release: suggest a default based on industry and permit free choice; explain consequences and preserve evidence when a controlled change occurs. Programme authoring approval is not release approval.

Historical repository audits remain source-only evidence and lessons, not a repair or reuse mandate. Fresh authoring defines the rebuild. Earlier lesson, tutor and corpus documents contain constraints to review under controlled reconciliation; no blanket supersession is claimed. The old MVP repositories remain untouched until a separately authorised later decision.

| Decision or dependency | Status and next action |
|---|---|
| Milestones, progression, windows and interruptions | Check actual milestones and any review-before-progression requirements against approved programme material; specify scheduling, disclosure, interruption, integrity and accessible feedback. |
| Faculty availability | Define faculty capacity, response times, delay handling and the minimum guaranteed level of direct human interaction; no response-time promise is implied. |
| Onboarding and diagnostic | Keep wizard requirements ongoing until broader authoring is complete; determine information, purposes, notice, optionality and correction then. |
| Formats, audio and accessibility | English written lessons and prepared English audio are first-release directions; provider rights, processing, production, listening and accessibility acceptance evidence remain separate. |
| Programme sequencing, activities and thresholds | Preserve approved AG/FDE programme rules and define any remaining progression, activity and threshold details without inventing new gates. |
| Tutor, memory and evidence | Define prompts, corpus, saved context, evidence brief, safeguards, privacy, retention, access and evaluation under the approved tutor, governance and programme authorities. |
| Assessment and certificates | Apply approved programme evidence, standards, disclosure and independent human assessment; define challenge, issuing authority and operations under relevant authorities. Approved AG FQP sources require verified full AG completion including formal requirements before study; certificate issuance may follow verified completion. Verification arrangements remain open. |
| FDE scenarios and versions | Specify scenario-change consequences, evidence preservation and approved version transitions. |
| Release and local development | Synthetic UAT and applicable product, content, governance and operational gates precede a release decision; local work, external-system changes and deployment require separate authorisation. |
| Legacy constraints | Review earlier lesson, tutor and corpus rules individually; apply controlled mapping and any approved supersession, without automatic reuse or blanket retirement. |

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records Founder-approved learning journey, defined programme order, active AI companion, teacher-in-the-loop milestone sessions, assessment boundaries and open decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking the architecture; open decisions remain open. |
| v1.1 | 2026-11-23 | Founder approved controlled amendment covering first-release modalities, onboarding context, programme-specific milestone sessions, faculty review, progression and interruption, learner privacy and fresh-build direction. Open operational, legal and programme-specific details remain open. |
| v1.2 | 2026-11-23 | Incorporated Founder-approved historical-status corrections for existing seat-credit and AG FQP decisions; substantive rules and open implementation preserved. |
