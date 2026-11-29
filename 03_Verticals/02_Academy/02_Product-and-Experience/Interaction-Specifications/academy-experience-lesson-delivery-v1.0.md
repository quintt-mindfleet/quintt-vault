---
title: "Academy — Lesson, audio and programme access"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-experience-lesson-delivery-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-experience-interaction-batch-v1.0]]", "[[academy-user-experience-and-journeys-v0.3]]", "[[academy-component-spec-content-experience-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-lesson-delivery-v1.0.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Lesson, audio and programme access

> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

**User:** learner accessing a selected authorised lesson. **Sources:** [[academy-component-spec-content-experience-v1.0]]; [[academy-content-learning-delivery-detailed-specification-v1.3]]; [[academy-user-experience-and-journeys-v0.3]] §3 and §5.

| State | Required interaction | Boundary / exception |
|---|---|---|
| Eligible lesson | Present authorised written English and corresponding prepared audio with clearly distinguishable controls and progress state. | Written teaching is authoritative; separate approved script/audio need not be verbatim. Protected file access has its own check. |
| Free lesson | Permit first two AG and first two FDE lessons in text and prepared audio under free rules. | No teaching Tutor, including via support persona. |
| Restricted next lesson | Explain relevant entitlement/prerequisite and available next action without disclosing hidden data. | Full verified AG completion required before FDE beyond preview; no certificate issuance gate once verified. |
| Saving progress | Show saving, durably saved or not confirmed; permit safe retry. | Recheck account/version; do not claim offline success or transfer records. Save frequency remains open. |
| Audio or Tutor unavailable | Explain affected function and preserve authorised written reading where technically possible; offer support. | No promise of availability. Prepared audio is required for learner release. |
| Scenario choice / change | Present approved FDE packs; learner may choose despite a suggested industry default. Explain consequences before a controlled change. | Do not silently delete progress or evidence; exact transition mechanism remains open. |

**Candidate checks:** metadata without entitlement cannot fetch content; free FDE preview allowed but lesson three blocked absent verified AG; missing audio doesn't invent playback; scenario change preserves evidence. Unexecuted. **Open:** player accessibility, layout, offline behaviour, save timing and scenario-change procedure.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
