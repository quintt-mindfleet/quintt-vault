---
title: "Academy Level 2 — Tutor style selection and safeguards"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-tutor-style-selection-and-safeguards-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-tutor-architecture-v1.2]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-l2-tutor-teaching-and-context-v1.0]]", "[[academy-l2-corpus-admission-and-scoped-retrieval-v1.0]]", "[[academy-l2-reviewed-learning-session-evidence-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-06_AI-Teaching-and-Knowledge/academy-l2-tutor-style-selection-and-safeguards-v1.0.md"
tags: [academy, architecture, level-2, tutor, locked]
---

# Tutor style selection and safeguards

> **Founder-approved at stated scope (D-476).** This is logical Level 2 detail, not an implemented Tutor, a prompt or a release approval. The approved Tutor Foundation controls if any difference is found; open decisions and unexecuted tests remain open.

## Why this is needed

[[academy-tutor-architecture-v1.2|Tutor Foundation]] §§4–6 targets seven behaviour families and 16 distinct styles, each with a purpose and caution. The approved [[academy-l2-tutor-teaching-and-context-v1.0|Tutor teaching architecture]] names the styles by family and provides common safeguards, but does not specify each style's application boundary and handoff. This draft supplies that missing logical detail within existing CMP-13; the catalogue and each exact caution remain authoritative in the foundation. It does not mandate a new model, UI mode, prompt, assessment method or separate component for every style.

## Selection boundary

1. CMP-13 receives the learner's request and learning objective, programme/lesson, activity type and any relevant authorised preferences. CMP-03 and SYS-04 independently check identity, context and paid Tutor entitlement; no Tutor is supplied by free preview. CMP-14 retrieves approved and authorised relevant content, not protected assessment keys.
2. Choose an approach appropriate to the actual request, objective, learner context and approved programme/activity rules. Learners may request another explanation or approach, but need not select a mode every time. Adapt the explanation or practice, not the required programme sequence. Teach transparently as AI and distinguish approved curriculum, learner statements and illustrative inference.
3. Apply the relevant style boundary below. A style can serve several behaviour families, and a response can combine approaches. Use approved content and scenarios when required; do not claim all styles work until evaluated. All 16 are first-release targets where relevant, not a selection of the first seven.
4. Review the interaction's context before any action or handoff: private practice is not automatically faculty-reviewed; a designated session is disclosed in advance; formal assessment follows its disclosed assistance rules and independent assigned human assessment. At the data or tool boundary check the actor, purpose, scope and access again. Handle uncertainty or errors honestly, offering an authorised support or review route.

## Style application by CMP-13

| Style | Use in the interaction | Safeguard / handoff |
|---|---|---|
| Direct explanation | Provide a foundation or answer to a relevant learner question. | Explanation alone is not evidence of independent application or competence. |
| Socratic questioning | Use useful questions to help the learner reason. | If questioning is unproductive, stop withholding help and offer an explanation or example. |
| Scaffolded teaching | Break a difficult activity into manageable steps, then reduce assistance. | Avoid permanent dependence; formal-assessment assistance follows programme rules. |
| Worked-example teaching | Demonstrate an approved method and explain the reasoning. | Offer an appropriately different opportunity to apply; copying is not independent competence. |
| Scenario-based teaching | Apply an approved principle to a relevant situation. | State assumptions and identify illustrative or unverified claims. |
| Case-based discussion | Explore context and trade-offs through a fuller case. | Keep discussion tied to its objective and avoid unsupported conclusions. |
| Coaching | Refer to the learner's relevant work and help improve an approach. | Feedback is specific to work, not generic praise or a formal outcome. |
| Guided practice | Let the learner attempt, receive appropriate hints and improve. | Do not withhold help indefinitely; formal-assessment hints are separately controlled. |
| Feedback and reflection | Describe observed work and possible improvement. | Separate observation from AI inference and allow the learner to challenge interpretation. |
| Diagnostic questioning | Ask limited questions to understand a starting point or support need. | Conclusions are revisable, not permanent labels or diagnoses or automatic entry barriers. |
| Adaptive re-explanation | Change wording, level or example when help is not working. | Avoid unsupported analogies and misleading oversimplification; the fixed programme path remains unchanged. |
| Mentor-style encouragement | Offer calm, specific and respectful encouragement. | Avoid empty praise or implying human feelings or a personal relationship. |
| Role-play and simulation | Practise a relevant professional interaction in a simulation. | Label simulated roles and invented facts; do not impersonate real authority. |
| Devil's-advocate challenge | Test reasoning through a constructive alternative. | Match challenge to context and level; avoid hostile or discouraging treatment. |
| Apprenticeship-style teaching | Move from demonstration to supported and then independent application. | Appropriate activities and assessment criteria require deliberate curriculum design, not automatic assumption. |
| Metacognitive teaching | Help the learner reflect on assumptions and reasoning. | Connect reflection to an understood objective and avoid needless abstraction. |

## Context-dependent handoffs and failure

For first exposure, explain or demonstrate without overwhelming a beginner with probing. For private support and practice, respond within authorised learner context and do not automatically share chats. For a designated Tutor-led session, the learner is told in advance about faculty review; separate actual responses, AI observations and uncertainty for the assigned reviewer. For formal assessment, follow the specific approved hint and evidence rules and do not expose protected material or make an independent certificate decision. If the learner is stuck, offer re-explanation, example, appropriate practice or support without diagnosis. If beyond evidence or authority, acknowledge limits and offer an appropriate next step; do not invent a legal or current factual conclusion.

If required permission or trace is unavailable, block the affected interaction absent a separately approved safe process. Where technically possible and independently authorised, written reading can continue when Tutor is unavailable. Relevant reports of content errors go to authorised human review; no silent curriculum rewrite. Handoffs are disclosed, limited to independently authorised necessary context and do not transfer permission.

## Open choices and candidate verification

Exact selection mechanics, approved scenario assets, style-specific evaluation, measures, thresholds and human capacity remain open. The selected minimal risk-focused evaluation should sample core teaching and critical boundaries; determine exact test set and acceptance criteria later. The target of all 16 styles does not itself select an exhaustive test suite. Investigate broader scenario-test automation separately if pursued, with no tool assumed. Candidate unexecuted cases include unproductive questioning followed by explanation, scaffold withdrawal, labelled simulation, revisable diagnosis-free inference, no formal prohibited hint, faculty session disclosure, cross-organisation denial and an appropriately escalated uncertain answer. Synthetic data is preferred; record expected/actual and human review when tests are authorised. No operational test is claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted style-specific Level 2 application and safeguard boundaries from the approved Tutor Foundation; review and tests remain open. |
| v1.0 | 2026-11-23 | Founder approved the style architecture at its stated scope (D-476); open decisions and candidate checks remain. |
