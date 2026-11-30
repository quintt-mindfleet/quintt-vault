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

## Further grouped comparisons

| Group | Source-to-Level-2 finding |
|---|---|
| OP-02 | Integrated map §§1–2 joins responsibilities; §6 states current foundations take precedence, with controlled corrections for conflicts. [[academy-system-and-component-architecture-v1.1]]; [[academy-level2-view-operating-v1.0]]. |
| AUT-18 | Progress boundary covers pre-purchase information and evidence-backed correction; support boundary routes disputes to authorised humans with no automatic refund. [[academy-l2-progress-disclosure-and-correction-v1.0]]; [[academy-l2-support-disclosure-and-human-review-v1.0]]. |
| PER-02 | Model boundary identifies persona/user/vertical/organisation/purpose and separate authority; current-context boundary keeps accounts and records distinct. [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0]]; [[academy-l2-current-context-and-revocation-v1.0]]. |
| PER-25 | Incident path routes concerns to human triage; charter dependency and version stages require human review of source conflicts and changes. [[academy-l2-incident-triage-containment-and-recovery-v1.0]]; [[academy-l2-persona-charter-change-and-review-v1.0]]. |
| COR-08 | Corpus admission preserves agent-scope and classification, denies unknown status and independently checks sources; scoped authority rejects prompts/labels as controls; integrated map warns separation by diagram alone does not guarantee isolation. [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0]]; [[academy-l2-scoped-authorisation-boundaries-v1.0]]; [[academy-system-and-component-architecture-v1.1]]. |
| PRO-15 | These boundaries keep bucket, provider terms/rights, human capacity, production choice and applicable release decisions separately open; no provider or operation is authorised. [[academy-l2-programme-content-change-and-localisation-v1.0]]; [[academy-l2-data-service-and-operational-boundaries-v1.0]]; [[academy-l2-orbi-support-allowance-and-human-route-v1.0]]. |
| TUT-16 | Session review, privacy/retention, accessibility, audio provider/rights and cost documents explicitly leave relevant decisions open and do not grant release. [[academy-l2-reviewed-learning-session-evidence-v1.0]]; [[academy-l2-learner-memory-and-record-boundaries-v1.0]]; [[academy-l2-programme-content-change-and-localisation-v1.0]]; [[academy-l2-tutor-usage-and-cost-attribution-v1.0]]. |

## COR-18 — item-by-item disposition of open work

[[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Foundation §4]] lists required further work, not a direction to settle every later operational, legal or technical choice now. The following compares each item with the approved Level 2 logical boundary; an open detail is not counted as a missing architecture file merely because no value has been selected.

| Source item | Approved Level 2 handling and remaining decision |
|---|---|
| Content admission and publication; source/version lineage | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Corpus admission]] and [[academy-l2-content-release-dependency-and-withdrawal-v1.0|release dependencies]] map human review, approval, conversion/lineage and access; exact publication mechanism, criteria and identifiers remain open. |
| Representations, scoped retrieval and operational data | Corpus admission maps task-scoped independent checks; [[academy-l2-data-service-and-operational-boundaries-v1.0|data services]] separates controlled interfaces. Index, representation, production service and topology remain open. |
| Persona identities, human reviewers and collaboration | [[academy-l2-persona-authority-and-handoff-v1.0|Persona authority]] distinguishes identities, assigns current Founder reviewer and checks handoffs independently; [[academy-l2-persona-charter-change-and-review-v1.0|charter lifecycle]] routes an unavailable later reviewer via Masterpod. Actual identity mechanism and future reviewer assignment remain open. |
| Denied requests | Persona authority keeps actual denials blocked, routes each to Founder with minimised evidence, preserves retries and requires fresh checks. Queue capacity, notification, legal basis and operations remain open. |
| Incidents | [[academy-l2-incident-triage-containment-and-recovery-v1.0|Incident triage]] assigns human review, containment, evidence and controlled recovery; human capacity, procedures and escalation criteria remain open. |
| Minimisation, retention and lawful processing | [[academy-l2-learner-memory-and-record-boundaries-v1.0|Learner record boundary]] and data services distinguish purposes and authorised minimal data. Retention, lawful basis and legal/privacy decisions remain open. |
| Tests and evidence | Corpus admission identifies representative permission/correction cases and scoped approved, excluded and rejected evidence; persona authority requires review of relevant safety tests. Exact criteria, evidence, responsibility and results remain open; tests are unexecuted. |
| Provider and regional controls | [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0|Model boundary]] requires assessment of the actual provider, location, task and data. Provider terms, geography evidence, production selection and controls remain open. |
| Support/Ethics and release-scope amendments; applicable legacy/canon | Persona authority describes current approved scopes, not automatic expansion; charter lifecycle requires separate source-conflict and change review. The later approved [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435/D-436 fresh-build applicability decision]] makes old Academy legacy historical by default but retains approved current baselines and applicable non-legacy canon; it does not erase safeguards or authorise implementation. Any required future scope/canon change needs its own authority. |

