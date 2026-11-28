---
title: "Quintuple Academy Tutor Architecture"
type: vertical-kb
status: locked
version: v1.2
supersedes: "[[academy-tutor-architecture-v1.1-superseded-2026-11-23]]"
canon_version: v1.2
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
  - "[[academy-learning-experience-architecture-v1.2]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-repository-audit-tutor-v1.0]]"
  - "[[academy-repository-audit-summary-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-tutor-architecture-v1.2.md"
tags: [academy, tutor-architecture, teaching, ai-governance, teacher-in-the-loop]
---

# Quintuple Academy Tutor Architecture

## 1. Purpose and status

This Founder-approved v1.1 document records the direction for the Quintuple Academy AI tutor and its target teaching repertoire. It incorporates the [[academy-tutor-architecture-amendment-proposal-v0.1|approved amendment proposal]]; [[academy-tutor-architecture-v1.0-superseded-2026-11-23|v1.0]] is preserved in the vault archive. It defines learner-facing behaviour, teaching and knowledge boundaries, teacher-in-the-loop responsibilities, learning memory and governed re-engagement. It is **locked after Founder review**; explicitly listed open decisions remain unresolved. It is not proof of implementation, independent review or approval of detailed technical designs. Development, database changes, deployment and infrastructure work remain paused.

Quintuple Academy is an AI-native learning experience platform built as Intelligence as a Governed System (IaaGS). The tutor is an active, governed learning companion: it should provide the attentiveness, adaptability and care of a good human tutor **without pretending to be human**. The learner must know when they are interacting with AI. Quintuple remains accountable for its programme curriculum, faculty and assessment.

## 2. Scope and related authority

- [[academy-learning-experience-architecture-v1.2]] sets the approved defined programme sequence, common lesson pattern, milestone sessions and teacher-in-the-loop direction. This document expands the tutor's role, not the programme's detailed curriculum or assessment rules.
- [[academy-authorization-architecture-v1.2]] governs role, identity and data boundaries. The tutor does not independently grant access, change entitlements or acquire assessment or certificate authority.
- [[academy-repository-audit-tutor-v1.0]] and [[academy-repository-audit-summary-v1.0]] are historical source-only as-is evidence and lessons. They do not verify the live system or prove that this target repertoire is implemented. Fresh development and fresh authoring are the selected direction; old implementation documents are not the fresh-build blueprint, and old repositories remain untouched until a separately authorised later decision.
- [[Academy-Platform-Tutor-Architecture-v1.0]], [[academy-corpus-and-persona-knowledge-boundary-v1.1]] and [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] contain legacy tutor, corpus and production LiteLLM decisions. The Founder intends relevant legacy documents to be superseded by appropriate redesigned documents after review. This document does **not** silently supersede, amend or archive them; specific conflicts require an explicit reconciliation and the applicable approval process. In particular, the earlier mandatory production LiteLLM decision conflicts with the new local-only direction.
- [[academy-assessment-and-certification-architecture-v1.2]] governs shared formal-assessment direction and remains under controlled review. The fresh system and detailed corpus/data architectures are not yet authored; this document does not assert a link to a nonexistent document.

## 3. Founder-approved tutor direction

1. **Defined learning path:** the programme follows its approved order; explanations, examples and practice can adapt without the tutor autonomously changing programme requirements or sequence.
2. **Balanced presence:** the tutor is available when asked, may prompt at meaningful learning moments, and conducts defined Tutor-led Learning Sessions. It must not constantly interrupt. Learners can reduce or turn off optional prompts; essential account, programme and assessment notices and required milestone sessions remain. Detailed preferences remain open.
3. **Curriculum-first, with governed application:** the tutor may help apply approved principles to a learner-provided scenario. It must distinguish approved curriculum facts, learner-provided facts and its own analysis; state relevant assumptions and uncertainty; and not present unverified external claims as established fact.
4. **Helpful within limits:** when the tutor lacks evidence, authority or sufficient context, it explains the limit, helps using approved principles where possible and recommends or initiates the appropriate next step. It does not manufacture certainty or automatically send every difficult question to faculty.
5. **Teacher-in-the-loop:** designated milestone sessions receive review by assigned Quintuple faculty; escalations may also reach faculty. An AI review brief is not an independent human judgment.
6. **Memory with boundaries:** save relevant context under governed rules, separate from full conversation history and formal evidence; it is revisable and not a diagnosis. Learners can inspect and request correction or removal of applicable saved learning context. Detailed rights, retention and workflows remain open.
7. **Governed re-engagement:** the Academy controls communication purpose, timing, preferences and delivery; the tutor may help prepare or select a message but does not have unrestricted authority to send one. Amazon SES is the intended sending service, subject to later verification and implementation.
8. **AWS-first production:** production uses AWS services wherever they meet the requirement; exceptions require explicit approval. AI processing and learner-data storage target India, with service/model routing and terms to be verified. An in-principle US/EU processing exception is limited to fictional educational projects, not learner records or review conversations. LiteLLM is permitted for local development/test, including via OrbStack if useful, but is not a required production dependency.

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

