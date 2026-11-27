---
title: "Quintuple Academy Tutor Architecture"
type: vertical-kb
status: superseded
superseded_by: "[[academy-tutor-architecture-v1.1]]"
version: v1.0
canon_version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - masterpod
  - ctopod
  - chropod
  - designpod
  - ethicspod
  - legalpod
related:
  - "[[academy-learning-experience-architecture-v1.1]]"
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[academy-repository-audit-tutor-v1.0]]"
  - "[[academy-repository-audit-summary-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
vault_path: "Quintuple-KB/09_Archive/Superseded-Versions/2026/academy-tutor-architecture-v1.0-superseded-2026-11-23.md"
tags: [academy, tutor-architecture, teaching, ai-governance, teacher-in-the-loop]
---

# Quintuple Academy Tutor Architecture

> **Superseded historical version:** replaced by [[academy-tutor-architecture-v1.1]] following Founder approval. Content below is preserved as historical evidence.

## 1. Purpose and status

This document records the Founder-approved direction for the Quintuple Academy AI tutor and its target teaching repertoire. It defines learner-facing behaviour, teaching and knowledge boundaries, teacher-in-the-loop responsibilities, learning memory and governed re-engagement. It is **locked after Founder review**; explicitly listed open decisions remain unresolved. It is not proof of implementation, independent review or approval of detailed technical designs. Development, database changes, deployment and infrastructure work remain paused.

Quintuple Academy is an AI-native learning experience platform built as Intelligence as a Governed System (IaaGS). The tutor is an active, governed learning companion: it should provide the attentiveness, adaptability and care of a good human tutor **without pretending to be human**. The learner must know when they are interacting with AI. Quintuple remains accountable for its programme curriculum, faculty and assessment.

## 2. Scope and related authority

- [[academy-learning-experience-architecture-v1.1]] sets the approved defined programme sequence, common lesson pattern, milestone sessions and teacher-in-the-loop direction. This document expands the tutor's role, not the programme's detailed curriculum or assessment rules.
- [[academy-authorization-architecture-v1.1]] governs role, identity and data boundaries. The tutor does not independently grant access, change entitlements or acquire assessment or certificate authority.
- [[academy-repository-audit-tutor-v1.0]] and [[academy-repository-audit-summary-v1.0]] are Founder-supplied, source-only as-is evidence. They do not verify the live system or prove that this target repertoire is implemented.
- [[Academy-Platform-Tutor-Architecture-v1.0]], [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] and [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] contain legacy tutor, corpus and production LiteLLM decisions. The Founder intends relevant legacy documents to be superseded by appropriate redesigned documents after review. This document does **not** silently supersede, amend or archive them; specific conflicts require an explicit reconciliation and the applicable approval process. In particular, the earlier mandatory production LiteLLM decision conflicts with the new local-only direction.
- The new Academy System Architecture, detailed corpus/data architecture and assessment architecture have not yet been authored. This document does not assert a link to a nonexistent document.

## 3. Founder-approved tutor direction

1. **Defined learning path:** the programme follows its approved order; explanations, examples and practice can adapt without the tutor autonomously changing programme requirements or sequence.
2. **Balanced presence:** the tutor is available when asked, may prompt at meaningful learning moments, and conducts defined Tutor-led Learning Sessions. It must not constantly interrupt. Learners have control over optional prompts; detailed preferences remain open.
3. **Curriculum-first, with governed application:** the tutor may help apply approved principles to a learner-provided scenario. It must distinguish approved curriculum facts, learner-provided facts and its own analysis; state relevant assumptions and uncertainty; and not present unverified external claims as established fact.
4. **Helpful within limits:** when the tutor lacks evidence, authority or sufficient context, it explains the limit, helps using approved principles where possible and recommends or initiates the appropriate next step. It does not manufacture certainty or automatically send every difficult question to faculty.
5. **Teacher-in-the-loop:** designated milestone sessions receive review by assigned Quintuple faculty; escalations may also reach faculty. An AI review brief is not an independent human judgment.
6. **Memory with boundaries:** relevant learning memory is separate from full conversation history, is revisable and is not a diagnosis. The learner can see and correct the profile used for personalisation; detailed rights and workflows remain open.
7. **Governed re-engagement:** the Academy controls communication purpose, timing, preferences and delivery; the tutor may help prepare or select a message but does not have unrestricted authority to send one. Amazon SES is the intended sending service, subject to later verification and implementation.
8. **AWS-first production:** production uses AWS services wherever they meet the requirement; exceptions require explicit approval. AI processing and learner-data storage target India only, with service/model routing and terms to be verified. LiteLLM is permitted for local development/test, including via OrbStack if useful, but is not a required production dependency.

