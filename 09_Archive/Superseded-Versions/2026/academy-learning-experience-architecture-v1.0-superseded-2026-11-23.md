---
title: "Quintuple Academy Learning Experience Architecture"
type: vertical-kb
status: superseded
superseded_by: "[[academy-learning-experience-architecture-v1.1]]"
version: v1.0
canon_version: v1.0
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
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[academy-repository-audit-summary-v1.0]]"
  - "[[academy-repository-audit-tutor-v1.0]]"
  - "[[Lesson-Module-Architecture-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
vault_path: "Quintuple-KB/09_Archive/Superseded-Versions/2026/academy-learning-experience-architecture-v1.0-superseded-2026-11-23.md"
tags: [academy, learning-experience, teacher-in-the-loop, ai-tutor, mastery, governance]
---

# Quintuple Academy Learning Experience Architecture

> **Superseded historical version:** replaced by [[academy-learning-experience-architecture-v1.1]] following Founder approval. Content below is preserved as historical evidence.

## 1. Purpose and status

This Founder-approved architecture records the direction for the learner experience. It sets out the intended journey, the governed role of the AI tutor and Quintuple faculty, and the distinction between practice and formal assessment. Detailed programme, assessment, tutor and technical specifications remain to be designed.

Quintuple Academy is an AI-native learning experience platform built as **Intelligence as a Governed System (IaaGS)**. Its value is not simply delivering content with AI. It is the governed relationship between approved curriculum, personalised support, demonstrated learning and accountable human judgment. Sophistication means purposeful and trustworthy adaptation; immersion means learners actively think and apply, not merely consume content or encounter visual effects.

**Status:** locked after Founder review. The approved direction is frozen; explicitly listed open decisions remain unresolved. This is not proof of implementation, an approval of every operational detail, or permission to resume development, modify infrastructure or run migrations. Academy development remains paused.

## 2. Boundaries and related documents

- [[academy-authorization-architecture-v1.1]] defines identity, scoped authority, sponsor visibility, entitlements and seat-credit direction. This learning architecture does not replace it.
- [[academy-repository-audit-summary-v1.0]] and [[academy-repository-audit-tutor-v1.0]] are source-only, Founder-supplied as-is audit evidence; they do not establish that the target experience exists or works. Local verification is deferred.
- [[Lesson-Module-Architecture-v1.0]], [[Academy-Platform-Tutor-Architecture-v1.0]] and [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] are earlier Academy documents intended for later reconciliation and, where approved, controlled supersession by the appropriate redesigned documents. The lesson document includes time-lock and content-protection rules; the tutor and corpus documents specify legacy constraints. Their treatment requires an explicit mapping and the applicable amendment and supersession process. This document does not silently amend, archive or supersede them. Earlier specifications may conflict with this direction; no blanket authority resolution is implied.
- The new Academy System Architecture has been discussed but has not yet been authored. This document does not assert a parent link to a nonexistent document.

## 3. Learning promise and programme ownership

Quintuple Academy aims to give each learner a governed, personalised journey that helps them understand concepts, practise in context and demonstrate the capability a programme promises. Content exposure alone is not proof of competence.

AI Governance and Forward Deployed Engineer (FDE) are the first two programmes, not the boundaries of the platform. Quintuple owns their programme IP and controls their curriculum, faculty and assessment. Future programmes may be introduced; their ownership and governance are not assumed. Learners include B2C individuals and B2B organisation-sponsored learners, with separate accounts and privacy boundaries under the authorization architecture.

## 4. Founder-approved experience principles

1. **Defined programme order:** learners follow the programme's defined sequence. Personalisation changes explanation and practice, not an unapproved reordering of curriculum. Learners may revisit material; the detailed progression and unlocking rules remain open.
2. **Active tutor companion:** the AI tutor accompanies learning and helps when useful. The learner can control engagement with it; the tutor is clearly identified as AI, not a human teacher.
3. **Personalisation within governed curriculum:** the tutor can explain an approved concept differently and offer relevant practice without silently changing curriculum or presenting unsupported material as Quintuple doctrine.
4. **Learning through application:** learners should understand, practise and demonstrate capability, not merely watch or mark content complete.
5. **Teacher-in-the-loop:** at defined programme milestones, the AI conducts a structured Tutor-led Learning Session and assigned Quintuple faculty reviews relevant evidence. Faculty also intervenes on appropriate escalation. Ordinary tutor interactions are not all automatically faculty-reviewed.
6. **Practice and assessment are distinct:** sessions provide learning and feedback by default. A programme may designate a specific session as formal assessment evidence under §8.
7. **Accountable assessment:** Quintuple-approved, explicitly assigned human assessors remain responsible for formal capstone, viva and certification assessment decisions for the first two programmes. AI can assist an approved process but does not independently determine certification or issue a certificate.
8. **Visible, revisable reasoning:** distinguish learner evidence from AI observations and uncertainty. Do not treat an AI inference as an unquestionable verdict or a diagnosis of the learner.