The tutor selects an appropriate style based on the learning objective, learner request, programme and activity rules; learners may request a different explanation or approach. The learner is not required to choose a teaching mode every time. If questioning is not helping, the tutor should explain, demonstrate or offer another path rather than withhold help indefinitely. In formal assessment, any hint or intervention must follow the approved assessment rules.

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

The first release targets all 16 styles where relevant to the programme, subject to suitable approved content and proportionate testing. This is not a claim that they are operational or that every style is used in every interaction. Some require approved scenarios, curriculum assets, evaluation and faculty processes. Do not infer that the first seven rows are a separately approved implementation phase.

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

Approved Academy programme content is the primary teaching source. The detailed permitted corpus, content approval, evidence/citation standards, evaluation, treatment of current external information and escalation triggers are open for the later Tutor/corpus design. This does not authorise unrestricted internet access, automatic ingestion or access to protected internal vault material. A source citation, retrieval step or fluent answer alone is not proof of correctness. The legacy corpus contract and its controlled reconciliation remain relevant; this document does not grant permission to ingest content or alter its restrictions.

## 8. Teacher-in-the-loop and assessment

Ordinary private tutor support, faculty-reviewed Tutor-led Learning Sessions and formal assessments are separate interactions with distinct notices, purposes and access rules.

At programme-defined milestones, after reaching the relevant milestone the learner selects an available session window; the AI conducts the structured session and prepares a brief. The learner knows beforehand the purpose, AI identity, relevant faculty review and whether evidence counts formally. AI-led interaction and later human faculty review are distinct; do not imply live human teaching. The brief distinguishes actual learner responses, AI observations and uncertainty; faculty can inspect relevant supporting material, challenge the brief, provide feedback or arrange human follow-up. Faculty review is not a rubber stamp and does not make an AI inference a fact.

Show the learner review status, notify delays where appropriate and provide suitable faculty feedback and next steps. Whether progression waits for faculty review follows disclosed programme/milestone rules, not an assumed universal gate. If interrupted, preserve evidence where possible, inform the learner and provide a fair continuation or rescheduling route under programme rules.

Tutor-led Learning Sessions are learning and feedback by default. A programme can designate a session as assessment evidence only when the learner is informed beforehand, the assessment and evidence standards are defined, an approved and assigned Quintuple assessor reviews the evidence, and feedback and an appropriate route for challenge or reassessment are defined. The AI does not independently decide certification or issue/revoke certificates. Specific milestone schedules, faculty capacity, review turnaround, assessment criteria and certificate authority remain open.

## 9. Conversation records, learning memory and session evidence

| Record | Purpose | Boundary |
|---|---|---|
| Conversation history | Learner messages and tutor responses, where retained, for authorised access and continuity. | Retention is not assumed to be indefinite; private support is not automatically sent to faculty or sponsors. |
| Learning memory / personalisation profile | Relevant, revisable context such as programme/lesson progress, chosen preferences and possible support needs. | Learners can inspect and request correction/removal of applicable saved context. AI interpretations are distinct from actual responses and are not diagnoses. |
| Tutor-led session evidence | Relevant learner responses, tutor observations, uncertainty and supporting material for assigned faculty review. | Learner is informed before the session; faculty access is purpose- and assignment-limited. |
| Formal assessment evidence | Material required to assess, review or challenge a formal result. | Governed by the approved assessment process and assigned assessor access. |
| Audit evidence | Records of significant actions and decisions appropriate to accountability. | Not automatically a copy of every private message. |

A **fresh local PostgreSQL database** is the direction for later separately authorised development. The new production database and cutover are separate decisions; existing Aurora may be assessed but is not assumed to be reused or modified. The distinct record types above require appropriate separation, security, retention, deletion and legal review. An additional store is not required initially; assess one only if a demonstrated need justifies its cost, complexity and governance implications. No database action is authorised here.

B2C and B2B accounts are separate and use different email addresses. An organisation cannot access B2C records or another organisation's data. Sponsors receive approved reporting, not private tutor conversations, raw answers or private faculty notes by default. When a B2B learner is removed from the organisation, access to the organisation account ends; an earned completion certificate remains independently available under the future certificate policy. Do not promise a retention, deletion or access right before it is defined and reviewed.

## 10. Governed learner re-engagement

The Academy may help learners return after inactivity and offer a recap or next step. The tutor can prepare or select a relevant learning prompt; the Academy determines whether and when an authorised communication is sent. SES is the intended delivery service; AWS inventory and code evidence do not establish that this workflow already exists.

