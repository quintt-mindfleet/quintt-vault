---
title: "Academy — Tutor Level 2 requirement coverage review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-tutor-architecture-v1.2]]", "[[academy-level2-completion-inventory-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-tutor-requirement-coverage-review-v0.1.md"
tags: [academy, architecture, level-2, review, requirement-coverage, draft]
---

# Tutor — Level 2 coverage review

Working grouped comparison against [[academy-tutor-architecture-v1.2]]. Rows are **reviewer-defined groupings**, not atomic source requirements; they can contain multiple conditions and overlap other foundations. Source-to-Level-2 comparison is preliminary; finer-grained completeness and cross-foundation reconciliation are still required. A denotes a preliminary match to the named locked, Founder-approved Level 2 evidence at its stated scope; U denotes further verification, not a proven gap. An approved document does not establish that each subclause, role cell or later design is complete or implemented. Source text and later approved amendments remain authoritative; no permission, operational activity, test result or release is granted here.

| ID | Source | Requirement grouping | Level 2 evidence | Status |
|---|---|---|---|---|
| TUT-01 | §3 | Tutor is identified as AI, follows approved sequence, adapts explanation/practice and does not silently change requirements. | [[academy-l2-governed-learner-journey-v1.0|Level 2 boundary]] | A |
| TUT-02 | §3 | Learners control optional prompts; required sessions and essential notices are not suppressed. | [[academy-l2-learner-in-lesson-prompt-preference-v1.0|approved Level 2 clarification]] | A |
| TUT-03 | §3, §7 | Distinguish approved curriculum, learner facts, inference and uncertainty; escalate appropriately without inventing certainty. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| TUT-04 | §4–5 | Support seven behaviour families and sixteen named teaching styles as target repertoire; selection and safeguards follow learner objective and programme rules. | [[academy-l2-tutor-style-selection-and-safeguards-v1.0|approved Level 2 evidence]]; [[academy-l2-tutor-teaching-and-context-v1.0|approved Level 2 evidence]] | A |
| TUT-05 | §6 | Adapt support by learner context without assuming a universal mode or changing formal assessment hint rules. | [[academy-l2-tutor-style-selection-and-safeguards-v1.0|approved Level 2 evidence]] | A |
| TUT-06 | §8 | Designated Tutor-led sessions receive faculty review, disclosed in advance; human can inspect evidence and challenge AI summaries. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |
| TUT-07 | §8 | Formal evidence needs advance notice, programme standards, assigned approved assessor and feedback/challenge; AI cannot certify. | [[academy-l2-formal-assessment-and-certification-v1.0|Level 2 boundary]] | A |
| TUT-08 | §9 | Conversation, personalisation memory, reviewed-session evidence, formal evidence and audit are separate governed records. | [[academy-l2-learner-memory-and-record-boundaries-v1.0|Level 2 boundary]] | A |
| TUT-09 | §9 | Learner can inspect, request correction/removal and stop optional personalisation; sponsor and cross-account disclosure are restricted. | [[academy-l2-learner-memory-and-record-boundaries-v1.0|Level 2 boundary]] | A |
| TUT-10 | §9 | Fresh local PostgreSQL is later direction; production/cutover is a separate choice, no additional store mandated. | [[academy-l2-data-service-and-operational-boundaries-v1.0|Level 2 boundary]] | A |
| TUT-11 | §10 | Optional re-engagement follows eligibility, stop conditions and learner preference; tutor suggestion is not send authority. | [[academy-l2-learning-reminder-eligibility-and-stop-v1.0|Level 2 boundary]] | A |
| TUT-12 | §10 | Active email, no private content, no unsupported claims of struggling or human authorship; provider and processing checks remain separate. | [[academy-l2-learning-reminder-eligibility-and-stop-v1.0|Level 2 boundary]] | A |
| TUT-13 | §11 | AWS-first, India learner-data storage and AI-processing direction and narrowly fictional-only US/EU exception apply; no production model is selected. | [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0|Level 2 boundary]] | A |
| TUT-14 | §12 | Minimal deliberate test set samples teaching and critical boundaries; safety/privacy and other release gates remain separately applicable. | [[academy-l2-tutor-style-selection-and-safeguards-v1.0|approved Level 2 evidence]]; [[academy-l2-persona-charter-change-and-review-v1.0|approved Level 2 evidence]] | A |
| TUT-15 | §12 | Free preview has first two AG and FDE lessons in text/audio without teaching Tutor; paid access depends on entitlement. | [[academy-l2-governed-learner-journey-v1.0|Level 2 boundary]] | A |
| TUT-16 | §12 | Milestone schedules, memory retention, accessibility, provider and audio rights, costs and production readiness require separate decisions. | [[academy-l2-reviewed-learning-session-evidence-v1.0|approved Level 2 evidence]]; [[academy-l2-learner-memory-and-record-boundaries-v1.0|approved Level 2 evidence]]; [[academy-l2-programme-content-change-and-localisation-v1.0|approved Level 2 evidence]]; [[academy-l2-tutor-usage-and-cost-attribution-v1.0|approved Level 2 evidence]] | A |

## Working counts

| Measure | Count |
|---|---:|
| Reviewer-defined grouped concerns | 16 |
| Preliminary approved coverage matches | 16 |
| Further verification needed | 0 |
| Missing | Not established |
| Needs change | Not established |

These are a preliminary grouping and match count, not an authoritative inventory of atomic requirements. U rows, embedded subclauses, later decisions, and cross-foundation duplication require follow-up. The cited evidence is not necessarily the only applicable Level 2 document. An open later-layer policy or decision is not automatically a missing Level 2 architecture. No draft is promoted and no implementation, testing or legal review is implied.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Began source-to-Level-2 grouped coverage review; finer-grained and unresolved comparisons remain open. |
| v0.1 | 2026-11-23 | Compared selected outstanding groupings to named approved Level 2 text; atomic and cross-source verification remains open. |
| v0.1 | 2026-11-23 | Mapped TUT-16 to approved evidence after direct grouped comparison; individual conditions remain subject to finer-grained review. |
| v0.1 | 2026-11-23 | Linked TUT-02 to its approved Level 2 clarification (D-490); full atomic verification remains open. |
