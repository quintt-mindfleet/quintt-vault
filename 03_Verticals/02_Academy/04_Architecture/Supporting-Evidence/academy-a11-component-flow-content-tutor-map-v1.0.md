---
title: "Academy — A11 Component Flow — Content, Tutor and Experience"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-component-flow-content-tutor-map-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-content-learning-delivery-detailed-specification-v1.3]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.5]]", "[[academy-learning-content-eligibility-lifecycle-v1.0]]", "[[academy-lumi-learning-memory-lifecycle-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-component-flow-content-tutor-map-v1.0.md"
tags: [academy, a11, components, source-trace, locked]
---

# Academy — A11 Component Flow — Content, Tutor and Experience

> **Founder-approved selected component-to-lifecycle authoring map (D-446), not final A11 closure or implementation proof.** Component ownership is logical, not a grant or service topology. Each row names principal approved sources and remaining authoring; cited candidate checks are unexecuted. The D-435 fresh-build decision makes old Academy legacy historical by default while preserving current Academy and applicable non-legacy requirements.

## Scope and sources

This map covers CMP-09, CMP-10, CMP-13, CMP-14 and CMP-26 using [[academy-content-learning-delivery-detailed-specification-v1.3|Content v1.3]] (CD), [[academy-ai-teaching-knowledge-detailed-specification-v1.5|AI Teaching v1.5]] (TK), [[academy-learning-content-eligibility-lifecycle-v1.0|Learning lifecycle]] and [[academy-lumi-learning-memory-lifecycle-v1.0|Memory lifecycle]]. Experience is a logical responsibility, not an approved UI.

| Component | Input → logical responsibility → result | Selected source boundary / open authoring |
|---|---|---|
| CMP-09 Approved content | Approved lesson/script/audio versions, rights and review → controlled source lineage → authorised publishable content. | CD-01/02/12–19: English written lesson authoritative; audio separately prepared/QC'd, Founder uploads approved output later. Verify provider terms and version lineage, not assumed S3 objects. |
| CMP-10 Lesson/audio/progress | Current account, programme/lesson and entitlement → serve permitted written/prepared-audio experience and save relevant progress. | CD-03–11: first two AG/FDE lessons free without teaching Tutor; same-account/version progress retained after purchase. Reading on outage only where independently authorised and technically possible. |
| CMP-13 Tutor interaction | Actual persona, learner, task, permitted content and relevant context → explain/adapt within fixed programme → response and minimal authorised trace. | TK-01/02/04–08/11: disclose AI; optional memory can be inspected/corrected/stopped; no cross-account or automatic persona sharing. No cap/extra charge chosen for entitled learners. |
| CMP-14 Content retrieval | Approved source/version, task and independent permission → return only task-needed authorised material → provenance-aware response. | TK-03/12/13: block keys, unpublished or unrelated records; retrieved text cannot grant privilege. Model/fallback/provider/location and actual enforcement remain undecided. |
| CMP-26 User experience | Scoped authorised state and next action → understandable learner, organisation, faculty or Founder view → appropriate status and available route. | CD-05/06/10 and [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-14/26]]: metadata is not lesson permission, status is not proof of an outcome; accessibility and actual UI need review. |

**Selected cross-component scenario, unexecuted:** a verified learner with only free preview requests a teaching Tutor and protected assessment key. Independent access decisions must withhold those features/resources unless separately entitled and authorised; basic metadata/preview is not blanket access. No universal retrieval score or legacy-only rule is selected.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected component flow and open authoring boundaries; no implementation or tests performed. |
| v1.0 | 2026-11-23 | Founder approved selected authoring scope (D-446); unresolved boundaries, wider trace and checks remain open. |