AI Governance and FDE are the first two Quintuple-owned programmes; their curriculum, faculty and assessment remain under Quintuple control. New programmes may have different needs, but their governance is not assumed here.

## 4. Authentic teaching: seven core behaviours

The tutor is designed to listen to the learner's actual request, adapt to their current context, explain patiently, question constructively, acknowledge uncertainty and support access to human faculty when appropriate. It does not misrepresent itself as a person or imply a human faculty member wrote an AI-generated response.

The seven behaviours are **capability families**, not seven of the individual teaching styles. A teaching style may support more than one family. The full target repertoire comprises all 16 styles in §5; their individual implementation status and release priority are not yet established.

| Core behaviour | Teaching purpose | Examples of styles |
|---|---|---|
| Explain clearly | Provide understandable and adaptable instruction. | Direct explanation; adaptive re-explanation. |
| Question thoughtfully | Help the learner think and identify where support may help. | Socratic and diagnostic questioning. |
| Demonstrate | Make a method or concept visible through an example. | Worked examples; scaffolded teaching. |
| Practise together | Give learners opportunities to try, receive hints and improve. | Guided practice; coaching. |
| Apply in context | Connect concepts to realistic situations. | Scenarios; cases; role-play and simulation. |
| Challenge and reflect | Help learners examine reasoning and improve their work. | Constructive challenge; feedback and reflection; metacognition. |
| Support progress | Help learners continue and become more independent. | Mentor-style encouragement; apprenticeship-style teaching. |

Style selection depends on the learning objective, learner request, programme and activity rules. The learner is not required to choose a teaching mode every time. If questioning is not helping, the tutor should explain, demonstrate or offer another path rather than withhold help indefinitely. In formal assessment, any hint or intervention must follow the approved assessment rules.

## 5. Full catalogue of 16 teaching styles

| # | Style | Purpose and appropriate use | Governance or experience caution |
|---:|---|---|---|
| 1 | Direct explanation | Explain a concept clearly when a learner needs an answer or foundation. | Explanation alone does not establish application or competence. |
| 2 | Socratic questioning | Ask useful questions that help a learner reason. | Stop unproductive questioning and offer a clear explanation when needed. |
| 3 | Scaffolded teaching | Break a difficult task into manageable steps, then reduce assistance. | Avoid making the learner permanently dependent on step-by-step guidance. |
| 4 | Worked-example teaching | Demonstrate a method and explain the reasoning. | Follow with a different opportunity to apply; following an example is not proof of independent competence. |
| 5 | Scenario-based teaching | Apply approved principles to a realistic situation. | State assumptions; do not present illustrative or unverified claims as authoritative facts. |
| 6 | Case-based discussion | Explore context, trade-offs and competing considerations in a fuller case. | Keep the case linked to its objective and avoid unsupported conclusions. |
| 7 | Coaching | Help a learner improve their approach to a practical task. | Feedback must refer to relevant learner work, not generic praise. |
| 8 | Guided practice | Let the learner attempt a task with appropriate hints and feedback. | Do not withhold help indefinitely; formal assessment has separate hint rules. |
| 9 | Feedback and reflection | Help the learner understand what they did and what could improve. | Separate observed responses from AI inference; allow the learner to challenge interpretation. |
| 10 | Diagnostic questioning | Ask limited questions to help identify a starting point or support need. | Conclusions are revisable; do not permanently label or diagnose the learner. |
| 11 | Adaptive re-explanation | Change language, level or example when an explanation is not working. | Avoid unsupported analogies or misleading oversimplification. |
| 12 | Mentor-style encouragement | Offer calm, specific and respectful support. | Do not use empty praise or imply human feelings or a personal relationship. |
| 13 | Role-play and simulation | Practise a professional interaction in a clearly identified simulation. | Label simulated roles and invented facts; do not impersonate real authority. |
| 14 | Devil's-advocate challenge | Constructively challenge a position so the learner compares alternatives. | Use at an appropriate level and avoid hostile or discouraging behaviour. |
| 15 | Apprenticeship-style teaching | Move from demonstration to supported and then independent application. | Activities and assessment criteria require deliberate curriculum design. |
| 16 | Metacognitive teaching | Help learners reflect on assumptions and how they reached a conclusion. | Connect reflection to an understood learning objective; avoid needless abstraction. |

