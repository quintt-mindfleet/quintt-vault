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

## Unresolved items that must not be mistaken for gaps already proved

- OP-02: establish whether the cross-system map preserves all locked-source authority relationships without introducing an unsupported hierarchy.
- COR-05: the source does not itself authorise changes to model weights; approved Level 2 evidence explicitly prohibits unauthorised learner-data provider training and automatic corpus import, but the model-weight aspect needs closer source-to-Level-2 assessment before classifying it as a missing architecture rule.
- COR-08: independent source-boundary checks and classification/agent-scope are stated; compare the full source warning that physical or logical separation, prompts and citations are not by themselves guarantees.
- COR-18: several deliberately open decisions are separately identified in Level 2, but verify each individually and distinguish an open later policy from a missing logical responsibility.

Further work must split all grouped rows where independent conditions matter, review actual approved wording and action ownership, compare all 272 authorisation cells semantically and reconcile shared requirements across foundations. The current group counts do not establish a complete requirement inventory or an exact missing-document count.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Checked five operating groups and one corpus group against named approved Level 2 sources; recorded unresolved conditions without claiming full verification. |