## 5. The governed learning journey

| Stage | Learner experience | Governance and design boundary |
|---|---|---|
| Understand the starting point | Provide relevant background, goals and, where used, a short self-assessment or diagnostic. | The purpose is clear; the learner can correct the profile. Early inferences are revisable and must not become a barrier to entry by default. Exact diagnostic design is open. |
| Establish the destination | Understand the capability, learning objectives, practice and completion expectations. | Each programme should connect objectives to practice and assessment evidence through a capability map. Programme-specific maps remain to be authored. |
| Learn the concept | Engage with approved lesson content and examples; seek explanations from the tutor. | Quintuple's approved curriculum is authoritative. Available media and delivery formats remain open. |
| Check understanding | Answer questions, explain ideas or consider a scenario. | Clearly distinguish low-stakes practice from formal assessment. |
| Adapt support | Receive suggestions for alternative explanations, practice, prerequisite review or faculty escalation. | Guided recommendations stay within the approved programme and remain understandable and revisable. Sequencing and required programme rules do not change autonomously. |
| Apply capability | Use the concepts in practical work relevant to the programme. | The programme defines the activity and evidence. Illustrative scenarios are not approved assessment specifications. |
| Human assessment and completion | Where required, an assigned human assessor reviews the relevant evidence and determines the outcome under programme rules. | Completion and certification require the programme's defined conditions; no certificate is earned through partial progress alone. |

The journey is a repeatable loop: **understand → teach → practise → observe evidence → adapt support → apply → assess through an accountable process**. The amount of support and the concrete steps are determined by the approved programme, not a universal scoring algorithm.

## 6. Common lesson experience

Each programme should use a coherent lesson pattern while selecting examples and activities suited to its subject:

1. **Purpose:** make the intended capability and its relevance clear.
2. **Concept:** present approved content and relevant examples.
3. **Tutor interaction:** let the learner ask questions, request another explanation or explore an appropriate scenario.
4. **Practice:** provide a low-stakes opportunity to apply the concept and receive feedback.
5. **Understanding check:** offer an appropriate way to demonstrate understanding in line with programme rules.
6. **Continue or revisit:** recommend proceeding, review, more practice or support as appropriate.

This is the approved common experience pattern, not a specification that every step is a separate screen, that every interaction must be mandatory, or that a particular score or automated gate is already decided. Programme-specific sequencing, thresholds, accessibility and the treatment of failed checks remain open.

## 7. Tutor-led Learning Sessions and teacher-in-the-loop

### 7.1 Interaction types

| Interaction | Purpose | Human access and learner expectation |
|---|---|---|
| Private tutor support | Learner-led questions, explanations and ordinary practice. | Not automatically sent to faculty. Relevant material may be shared or escalated under an approved process. Organisations do not automatically receive private tutor conversations. |
| Tutor-led Learning Session | Scheduled, structured AI-led questioning and support at defined milestones. | Learner is told beforehand that relevant session evidence will be reviewed by assigned Quintuple faculty. The AI is identified as AI. |
| Formal assessment | Evidence for a defined assessment or certification decision. | Learner is told beforehand when a designated session counts as assessment evidence. An approved, assigned Quintuple assessor reviews it under programme rules. |

A tutor-led session and its later human faculty review are distinct activities. Do not describe an AI conversation as if the learner spoke live to a human teacher. Programme-specific milestones, scheduling, faculty response times and the minimum guaranteed level of human interaction remain to be defined.

### 7.2 Milestone session flow

1. **Before:** the learner receives the purpose, AI identity and notice of faculty review; if formal assessment evidence is intended, this is disclosed before the session.
2. **During:** the tutor probes understanding using approved objectives and questions, follows up on responses and offers appropriate guidance within governed boundaries.
3. **After:** the tutor prepares a faculty review brief with the topics, relevant learner evidence, observed strengths or difficulties, possible next steps and uncertainty.
4. **Human review:** assigned Quintuple faculty examines the brief and supporting session material as needed, challenges or accepts AI observations, and provides or initiates appropriate feedback.
5. **Outcome:** possible learning outcomes include continue under programme rules, practise and revisit, or human follow-up. These are not an automatic formal pass/fail rule.