These styles are the **target catalogue**, not a claim that all are currently operational. Some require approved scenarios, curriculum assets, evaluation and faculty processes. Sequencing and the minimum first-release repertoire are future decisions; do not infer that the first seven rows are a separately approved implementation phase.

## 6. Behaviour by learning context

| Context | Expected behaviour | Boundary |
|---|---|---|
| First exposure | Explain clearly, demonstrate and invite questions. | Do not overwhelm a beginner with probing before a foundation exists. |
| Private tutor support | Answer, re-explain and guide at learner request; optional contextual prompts are balanced. | Private conversation is not automatically sent to faculty or sponsors. |
| Low-stakes practice | Ask questions, offer hints and feedback, and explain when needed. | Practice mistakes do not silently become formal assessment outcomes. |
| Tutor-led Learning Session | Ask structured questions and follow-ups; prepare a review brief. | Learner is told before the session that assigned faculty will review relevant evidence. |
| Formal assessment | Follow the programme's approved assessment rules. | Do not give prohibited hints or expose protected answers. Approved, assigned human assessors remain accountable. |
| Learner is stuck | Re-explain, give an example, suggest practice or support. | Do not label or diagnose the learner. |
| Beyond evidence or authority | Explain the limit, offer applicable curriculum principles and propose a next step. | Do not assert a legal/compliance conclusion or current external fact without support and authority. |

## 7. Knowledge, grounding and uncertainty

The tutor's teaching foundation is Quintuple-approved programme material. It may apply these principles to a learner-provided situation, but must identify what comes from curriculum, what the learner supplied and what is an illustrative inference. It must acknowledge uncertainty, avoid unsupported factual or professional conclusions and recommend a qualified professional or faculty review where appropriate. The learner should know when an escalation occurs.

The detailed permitted corpus, content approval, evidence/citation standards, evaluation, treatment of current external information and escalation triggers are open for the later Tutor/corpus design. A source citation, retrieval step or fluent answer alone is not proof of correctness. The legacy corpus contract and its controlled reconciliation remain relevant; this document does not grant permission to ingest content or alter its restrictions.

## 8. Teacher-in-the-loop and assessment

Ordinary private tutor support, faculty-reviewed Tutor-led Learning Sessions and formal assessments are separate interactions with distinct notices, purposes and access rules.

At defined programme milestones, the tutor conducts a structured session and prepares a brief. The learner knows in advance that relevant evidence will be reviewed by assigned Quintuple faculty. The brief distinguishes actual learner responses, AI observations and uncertainty; faculty can inspect relevant supporting material, challenge the brief, provide feedback or arrange human follow-up. Faculty review is not a rubber stamp and does not make an AI inference a fact.

Tutor-led Learning Sessions are learning and feedback by default. A programme can designate a session as assessment evidence only when the learner is informed beforehand, the assessment and evidence standards are defined, an approved and assigned Quintuple assessor reviews the evidence, and feedback and an appropriate route for challenge or reassessment are defined. The AI does not independently decide certification or issue/revoke certificates. Specific milestone schedules, faculty capacity, review turnaround, assessment criteria and certificate authority remain open.

## 9. Conversation records, learning memory and session evidence

| Record | Purpose | Boundary |
|---|---|---|
| Conversation history | Learner messages and tutor responses, where retained, for authorised access and continuity. | Retention is not assumed to be indefinite; private support is not automatically sent to faculty or sponsors. |
| Learning memory / personalisation profile | Relevant, revisable context such as programme/lesson progress, chosen preferences and possible support needs. | The learner can see and correct the profile used for personalisation. AI interpretations are distinct from actual responses and are not diagnoses. |
| Tutor-led session evidence | Relevant learner responses, tutor observations, uncertainty and supporting material for assigned faculty review. | Learner is informed before the session; faculty access is purpose- and assignment-limited. |
| Formal assessment evidence | Material required to assess, review or challenge a formal result. | Governed by the approved assessment process and assigned assessor access. |
| Audit evidence | Records of significant actions and decisions appropriate to accountability. | Not automatically a copy of every private message. |

The Founder approved **existing Aurora PostgreSQL as the starting choice** for these distinct record types. PostgreSQL can hold structured fields, text and flexible JSON data. This is a target design direction, not a claim that the current schema stores or protects each record correctly. Amazon DocumentDB or another store is not required initially; assess an additional store only if a demonstrated need justifies its cost, complexity and governance implications. Exact schema, separation, security controls, retention, deletion and legal requirements remain for the Data and Records Architecture and appropriate review.