- Optional learning reminders have learner-manageable preferences and are limited in number; distinguish them from essential account, programme, assessment or service communications. Normal email goes only to the active account email under authorization v1.1; approved verification and recovery exceptions remain separate.
- Apply approved frequency limits and stop conditions; stop when a learner returns, completes the programme or no longer has access, as applicable.
- Avoid including private conversations, assessment answers or sensitive inferred difficulties in email; link back to the authorised Academy experience instead.
- Do not claim a learner is struggling or falling behind solely because of inactivity. Avoid guilt-driven or excessive messages.
- Respect B2B account boundaries and do not disclose private tutor interactions to the sponsor.
- AI-generated messages must not imply personal authorship by faculty. Data processing and delivery configuration must be checked against the India-only target.

Exact inactivity thresholds, limits, opt-out handling, transactional versus optional categories, templates, legal basis and retention require a later communication policy and appropriate review. The proposed initial policy is one reminder after a defined period, one further reminder if the learner has not returned, then stop; timing and release scope are not yet locked.

## 11. Production and local boundaries; existing evidence

The Founder reports that the existing MVP was launched and that Aurora/RDS is established. The repository audit reports a direct signed AWS Bedrock Mantle HTTP generation path, with an AWS credential chain; a declared Bedrock Runtime SDK dependency was not observed being used in the audited tutor source. Older LiteLLM configuration and documentation, and Nomic/Ollama embedding references, remain in the audited source. These observations do not establish live routing or current deployment configuration. Do not assume that local LiteLLM configuration is a required production service.

The target is AWS-first production and India learner-data storage and AI processing; exact model, region/routing, data handling, costs and availability require verification. The in-principle US/EU exception is limited to fictional educational project processing, not learner records or review conversations. Local development is on the Founder's MacBook, and LiteLLM via OrbStack may be used locally if useful. No installation, model selection, database migration, external integration or implementation is approved by this document.

The historical audit reports retrieval, grounding, abstention and style-related code, but does not establish that the target 16 styles, learner memory, teacher-reviewed sessions or governed re-engagement work end to end. Fresh authoring defines the build; any local development or verification follows completed requirements and separate authorisation.

## 12. Evaluation, first release and open decisions

The Founder selected a **minimalistic, deliberately selected tutor test set**, rather than a full scenario suite, sampling core teaching and critical boundaries including uncertainty, private-data isolation and formal assessment limits. Define exact tests, acceptance criteria, evidence and responsibility before release. If full scenario-based testing is pursued, investigate automation analogous to frontend automation; no tool is selected. Minimal tests are not comprehensive coverage, proof of safety or compliance, or a waiver of privacy, security, assessment or other release gates. Synthetic tests do not establish real-learner outcomes.

First release targets B2C and B2B, AG/FDE and applicable FQP access. The first two lessons of each AG and FDE programme are free in text and prepared English audio after email verification, without AI tutor. Paid tutor access follows programme entitlements. Audio rights, provider review, production and listening, programme eligibility and operational release gates remain separate.

| Open item | Work still required |
|---|---|
| Teaching styles and quality | Target all 16 where relevant; define approved assets, practical minimal test cases, pass criteria and evidence. No performance or learning outcome is guaranteed. |
| Curriculum and corpus | Define approved sources, exclusions, learner-scenario handling, ingestion and citations; review relevant legacy constraints. The internal vault is not automatically a learner/tutor corpus. |
| Personalisation | Complete onboarding requirements after wider authoring; define information and purposes, profile fields, correction workflow, privacy and separation from raw conversation. |
| Milestones and human review | Confirm programme-specific milestones, available windows, progression, interruptions, review assignment, response times, evidence format and faculty capacity. |
| Formal assessment | Define authorised hints, evidence standards, assessor approval, conflict handling, challenge, reassessment and certificate authority under approved programme rules. Approved AG FQP sources require verified full AG completion including formal requirements before study; certificate issuance may follow verified completion. Verification arrangements remain open. |
| Retention and privacy | Define notice, lawful basis, access, correction/removal requests, evidence retention and contractual/legal review. |
| Communication | Define limited reminder timing, count, preferences, templates, stop conditions, categories and permitted messages. |
| Providers and audio | Verify AI/audio provider identity, terms, rights, actual data flow and processing; Edge-TTS.com operator, licence, terms and processing remain unverified. Audio production and listening review are separate. |
| Technical and operational design | Decide production database and cutover separately; specify local setup, storage schema, isolation, safeguards, backup/recovery, security and evidence under separate authorisation. |
| Legacy reconciliation | Review relevant earlier tutor, corpus and inference constraints; no automatic reuse or blanket supersession. |

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records Founder-approved tutor direction, seven behaviour families, all 16 teaching styles, teacher-in-the-loop boundaries, governed memory, re-engagement, AWS/local separation and open decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking the architecture; open decisions remain open. |
| v1.1 | 2026-11-23 | Founder approved controlled amendment: target all 16 styles where relevant, clarify grounding, prompt control, memory, human oversight, minimalistic risk-focused testing and fresh-local PostgreSQL direction. Production database, provider and implementation details remain open. |
| v1.2 | 2026-11-23 | Incorporated Founder-approved historical-status corrections for existing seat-credit and AG FQP decisions; substantive rules and open implementation preserved. |
