---
title: "Academy — Learning Experience Level 2 requirement coverage review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-learning-experience-architecture-v1.2]]", "[[academy-level2-completion-inventory-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-learning-requirement-coverage-review-v0.1.md"
tags: [academy, architecture, level-2, review, requirement-coverage, draft]
---

# Learning Experience — Level 2 coverage review

Working grouped comparison against [[academy-learning-experience-architecture-v1.2]]. Rows are **reviewer-defined groupings**, not atomic source requirements; they can contain multiple conditions and overlap other foundations. Source-to-Level-2 comparison is preliminary; finer-grained completeness and cross-foundation reconciliation are still required. A denotes a preliminary match to the named locked, Founder-approved Level 2 evidence at its stated scope; U denotes further verification, not a proven gap. An approved document does not establish that each subclause, role cell or later design is complete or implemented. Source text and later approved amendments remain authoritative; no permission, operational activity, test result or release is granted here.

| ID | Source | Requirement grouping | Level 2 evidence | Status |
|---|---|---|---|---|
| LEA-01 | §3–4 | AG and FDE are first programmes, Quintuple owns their curricula and formal assessment, and content exposure does not establish competence. | [[academy-l2-governed-learner-journey-v1.0|approved Level 2 evidence]]; [[academy-sys-07-assessment-faculty-architecture-v1.0|approved Level 2 evidence]] | A |
| LEA-02 | §4 | Learners follow approved order and may revisit; personalised explanations/practice do not silently change requirements. | [[academy-l2-governed-learner-journey-v1.0|Level 2 boundary]] | A |
| LEA-03 | §4 | Tutor is visibly AI, learner controls appropriate engagement, and supported reasoning remains revisable rather than diagnosis. | [[academy-l2-tutor-teaching-and-context-v1.0]]; [[academy-l2-reviewed-learning-session-evidence-v1.0]] | A |
| LEA-04 | §4, §7 | Designated AI-led sessions receive assigned faculty review; ordinary private tutoring is not automatically reviewed. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |
| LEA-05 | §4, §8 | Formal decisions belong to explicitly assigned approved human assessors; AI is advisory and does not issue certificates. | [[academy-l2-formal-assessment-and-certification-v1.0|Level 2 boundary]] | A |
| LEA-06 | §5 | Onboarding after signup supplies a guided introduction and revisable context with meaningful recommendations and eligible alternatives. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |
| LEA-07 | §5 | Programme capabilities, objectives, practice, assessment evidence and completion expectations must be understandable. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |
| LEA-08 | §5–6 | Teach with authoritative written lessons and prepared audio; appropriate tutoring, practice and understanding checks support continue or revisit. | [[academy-l2-lesson-delivery-and-content-lineage-v1.0|Level 2 boundary]] | A |
| LEA-09 | §6 | AG and FDE written learning support mobile/desktop; FDE build/test needs a desktop or laptop. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |
| LEA-10 | §6 | Tutor/audio outage may allow authorised reading where technically possible; explain affected service and offer support without waiving release audio. | [[academy-l2-learning-continuity-and-media-recovery-v1.0|Level 2 boundary]] | A |
| LEA-11 | §7 | Disclose review purpose and AI, distinguish actual responses from AI observations and uncertainty, and permit assigned faculty to inspect and challenge evidence. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |
| LEA-12 | §7 | Interruption, review status, delay notice and progression follow programme-specific rules; do not invent universal waits or human capacity. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |
| LEA-13 | §8 | A reviewed session is formal evidence only with advance disclosure, defined standards and evidence, assigned assessor, feedback/challenge and independent human decision. | [[academy-l2-formal-assessment-and-certification-v1.0|Level 2 boundary]] | A |
| LEA-14 | §9 | Content progress, practice and competence/formal results remain distinct; programme-weighted paid-content credits follow source rules. | [[academy-l2-progress-disclosure-and-correction-v1.0|approved Level 2 evidence]]; [[academy-l2-governed-learner-journey-v1.0|approved Level 2 evidence]] | A |
| LEA-15 | §10 | Sponsor reporting excludes raw answers, private chats and notes by default; B2C and B2B records remain separate. | [[academy-l2-organisation-authority-and-reporting-v1.0|Level 2 boundary]] | A |
| LEA-16 | §10 | Optional learning memory is revisable and distinct from conversations, formal evidence and trace; learner requests and legal/retention policies remain governed. | [[academy-l2-learner-memory-and-record-boundaries-v1.0|Level 2 boundary]] | A |
| LEA-17 | §11 | Tutor is curriculum-grounded, acknowledges uncertainty, supports escalation and cannot disclose protected answers or independently certify. | [[academy-l2-tutor-teaching-and-context-v1.0|approved Level 2 evidence]] | A |
| LEA-18 | §12 | Verified users receive two preview lessons per programme in text/audio without teaching Tutor; preserve same-account/version free progress. | [[academy-l2-governed-learner-journey-v1.0|Level 2 boundary]] | A |
| LEA-19 | §12 | Approved FDE scenario packs have suggested default and free choice; explain controlled change consequences and preserve evidence. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |
| LEA-20 | §11–12 | Define human capacity, accessibility, provider evidence, privacy and release validation separately; no implementation or approved release is implied. | [[academy-l2-learner-onboarding-and-milestones-v1.0|Level 2 boundary]] | A |

## Working counts

| Measure | Count |
|---|---:|
| Reviewer-defined grouped concerns | 20 |
| Preliminary approved coverage matches | 20 |
| Further verification needed | 0 |
| Missing | Not established |
| Needs change | Not established |

These are a preliminary grouping and match count, not an authoritative inventory of atomic requirements. U rows, embedded subclauses, later decisions, and cross-foundation duplication require follow-up. The cited evidence is not necessarily the only applicable Level 2 document. An open later-layer policy or decision is not automatically a missing Level 2 architecture. No draft is promoted and no implementation, testing or legal review is implied.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Began source-to-Level-2 grouped coverage review; finer-grained and unresolved comparisons remain open. |
| v0.1 | 2026-11-23 | Compared selected outstanding groupings to named approved Level 2 text; atomic and cross-source verification remains open. |
| v0.1 | 2026-11-23 | Updated grouped comparison; detailed limits and other dispositions are recorded in [[academy-level2-remaining-nineteen-group-disposition-v0.1]]. |