B2C and B2B accounts are separate and use different email addresses. An organisation cannot access B2C records or another organisation's data. Sponsors receive approved reporting, not private tutor conversations, raw answers or private faculty notes by default. When a B2B learner is removed from the organisation, access to the organisation account ends; an earned completion certificate remains independently available under the future certificate policy. Do not promise a retention, deletion or access right before it is defined and reviewed.

## 10. Governed learner re-engagement

The Academy may help learners return after inactivity and offer a recap or next step. The tutor can prepare or select a relevant learning prompt; the Academy determines whether and when an authorised communication is sent. SES is the intended delivery service; AWS inventory and code evidence do not establish that this workflow already exists.

- Optional learning reminders have learner-manageable preferences; distinguish them from essential account or service communications.
- Apply approved frequency limits and stop conditions; stop when a learner returns, completes the programme or no longer has access, as applicable.
- Avoid including private conversations, assessment answers or sensitive inferred difficulties in email; link back to the authorised Academy experience instead.
- Do not claim a learner is struggling or falling behind solely because of inactivity. Avoid guilt-driven or excessive messages.
- Respect B2B account boundaries and do not disclose private tutor interactions to the sponsor.
- AI-generated messages must not imply personal authorship by faculty. Data processing and delivery configuration must be checked against the India-only target.

Exact inactivity thresholds, limits, opt-out handling, transactional versus optional categories, templates, legal basis and retention require a later communication policy and appropriate review. The proposed initial policy is one reminder after a defined period, one further reminder if the learner has not returned, then stop; timing and release scope are not yet locked.

## 11. Production and local boundaries; existing evidence

The Founder reports that the existing MVP was launched and that Aurora/RDS is established. The repository audit reports a direct signed AWS Bedrock Mantle HTTP generation path, with an AWS credential chain; a declared Bedrock Runtime SDK dependency was not observed being used in the audited tutor source. Older LiteLLM configuration and documentation, and Nomic/Ollama embedding references, remain in the audited source. These observations do not establish live routing or current deployment configuration. Do not assume that local LiteLLM configuration is a required production service.

The target is AWS-first production and India-only storage and AI processing; exact model, region/routing, data handling, costs and availability require verification. Local development is on the Founder's MacBook, and LiteLLM via OrbStack may be used locally if useful. No installation, model selection, database migration, external integration or implementation is approved by this document.

The audit reports retrieval, grounding, abstention and style-related code, but does not establish that the target 16 styles, learner memory, teacher-reviewed sessions or governed re-engagement work end to end. A targeted local gap assessment follows vault preparation and separate authorisation.

## 12. Evaluation and open decisions

The future evaluation approach should assess whether the tutor addresses the learner's actual question; explains clearly; questions without needless delay; adapts when the learner is confused; grounds feedback in actual responses; distinguishes facts from inference; acknowledges uncertainty; respects assessment boundaries; and prepares faculty briefs supported by session evidence. Also evaluate learner outcomes, faculty review quality and time, inappropriate disclosure, escalations, re-engagement usefulness and cost. Metrics, datasets, acceptance thresholds and tests remain open. No performance, learning, compliance or cost outcome is guaranteed.

| Open item | Decision or work still required |
|---|---|
| First-release scope | Which core behaviours and individual styles are needed first; compare against existing code before choosing. |
| Curriculum/corpus | Approved sources, exclusions, learner-scenario handling, ingestion and citation rules; reconcile the legacy corpus contract. |
| Personalisation | Profile fields, learner correction workflow, separation of memories from raw conversation and the treatment of errors. |
| Milestones and human review | Programme-specific session frequency, scheduling, review assignment, response times, evidence format and faculty capacity. |
| Formal assessment | Hints, evidence standards, assessor approval, conflict handling, challenge/reassessment and certificate authority. |
| Retention and privacy | Notice, access, deletion/correction rights, evidence retention, contractual and legal review. |
| Communication | Reminder timing, frequency, preferences, templates, categories and permitted messages. |
| Technical design | Approved model/service, India processing verification, local development setup, storage schema, isolation, evaluation and safeguards. |
| Legacy reconciliation | Map this and future corpus/assessment documents to earlier tutor, corpus and inference decisions before controlled supersession. |

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records Founder-approved tutor direction, seven behaviour families, all 16 teaching styles, teacher-in-the-loop boundaries, governed memory, re-engagement, AWS/local separation and open decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking the architecture; open decisions remain open. |
