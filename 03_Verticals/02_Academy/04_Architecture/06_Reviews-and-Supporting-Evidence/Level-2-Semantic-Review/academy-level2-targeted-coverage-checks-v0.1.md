---
title: "Academy — Targeted Level 2 coverage checks"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related: ["[[academy-level2-operating-requirement-coverage-review-v0.1]]", "[[academy-level2-corpus-requirement-coverage-review-v0.1]]", "[[academy-level2-nine-foundation-coverage-baseline-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-targeted-coverage-checks-v0.1.md"
tags: [academy, architecture, level-2, review, evidence, draft]
---

# Targeted Level 2 coverage checks

This draft records a **limited semantic follow-up**, not completion of all nine foundation audits. The source requirement, relevant approved Level 2 wording and unresolved detail are distinguished below. A group may still hide finer requirements. A logical architecture match is not implementation, operational testing, independent specialist review or release authority.

| Group and foundation | Comparison with approved Level 2 | Disposition and boundary |
|---|---|---|
| OP-10, [[academy-operating-architecture-v1.1|Operating]] §3 | [[academy-l2-programme-content-change-and-localisation-v1.0|Content change]] steps 1–3 identify programme/capability/source/owner, Quintuple AG/FDE control, human impact review, version and approval. [[academy-sys-07-assessment-faculty-architecture-v1.0|SYS-07]] safeguards 1–3 independently distinguish curriculum and faculty control and AG/FDE qualification paths. [[academy-level2-view-operating-v1.0|Operating view]] sets the shared journey and does not commit to all future programmes. | Group has an approved logical match. Full programme-purpose detail remains governed by approved programme sources; no finding of delivery or comprehensive downstream implementation. |
| OP-13, Operating §§3–4 | [[academy-l2-lesson-delivery-and-content-lineage-v1.0|Lesson delivery]] establishes approved written/audio content, authorised sequence, activities and revisit. [[academy-l2-programme-content-change-and-localisation-v1.0|Content change]] step 4 explicitly distinguishes prepared audio from live conversational voice. | Group has an approved logical match; individual activity, accessibility and media acceptance details still need later specification and validation. |
| OP-18, Operating §§3–4 | [[academy-l2-formal-assessment-and-certification-v1.0|Formal assessment]] discloses standards, permitted assistance and evidence, protects keys and provides feedback, challenge and accommodation. [[academy-l2-assessment-fairness-and-review-handoffs-v1.0|Fairness handoffs]] covers interruptions, review, human decisions, challenge and accommodation. | Group has an approved logical match. Detailed legal/accessibility review, assessment rules, capacity, notice and handling remain open; not a passed test. |
| OP-21, Operating §4 | [[academy-sys-07-assessment-faculty-architecture-v1.0|SYS-07]] safeguard 4 names local VS Code/OpenCode, ZIP evidence and an actual run/test without mandatory live demo. [[academy-l2-fde-project-evidence-intake-and-review-v1.0|FDE intake]] specifies evidence, advisory AI and independent assigned human outcome. [[academy-l2-ordered-lesson-content-boundaries-v1.0|Ordered lessons]] explicitly does not assume a hosted sandbox. | Group has an approved logical match; no local execution, hosted service, assessment or verification is claimed. |
| OP-35, Operating §7 | [[academy-l2-tutor-usage-and-cost-attribution-v1.0|Tutor usage]] keeps unlimited-use direction subject to service/safety decisions and selects no new cap/charge; [[academy-l2-orbi-support-allowance-and-human-route-v1.0|Orbi support]] leaves allowance and capacity open. [[academy-l2-data-service-and-operational-boundaries-v1.0|Data/operations]] leaves recovery, provider, retention and human operations open. | Group has a documented logical treatment of the listed open decisions, not resolved policy, adequate operational capacity or a release gate. |
| COR-17, [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §3 | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Corpus lifecycle]] preserves classification and agent-scope, controlled admission, source lineage and checks, and notes D-435. [[academy-system-and-component-architecture-v1.1|Integrated architecture §5]] treats old Academy ADRs as historical by default, not as automatic current fresh-build gates, while preserving current Academy and applicable non-legacy canon. | Group has an approved logical match under later D-435. Historical ADRs are not silently modified; a legacy idea needs appropriate fresh approval before adoption. No proof of implementation or completeness of all non-legacy-canon reconciliation. |

## Additional grouped comparisons

These checks address only the named grouped wording; they are not an atomic audit of all clauses or evidence of execution.

