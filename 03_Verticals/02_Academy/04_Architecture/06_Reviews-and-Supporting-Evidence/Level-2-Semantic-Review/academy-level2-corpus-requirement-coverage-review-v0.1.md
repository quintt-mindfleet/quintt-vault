---
title: "Academy — Corpus and Persona Knowledge Boundary Level 2 requirement coverage review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-level2-completion-inventory-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-corpus-requirement-coverage-review-v0.1.md"
tags: [academy, architecture, level-2, review, requirement-coverage, draft]
---

# Corpus and Persona Knowledge Boundary — Level 2 coverage review

Working source-to-Level-2 review of [[academy-corpus-and-persona-knowledge-boundary-v1.1]]. Requirements are **reviewer-defined grouped concerns**, not canonical atomic requirements; grouped statements can mask material subclauses and can overlap other foundations. A finer-grained completeness check is still needed. A means a preliminary match in the named approved, locked Level 2 evidence at its stated scope; U means further comparison is needed, not a proven gap. No claim of implementation, test execution, independent specialist review or release readiness follows. Later approved decisions and controlled amendments take precedence where applicable; no locked source is silently rewritten.

| ID | Source | Requirement grouping | Level 2 evidence | Status |
|---|---|---|---|---|
| COR-01 | §1–2 | Tutor teaching grounds in approved programme content; permitted general knowledge is not Academy policy. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| COR-02 | §1–2 | Use relevant material for learner/task, including earlier material only when entitlement and programme rules allow. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| COR-03 | §1 | Distinguish curriculum, learner facts, illustrative reasoning and uncertainty; never silently change the required path. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| COR-04 | §1–2 | The vault is an authoring source, not an assumed runtime; govern conversion, source versions, releases and file lineage. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| COR-05 | §1–2 | Do not authorise learner-data model training, automatic ingestion or model-weight changes merely by this foundation. | [[academy-l2-corpus-model-weight-authority-boundary-v1.0|approved Level 2 clarification]] | A |
| COR-06 | §2 admission | Admit only appropriate explicitly approved material; deny unknown approval, classification or access. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| COR-07 | §2 admission | Separate learner content from protected keys, private assessor guidance, governance, chats and unrelated organisation/learner data. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| COR-08 | §2 admission, §3 | Enforce access independently; labels, physical separation, prompts and citations alone do not guarantee security; retain existing classification and agent-scope obligations. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|approved Level 2 evidence]]; [[academy-l2-scoped-authorisation-boundaries-v1.0|approved Level 2 evidence]]; [[academy-system-and-component-architecture-v1.1|approved Level 2 evidence]] | A |
| COR-09 | §2 storage | Use governed production content records and file assets; intended S3 and local PostgreSQL directions do not select production products or implement a deployment. | [[academy-l2-data-service-and-operational-boundaries-v1.0|Level 2 boundary]] | A |
| COR-10 | §2 roles | Distinguish persona, human, model and service identity; each persona has an accountable human reviewer and current Founder review. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| COR-11 | §2 roles | Support and Ethics use task-authorised information; independently check collaboration and receiving authority. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| COR-12 | §2 assessment | Exclude protected keys and private assessor material from ordinary Tutor knowledge; use separate authorised assessment and assigned human decision. | [[academy-l2-formal-assessment-and-certification-v1.0|Level 2 boundary]] | A |
| COR-13 | §2 denials | Every actual persona denial remains blocked and goes through Nex/Masterpod to Founder; retain individual retry events and request-specific decisions. | [[academy-l2-persona-denial-decision-and-recheck-v1.0|Level 2 boundary]] | A |
| COR-14 | §2 denials | Founder approval cannot waive privacy, learner approval, organisation scope or execution controls; recheck before acting. | [[academy-l2-persona-denial-decision-and-recheck-v1.0|Level 2 boundary]] | A |
| COR-15 | §2 corrections | Authorised humans review material corrections, assess dependent assets/learners, and approve correction or withdrawal; do not silently rewrite. | [[academy-l2-content-release-dependency-and-withdrawal-v1.0|Level 2 boundary]] | A |
| COR-16 | §2 evidence | Keep appropriate evidence for approved, excluded and rejected content and plan allowed/denied, cross-organisation and protected-assessment checks. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| COR-17 | §3 | Reconcile historical corpus contract and legacy retrieval ADRs under later D-435 without discarding current applicable protective controls and non-legacy canon. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Corpus controls and D-435]]; [[academy-system-and-component-architecture-v1.1|Fresh-baseline authority §5]] | A |
| COR-18 | §4 | Resolve open admissions, identities, retention, provider/regional controls, human review, test evidence and possible scope amendments through separately authorised decisions. | [[academy-level2-targeted-coverage-checks-v0.1|item-by-item approved boundary mapping]] | A |

## Working counts

| Measure | Count |
|---|---:|
| Reviewer-defined groupings | 18 |
| Preliminary approved coverage matches | 18 |
| Further verification needed | 0 |
| Missing | Not established |
| Needs change | Not established |

Only the listed groupings have been compared; U items and a finer-grained source pass remain open. Approved coverage is a document-scope judgment, not evidence of a functioning control or a guarantee that all subclauses are covered. Do not add grouping counts across foundations as unique requirements. No separate decision or approval follows from this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Began source-to-Level-2 requirement grouping review; outstanding comparisons and completeness remain open. |
| v0.1 | 2026-11-23 | Rechecked COR-17 against D-435 and approved current safeguards; remaining groupings and fine-grained review remain open. |
| v0.1 | 2026-11-23 | Mapped COR-08 to approved evidence after direct grouped comparison; individual conditions remain subject to finer-grained review. |
| v0.1 | 2026-11-23 | Mapped COR-18 open-work items to approved logical boundaries, retaining later decisions and tests as open. |
| v0.1 | 2026-11-23 | Linked COR-05 to its approved Level 2 clarification (D-490); full atomic verification remains open. |
