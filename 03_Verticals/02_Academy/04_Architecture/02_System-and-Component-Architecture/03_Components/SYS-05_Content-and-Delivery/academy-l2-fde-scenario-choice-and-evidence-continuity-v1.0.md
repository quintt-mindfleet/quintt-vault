---
title: "Academy Level 2 — FDE scenario choice and evidence continuity"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-fde-scenario-choice-and-evidence-continuity-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-learning-experience-architecture-v1.2]]", "[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-l2-learner-onboarding-and-milestones-v1.0]]", "[[academy-l2-formal-assessment-and-certification-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-fde-scenario-choice-and-evidence-continuity-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# FDE scenario choice and evidence continuity

> **Founder-approved at stated scope (D-483).** Source-derived logical handoffs only; scenario packs and assessment standards are not amended, and no execution is authorised.

## Source-derived gap and scope

[[academy-learning-experience-architecture-v1.2|Learning Experience]] §12 intends all approved FDE scenario packs for first release, an industry-based suggested default with free choice, and explanation and evidence preservation for a controlled change. [[academy-l2-learner-onboarding-and-milestones-v1.0|Onboarding and milestones]] captures this as one journey row; it does not connect a selected scenario to approved learning material, subsequent project evidence and a later controlled-change handoff. [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §5 requires the FDE continuing fictional project, ZIP and at least one actual relevant run/test for certification. This draft connects those existing responsibilities without defining new scenario rules or changing approved packs.

## Logical handoffs

| Transition | Responsibility and output | Boundary |
|---|---|---|
| Offer approved choices | CMP-09 identifies the approved scenario packs and applicable programme/version; CMP-26 presents permitted choices and may suggest a default based on industry. | Learner remains free to choose an approved pack; a recommendation is not a mandatory path or a new eligibility criterion. First-release scope does not establish release readiness. |
| Relate choice to learning | CMP-10/26 associates the selected scenario context with the learner's authorised FDE journey; CMP-13 uses only relevant independently authorised context to help within approved lessons. | Defined programme order does not change; scenario choice is not a new assessment standard or permission for unrelated records. B2C and B2B contexts remain separate. |
| Produce and assess evidence | The learner's continuing fictional project and submitted ZIP/evidence are related to the applicable scenario and programme context by SYS-07; access is limited to the learner and separately authorised assigned reviewers. | FDE certification requires reviewable evidence of at least one relevant actual run or test, but that alone does not establish a pass. Initial Professional Review is asynchronous AI-led followed by assigned human assessment; no live demo or hosted Academy coding agent is implied. |
| Proposed controlled change | Present the relevant consequences under the approved process before a controlled change; relate old and new scenario/version context and preserve relevant existing project and assessment evidence. Route unresolved consequences for authorised human decision. | Whether, when and by whom a change can be approved, what can be reused, and effects on project, progress, submissions or assessment remain open. Do not silently discard evidence, reset completion, transfer account records, invent a pass or promise that a change is always available. |
| Missing access or unresolved state | CMP-03 checks actor, account, purpose and entitlement at each protected handoff. If an applicable permission or required trace is unavailable, block the affected interaction absent an approved safe alternative; communicate known status and support options. | A selected pack does not itself grant paid FDE access beyond preview; verified full AG completion and relevant entitlement remain separate gates. Do not claim a successful change or evidence recovery when uncertain. |

## Dependencies and candidate verification

SYS-05 presents approved material; SYS-06 provides scoped Tutor help; SYS-07 protects project evidence and human assessment; SYS-08 routes human support; SYS-09 traces minimised decisions. Candidate checks, **not executed**: industry suggestion overridden by learner choice; only approved packs offered; change consequences shown under an approved process; evidence linked to its original context; no invented reset or pass; cross-account access denied; FDE post-preview gate; affected-only failure when permission or trace is unavailable. Specific change policy, evidence handling, version transition and retention require separate review. No programme, schema, software or infrastructure work is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived scenario selection and evidence-continuity architecture for review. |
| v1.0 | 2026-11-23 | Founder approved at stated scope (D-483); open decisions and unexecuted checks remain. |
