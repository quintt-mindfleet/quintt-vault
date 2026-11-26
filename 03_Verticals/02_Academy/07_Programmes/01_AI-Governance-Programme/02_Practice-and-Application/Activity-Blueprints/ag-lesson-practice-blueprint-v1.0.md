---
title: "AG Lesson Practice Blueprint"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tutor-architecture-v1.0]]"
  - "[[academy-assessment-and-certification-architecture-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[ag-module-application-blueprint-v1.0]]"
  - "[[ag-integrated-application-blueprint-v1.0]]"
  - "[[ag-m03-l01-understanding-ai-risk-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/02_Practice-and-Application/Activity-Blueprints/ag-lesson-practice-blueprint-v1.0.md"
tags: [academy, ai-governance, practice-and-application, activity-blueprint, locked]
---

# AG Lesson Practice Blueprint

**Founder-approved and locked document.** Approval applies to the content and intended scope as written. It does not itself authorise learner release, audio production, infrastructure, real-learner access or resolve explicitly open standards, safeguards, legal checks or operational decisions. Previous draft-status language in historical entries records the earlier state.

## Purpose and placement

Lesson practice is a short, low-stakes opportunity within the **existing approved written lesson** to examine the concept just taught. It is not an additional course, formal assessment or a replacement for the complete learner text. The approved lessons already contain practice; first map and reuse those activities rather than create duplicates or silently edit locked lessons. Any future change to a locked lesson follows controlled review. This blueprint describes how to author compatible interactive and personalised content around the existing activity.

## Activity blueprint

### Activity Definition

Connect the activity to a particular lesson step, concept and capability. Provide the learner with a bounded fictional situation, a clearly worded challenge, the facts they may use, explicit unknowns and a short opportunity to explain or reconsider. Learners need enough information to respond without guessing an unstated fact. The activity can support exploration, identification, comparison or reflection; its actual interaction design remains open. Shortness is an intent, not a fixed time or one-question rule. Each activity's duration and delivery effort need testing.

### Teaching Response Patterns

Prepare several response patterns tied to the concept, not one canonical answer. Patterns may address a sound explanation, a partly developed answer, a claim unsupported by the scenario, a defensible alternative, or uncertainty. Each should describe the observation, teaching intent, possible tutor response or question and boundary. These are not grades or rules for automatically classifying a learner.

### Context Pack

A pack supplies reviewed fictional facts and terminology suitable for the same challenge. It may also identify words to avoid, assumptions that remain unknown, and specialist boundaries. It does not change the objective or imply the learner works in that industry. A general pack must be available if an appropriate reviewed domain is unavailable.

## Illustrative content: distinguish a risk from an event

**Reference:** [[ag-m03-l01-understanding-ai-risk-v1.0]], particularly its practice on a cause, possible event, consequence and unknowns. The material below demonstrates the blueprint; it is not an approved amendment to the locked lesson.

**Activity Definition:** In the fictional college case, a tool suggests the order for staff to review support requests; staff decide what to review. The information supplied to the tool is not specified. Ask: “Describe one possible cause, event and consequence, and identify one fact you would need before concluding it happened.” A possible risk hypothesis is that missing urgency information could lead staff to review an urgent request late. No actual delay or data omission is established.

**Candidate Teaching Response Patterns:**

| Learner response | Tutor's teaching intent | Example of a possible response |
|---|---|---|
| Names cause, event and consequence while marking the unknown. | Deepen causal reasoning. | “How would you investigate whether the urgency information was available?” |
| Says only “the AI might be wrong.” | Scaffold a more useful statement. | “What might be wrong, what could happen next, and who might be affected?” |
| Asserts a student was harmed without evidence. | Separate hypothesis from incident. | “The scenario doesn't tell us an incident occurred. How could you phrase this as a possibility?” |
| Offers a different defensible risk. | Explore rather than force a single answer. | “Explain the link between that condition and its consequence; what remains unknown?” |
| Is unsure how to begin. | Offer support without supplying all reasoning. | “Start with one piece of information the reviewer may need. What if it were missing?” |