The brief must distinguish **what the learner actually said or did**, **what the AI inferred**, and **what remains uncertain**. It is a recommendation, not a verdict. Faculty must have access to relevant supporting evidence within their assignment and approved privacy boundaries, rather than only an opaque AI score. The exact evidence format and access workflow remain open.

### 7.3 Human review responsibilities

| Responsibility | AI tutor | Assigned Quintuple faculty / assessor |
|---|---|---|
| Structured questions and personalised follow-up | Performs within approved curriculum and session boundaries. | Quintuple defines or approves teaching approach; faculty may intervene. |
| Summarise evidence and recommend practice | Assists, clearly separating evidence, inference and uncertainty. | Reviews, challenges, confirms or changes recommendations. |
| Human judgment on reviewed learning | Does not claim human judgment. | Assigned faculty applies judgment; human follow-up where needed. |
| Formal capstone/viva assessment | May assist only under an approved assessment process. | A separately approved and assigned assessor is accountable. |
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

Do not collapse these into one unexplained AI-generated mastery score. AI may suggest practice or help interpret evidence, but formal requirements remain explicit. The data model, metrics, retention and any numerical thresholds remain open.

## 10. Learning privacy and data boundaries

- B2C and B2B identities and records remain separate; a sponsor cannot see personal B2C learning or another organisation's records.
- Sponsors receive the approved enrolment, progress, completion and assessment-outcome reporting described in the authorization architecture, not private tutor conversations, raw answers or private faculty notes by default.
- Private tutor support is distinct from a session disclosed as subject to faculty review. Faculty access is limited to assigned work and the relevant evidence; escalation and sharing require defined processes.
- Learners should understand the purpose of profile information and session review. Privacy notices, legal basis, retention, correction and deletion rules require separate policy and appropriate legal review.
- AI observations about a learner are revisable, must not be represented as a diagnosis, and should not be shared with an organisation by default.

## 11. Governance and quality of the experience

The tutor is a governed learning companion: explain, guide, question and support practice within approved programme material; acknowledge uncertainty and escalate when appropriate. It must not invent or change programme requirements, reveal protected assessment answers, expose another learner's data, grant authority or independently issue certificates. Approved corpus boundaries, session-evidence controls, evaluation and monitoring require detailed future architecture; this document does not claim these controls already operate.

The learner must know when they are interacting with AI and when a session will be reviewed or used as formal evidence. Faculty must be able to challenge AI summaries and access relevant source evidence. Programme outcomes and the learner's experience should be understandable even when AI assistance is used.

Future validation should examine learner understanding and practical capability, tutor grounding and review-brief quality, escalation appropriateness, faculty review time and capacity, and the accuracy of assessment evidence. Measures, methods and acceptance thresholds are open. Do not equate AI usage or content completion with learning effectiveness.

## 12. Existing evidence, open decisions and next architecture work

The repository audits report existing frontend learning routes, tutor retrieval/generation, progress, assessment, escalation and certificate-related code. These are as-is source findings, not a guarantee of end-to-end operation or conformity to this target. A future gap assessment should compare the approved experience to actual code and local behaviour before deciding what to reuse, adapt or replace.

| Decision or dependency | Status |
|---|---|
| Milestone frequency, timing, schedule, review turnaround and faculty capacity | Open; define per programme and validate economics. |
| Initial learner profile and diagnostic | Direction approved; questions, consent/notice and treatment of results remain open. |
| Lesson formats, voice, media and interaction design | Open; no required modality is selected here. |
| Programme objectives, exercises, progression and thresholds | Open; define separately for AI Governance and FDE. |
| Assessment-design details, certified-assessor process, appeals and certificate authority | Open; define in assessment and programme work. |
| AI tutor prompt, memory, corpus, evidence brief, safeguards and evaluation | Open; define in Tutor and corpus architectures and reconcile legacy decisions. |
| Record retention, support/session access and legal terms | Open; policy and appropriate legal review required. |
| Phasing and minimal coherent first release | Open; agree after defining target and reviewing existing MVP. |
| Local development prerequisites, database/migration state and tests | Deferred until vault preparation is complete and separate local work is authorised. |
| Supersession of legacy lesson, tutor and corpus documents | Intended but not executed; map each replacement and follow the applicable controlled process. |

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records Founder-approved learning journey, defined programme order, active AI companion, teacher-in-the-loop milestone sessions, assessment boundaries and open decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking the architecture; open decisions remain open. |