This disposition maps logical responsibilities and preserves every named later choice; it does not establish that those choices, release gates, legal reviews or tests are completed.

## Unresolved items that must not be mistaken for gaps already proved

**TUT-02 resolved at Level 2:** [[academy-l2-learner-in-lesson-prompt-preference-v1.0|Approved prompt preference boundary]] (D-490) addresses the source distinction between in-lesson optional prompt control and required milestone sessions and essential notices. Optional email reminders remain separate; candidate checks have not been executed.


- OP-02 now has a grouped match to the integrated architecture’s explicit precedence rule. The specific clauses within it still require detailed source comparison.
- ASS-12: [[academy-l2-assessment-review-window-and-delay-v1.0|Approved review-window clarification]] (D-490) now addresses the previously identified gap; [[academy-assessment-and-certification-architecture-v1.2|Assessment Foundation §8]] directs an expected human-assessment review window and delay notice. [[academy-l2-payment-status-and-learner-communications-v1.0|Payment/communications]] provides authorised status and delay notices, and [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0|Assessment evidence rights]] handles a learner copy; the explicitly displayed expected review window was not located in the checked Level 2 paths. This is a candidate logical gap to verify against remaining architecture, not permission to invent a duration or service guarantee.
- PRO-05: [[academy-l2-fde-unit-and-programme-structure-clarification-v1.0|Approved structure clarification]] (D-490) addresses the mismatch described here; approved programme foundation §3 states that FDE uses units, while the reviewed Level 2 ordered-lesson and programme-view wording says FDE may have units. This potential precision mismatch requires checking against the actual approved programme sources and other Level 2 evidence before proposing a controlled change; it does not authorise restructuring.
- COR-05: [[academy-l2-corpus-model-weight-authority-boundary-v1.0|Approved model-weight clarification]] (D-490) addresses the previously unexpressed boundary; the source does not itself authorise changes to model weights; approved Level 2 evidence explicitly prohibits unauthorised learner-data provider training and automatic corpus import, the approved clarification explicitly preserves the source non-authorisation.
- COR-08 now has a grouped match in the independently enforced source checks and the integrated map’s warning on diagram-level separation. Implementation proof remains open.
- COR-18: the item-by-item mapping above records approved logical responsibilities and leaves later choices, legal reviews and release tests open.

Further work must split all grouped rows where independent conditions matter, review actual approved wording and action ownership, compare all 272 authorisation cells semantically and reconcile shared requirements across foundations. The current group counts do not establish a complete requirement inventory or an exact missing-document count.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Checked five operating groups and one corpus group against named approved Level 2 sources; recorded unresolved conditions without claiming full verification. |
| v0.1 | 2026-11-23 | Compared 19 additional grouped concerns against approved Level 2 evidence and flagged possible in-lesson prompt-control gap for further review. |
| v0.1 | 2026-11-23 | Documented seven further grouped matches and remaining assessment, prompt and authorisation issues. |
| v0.1 | 2026-11-23 | Mapped the COR-18 open-work items to approved boundaries and distinguished later decisions from completed controls. |
| v0.1 | 2026-11-23 | Updated targeted findings to reflect D-490 approved clarifications; underlying policy and test choices remain open. |