These prompts are possible approaches, not mandatory wording. The tutor may follow up, explain, challenge or reframe within the approved architecture.

**Illustrative fictional Context Packs — approved illustrations within this blueprint:**

| Pack | Facts to substitute into the same activity | Constraint |
|---|---|---|
| General | A staff member reviews the order of requests suggested by a tool; input data is unspecified. | Do not infer requester identities or outcomes. |
| Education | A college tool suggests support-request review order; staff decide. | Do not infer grading, admissions, diagnoses or actual student data. |
| Retail distribution | A tool suggests a delivery order; a dispatcher decides which route to send; address freshness is unknown. | Do not claim a delivery was missed or a particular vendor is used. |

The same objective—cause, event, consequence and uncertainty—applies in each context. The scenarios are not mechanically identical; the author must review fit rather than blindly substitute labels.

## Review decisions still needed

- Which approved lesson activities merit additional structured interaction, and which are already sufficient?
- How should lesson text and separately authored activity content reference one another without conflicting versions?
- What evidence shows that a short activity improves understanding, and how much learner/tutor time does it require?
- Which context packs are appropriate and factually reviewed for each concept? No inventory of industries is approved by this draft.

## Common AG formula and boundaries

**AG Activity Personalisation Formula = Activity Definition + Teaching Response Patterns + Context Pack.** These are logical content components, not a database model, frontend specification or implementation contract. One Activity Definition may have several response patterns and several reviewed context packs; a pack may be reused where its fit is explicitly reviewed. The tutor selects a suitable teaching approach in context using the full approved [[academy-tutor-architecture-v1.0]]; patterns are guidance, not a fixed script, an exhaustive answer classifier or a restriction to examples. If a response does not match a pattern, the tutor should reason within approved teaching and safety boundaries, acknowledge uncertainty and not invent facts.

The shared AG objective and guided programme order remain constant across contexts. Context changes examples and application, not the required capability or a learner's path. If no suitable reviewed context exists, use an approved general fictional context; do not invent a person's job, organisation, expertise, legal requirements or industry facts. The illustrative examples are Founder-approved within this blueprint; broader reuse requires a fit review and they are not proof of deployed tutor behaviour. Onboarding and the collection, storage and selection of learner context are deliberately deferred until AG and FDE content and dependent activities are considered together.

Activities in this blueprint are formative: no pass score, progression gate, assessment standard or certification is established. A future formal assessment needs prior disclosure, defined standards, an explicitly assigned Quintuple-approved human assessor and appropriate feedback and challenge/reassessment. Ordinary private tutor support is distinct from faculty-reviewed Tutor-led Learning Sessions. Do not request real personal, student, customer or employer-confidential data; sponsor access to raw answers, private chats and faculty notes is not automatic. Author learner-facing activity material separately from internal guidance and protected future assessment content; file placement alone is not access control.

## Authoring record — logical fields

For each activity, record a stable working identity and version; level and lesson/module links; capability and learning objective; learner-facing facts, task and available material; any ordering or dependencies; the response patterns and their limits; applicable context packs and a general fallback; formative feedback and evidence to revisit; access/classification and source lineage; review/approval status; and unresolved questions. These are content-design fields, not database tables or a final interface. Do not expose internal response-pattern instructions or protected assessment content to the learner by default. Initial versioning and change control must respect locked lessons; expansion cannot silently rewrite them.

## Review and future design

Check instructional accuracy, fit for students and professionals, meaningful feedback, accessibility, sources and rights, privacy, tutor boundaries, review effort and measured learner time. Interaction and gamification opportunities are content inputs for later frontend design, not specified UI, points, streaks or ranking. FDE may need different activity levels or components; its future blueprint must be developed independently and compared with AG before any shared design. No onboarding form, data model, implementation, audio or learner publication is authorised here.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial AG-specific activity blueprint for Founder review; no implementation or assessment decisions. |
| v1.0 | 2026-11-23 | Founder approved the existing document; unresolved operational and release gates remain separate. |