| Group | Evidence checked and finding |
|---|---|
| TUT-04 | Selection boundary and the table name all sixteen styles; teaching-and-context groups the seven behaviour families. [[academy-l2-tutor-style-selection-and-safeguards-v1.0]]; [[academy-l2-tutor-teaching-and-context-v1.0]]. |
| TUT-05 | Selection boundary checks learner/objective/context and applies programme-specific formal-assessment assistance rules. [[academy-l2-tutor-style-selection-and-safeguards-v1.0]]. |
| TUT-14 | Open choices require a minimal risk-focused evaluation; persona charter change blocks failed safety/permission checks pending correction, retest and approval. [[academy-l2-tutor-style-selection-and-safeguards-v1.0]]; [[academy-l2-persona-charter-change-and-review-v1.0]]. |
| PRO-11 | Dependencies identify Edge-TTS operator, terms, rights and processing geography as unverified and exclude learner data from pre-generation. [[academy-l2-programme-content-change-and-localisation-v1.0]]. |
| PRO-13 | Publish-or-withdraw step names capability, accuracy, teaching, language/audio, assessment/access and approval/lineage checks. [[academy-l2-programme-content-change-and-localisation-v1.0]]. |
| PER-12 | Decide-and-version step names the Founder, later reviewer-unavailability route through Masterpod, and independently checked reviewer access. [[academy-l2-persona-charter-change-and-review-v1.0]]. |
| PER-13 | Identify-persona step distinguishes nickname from authority; model boundary identifies AI and persona handoff describes its role. [[academy-l2-persona-charter-change-and-review-v1.0]]; [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0]]; [[academy-l2-persona-authority-and-handoff-v1.0]]. |
| PER-24 | Evaluate-before-release step lists synthetic cases and requires correction, retest and approval after a failed required safety/permission test. [[academy-l2-persona-charter-change-and-review-v1.0]]. |
| ASS-03 | Session stages disclose AI and faculty review; review brief separates responses, AI observations and uncertainty. [[academy-l2-reviewed-learning-session-evidence-v1.0]]. |
| ASS-08 | Prepare-disclosed-structure stage gives verified learners and buyers programme weighting and module- or lesson-level breakdown before purchase. [[academy-l2-progress-disclosure-and-correction-v1.0]]. |
| ASS-15 | Verification reveals only necessary detail under learner control; sponsorship-end step preserves certificate without sponsored-record access. [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]]. |
| AUT-15 | The request and quote path counts each new request, uses 25/26 threshold, checks authority and separates verified payment from invitation. [[academy-l2-organisation-seat-quote-and-payment-verification-v1.0]]. |
| LEA-01 | Learner journey separates content progress from competence; SYS-07 states Quintuple controls AG/FDE curricula, faculty and assessment. [[academy-l2-governed-learner-journey-v1.0]]; [[academy-sys-07-assessment-faculty-architecture-v1.0]]. |
| LEA-14 | Progress and credit stages separate progress from mastery and use paid-content weights; learner journey separates practice from formal evidence. [[academy-l2-progress-disclosure-and-correction-v1.0]]; [[academy-l2-governed-learner-journey-v1.0]]. |
| LEA-17 | Source selection and teaching stages require approved teaching, uncertainty, protected-key exclusion, authorised human escalation and no independent certificate outcome. [[academy-l2-tutor-teaching-and-context-v1.0]]. |
| BLU-04 | Candidate vocabulary is explicitly provisional, not a requirement for a separate screen or each type at launch. [[academy-l2-ordered-lesson-content-boundaries-v1.0]]. |
| BLU-05 | Required/optional and style-within-step rows prohibit undisclosed prerequisite practice and Tutor changes to required order or formal rules. [[academy-l2-ordered-lesson-content-boundaries-v1.0]]. |
| BLU-07 | Candidate authoring-information row labels categories proposed and not approved field names, database or API design. [[academy-l2-ordered-lesson-content-boundaries-v1.0]]. |
| BLU-13 | Admission and retrieval protect keys, private chats, internal vault and unrelated organisations; reviewed-session evidence independently checks assignment and formal use. [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0]]; [[academy-l2-reviewed-learning-session-evidence-v1.0]]. |

## Unresolved items that must not be mistaken for gaps already proved

**TUT-02 candidate gap:** Tutor Foundation §3 permits learners to reduce or turn off optional in-lesson prompts while retaining required milestone sessions and essential notices. [[academy-l2-learning-reminder-eligibility-and-stop-v1.0|Optional email reminders]] and [[academy-level2-view-tutor-v1.0|Tutor view]] address related controls, but neither explicitly states the full in-lesson prompt control and exceptions. Confirm against remaining approved Level 2 documents; distinguish in-lesson prompts from optional re-engagement emails before deciding whether a new or amended Level 2 boundary is needed. This is a finding to verify, not approval or a claim that no other evidence exists.


- OP-02: establish whether the cross-system map preserves all locked-source authority relationships without introducing an unsupported hierarchy.
- COR-05: the source does not itself authorise changes to model weights; approved Level 2 evidence explicitly prohibits unauthorised learner-data provider training and automatic corpus import, but the model-weight aspect needs closer source-to-Level-2 assessment before classifying it as a missing architecture rule.
- COR-08: independent source-boundary checks and classification/agent-scope are stated; compare the full source warning that physical or logical separation, prompts and citations are not by themselves guarantees.
- COR-18: several deliberately open decisions are separately identified in Level 2, but verify each individually and distinguish an open later policy from a missing logical responsibility.

Further work must split all grouped rows where independent conditions matter, review actual approved wording and action ownership, compare all 272 authorisation cells semantically and reconcile shared requirements across foundations. The current group counts do not establish a complete requirement inventory or an exact missing-document count.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Checked five operating groups and one corpus group against named approved Level 2 sources; recorded unresolved conditions without claiming full verification. |
| v0.1 | 2026-11-23 | Compared 19 additional grouped concerns against approved Level 2 evidence and flagged possible in-lesson prompt-control gap for further review. |
