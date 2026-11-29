---
title: "Academy Level 2 — Tutor teaching and learner context"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-tutor-teaching-and-context-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-tutor-architecture-v1.2]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-sys-06-ai-teaching-knowledge-architecture-v1.0]]", "[[academy-sys-07-assessment-faculty-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-06_AI-Teaching-and-Knowledge/academy-l2-tutor-teaching-and-context-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Tutor teaching and learner context

> **Founder-approved at stated scope (D-473).** This adds logical detail to approved sources without amending or superseding them. It creates no component, permission, implementation, schema or release approval. If a conflict is found, the approved foundation controls pending a documented decision.

## Why this Level 2 detail is needed

The approved [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 architecture]] assigns Tutor interaction and retrieval to CMP-13 and CMP-14 but does not articulate the full teaching repertoire or context-dependent handoffs. This draft derives the logical behaviour below from [[academy-tutor-architecture-v1.2|Tutor Foundation]] §§3–12, [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] §§1–4 and [[academy-learning-experience-architecture-v1.2|Learning Experience]] §§5–10. It is not a new persona, prompt, model selection or approval of new learning material.

## Interaction boundary and flow

1. **Request and eligibility:** CMP-13 receives the learner's request and programme/activity context. SYS-01 and SYS-04 independently determine current identity, access, consent where applicable and paid Tutor entitlement. The free two-lesson preview does not include the teaching Tutor. Do not treat purchase, identity or persona status alone as permission.
2. **Source selection:** CMP-14 retrieves only approved and independently authorised material for the programme, learner, purpose and activity. Approved Academy material is primary; permitted general knowledge may explain but is not presented as Academy policy. Unpublished plans, unrelated organisation records, internal unrestricted vault material, formal keys and assessor guidance are not ordinary Tutor context. Check access independently at the source, not through labels alone.
3. **Teach within context:** CMP-13 selects an appropriate teaching approach from the programme objective, learner request and activity rules. It listens, explains uncertainty and identifies itself as AI. A learner may ask for a different approach; if questioning is unhelpful, explain or demonstrate instead of indefinitely withholding help. Neither adaptation nor optional reminders may redesign the required programme order.
4. **Distinguish activities:** Private support and low-stakes practice are not formal assessment. A Tutor-led Learning Session intended for faculty review is disclosed beforehand; share relevant evidence only with independently authorised assigned faculty. Formal assessment obeys its own hint and evidence rules and an authorised human makes the decision. SYS-07 owns assessment and certification decisions, not CMP-13.
5. **Context and records:** CMP-13 may use relevant authorised and revisable preferences; the learner can inspect, correct or remove them and stop optional personalisation. Full conversations are not a default memory or automatic handoff. Progress, assessment evidence and audit are separate purposes and records. Sponsors get authorised status/outcomes, not raw chats or answers by default. Sensitive circumstances are not automatically made durable.
6. **Error and recovery:** flag possible content errors for authorised human review without rewriting approved lessons. On missing permission or required trace control, block the affected interaction and offer an honest appropriate route. When Lumi is unavailable, authorised written reading can remain available where technically possible. Actual denied persona requests remain denied and route via Nex to Founder; a later request-specific approval needs fresh independent checks before execution.

## Teaching capability design

The target comprises all seven capability families and all 16 styles where relevant, not seven styles or a newly selected launch subset. CMP-13 chooses the approach appropriate to the learner and activity; content and proportionate evaluation must support it. The following is an implementation-neutral grouping, not an exclusive assignment:

| Family | Examples from approved catalogue | Boundary |
|---|---|---|
| Explain clearly | Direct explanation; adaptive re-explanation | Avoid misleading simplification; explanation alone is not proof of competence. |
| Question thoughtfully | Socratic; diagnostic questioning | Questions are limited and conclusions revisable, not a diagnosis or permanent label. |
| Demonstrate | Worked examples; scaffolded teaching | Following an example does not prove independent competence; gradually reduce assistance. |
| Practise together | Guided practice; coaching | Feedback refers to relevant work; formal-assessment hints are separately controlled. |
| Apply in context | Scenario-based teaching; case discussion; role-play and simulation | State assumptions, mark invented facts and simulated roles, and do not impersonate authority. |
| Challenge and reflect | Devil's-advocate challenge; feedback and reflection; metacognitive teaching | Be constructive; distinguish observed responses from inference and allow challenge. |
| Support progress | Mentor-style encouragement; apprenticeship-style teaching | Respect learner control; do not imply human feelings or a personal relationship. |

Some styles serve multiple families. A full style catalogue and cautions remain in the approved Tutor Foundation; this draft does not replace it.

## Dependencies, open choices and candidate checks

SYS-05 provides approved content and learning context; SYS-01/04 provide independently enforced identity and eligibility; SYS-07 controls assessment; SYS-08 handles appropriate support and governance review; SYS-09 provides minimised trace and pause/recovery; SYS-11 provides controlled interfaces. These are logical dependencies, not service deployment or inherited permissions. Retention, lawful basis, exact memory fields, human review capacity, provider/model choice and evaluation thresholds remain open. The Founder kill switch and independently authorised pause apply; only Founder approves restart after a kill-switch pause.

Proposed, **unexecuted** checks: all 16 styles and seven families in relevant scenarios; learner changes approach; no unsupported factual certainty; no protected assessment retrieval or cross-organisation leak; no undisclosed faculty/sponsor chat transfer; memory inspection/removal without erasing separate authorised records; denials retained and routed; reading continuity during Tutor outage; affected interaction blocked if permission or trace fails; and human assessment decision. Use synthetic data unless separately authorised and record expected, actual and human review when tests are later run.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted missing Level 2 logical detail from the named foundations; open decisions and checks remain unapproved and unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
