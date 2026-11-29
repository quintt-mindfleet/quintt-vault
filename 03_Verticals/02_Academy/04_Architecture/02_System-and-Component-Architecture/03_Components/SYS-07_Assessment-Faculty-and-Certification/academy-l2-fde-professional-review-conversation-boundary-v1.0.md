---
title: "Academy Level 2 — FDE Professional Review conversation boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-fde-professional-review-conversation-boundary-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[fde-professional-review-ai-conversation-guide-v0.1]]", "[[academy-l2-fde-project-evidence-intake-and-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-fde-professional-review-conversation-boundary-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# FDE Professional Review conversation boundary

> **Founder-approved at stated scope (D-486).** Source-derived logical handoffs only; no implementation, live assessment or release is authorised.

## Source and need

[[academy-assessment-and-certification-architecture-v1.2|Assessment Foundation]] §5 requires asynchronous recorded AI-conducted Professional Review and independent human assessment. [[academy-l2-fde-project-evidence-intake-and-review-v1.0|FDE evidence intake]] connects the review to project evidence but does not detail access and conversational safeguards. The Founder-approved [[fde-professional-review-ai-conversation-guide-v0.1|FDE review guide]] specifies neutral questioning, limitations and the absence of automatic ZIP access. This draft maps that source to CMP-15/13 and independently controlled interfaces; it does not deploy a reviewer or change assessment content.

## Logical flow

| Transition | Responsibility | Boundary |
|---|---|---|
| Establish formal conditions | SYS-07 relates the assigned programme, scenario/version, final applicable standard, permissions, recording/privacy notice, assistance rules, accessibility, interruption and feedback/challenge route. | If required conditions are unavailable or uncertain, do not treat the interaction as approved formal evidence. Final assistance, reference and operational rules remain open; no live human meeting or demo is required for the initial review. |
| Authorise actual material | CMP-03 separately checks the AI actor, learner, purpose and each resource before CMP-15/24 provides permitted review context. | Do not assume the AI can read the ZIP, source, audit report or private Tutor chat. If necessary project content is unavailable, ask the learner to identify relevant material or stop and flag the limitation; never invent a file, result or run. |
| Conduct disclosed conversation | The AI asks clear neutral questions about the actual fictional project and a relevant changed fact; the learner may clarify, correct an answer, express uncertainty or challenge a false premise. | One question at a time with an opportunity to answer; clarification does not supply the answer. Do not coach or decide the result, infer competence from confidence or fluency, or ask for secrets or real personal/employer information. |
| Record and review evidence | CMP-15 maintains relevant disclosed conversation evidence separately from ordinary tutoring; an explicitly assigned approved human assessor reviews the project and relevant underlying record. | AI summaries are advisory and not a substitute for underlying evidence. Sponsors do not receive raw conversation by default. Access, processing location, privacy and retention require separate approval. |
| Interruption, incorrect premise or unavailable control | Preserve available evidence where possible, report uncertainty and route fair correction or follow-up under an authorised process. Required permission or trace failure blocks affected interaction absent an approved alternative. | Do not invent a completed recording, a learner failure, a response deadline or an operational recovery process. No model/provider call or formal review occurs here. |

## Candidate checks

Not executed: no ZIP access by default; review is disclosed and recorded under approved conditions; false premise can be challenged; neutral clarification does not coach; unassigned assessor denied; sponsor cannot obtain raw conversation; interruption deferred without failure; required trace outage blocks affected interaction. Model terms, question-bank validation, safe processing, retention and human capacity remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived programme-specific Level 2 architecture for review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-486); open decisions and unexecuted checks remain. |
