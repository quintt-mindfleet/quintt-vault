---
title: "Academy — Level 3 blueprint and corpus comparison"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-blueprint-corpus-comparison-v0.1.md"
tags: [academy, level-3, blueprint, corpus, coverage, draft]
---

# Blueprint and corpus comparison

C is a match to grouped wording, not every condition in cited source documents or evidence of implemented controls. D is a proposed specification clarification awaiting exact-text review; U is partial/unverified, not a confirmed absence. Checks in existing documents have not been executed. Source-specific conditions and programme/permission boundaries continue to govern.

| Group | Approved Level 2 evidence | Level 3 evidence | Finding | Status |
|---|---|---|---|---|
| BLU-05 | [[academy-l2-ordered-lesson-content-boundaries-v1.0|approved Level 2 evidence]] | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-04, TK-10]]; [[academy-content-learning-delivery-detailed-specification-v1.3|CD-07, CD-24]] | Tutor adapts explanation/practice within approved order; optional activity is not a hidden prerequisite; Tutor cannot change formal assessment or independently decide it. | C |
| BLU-09 | [[academy-l2-content-release-dependency-and-withdrawal-v1.0|Level 2 boundary]] | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-12, CD-13, CD-14, CD-18]] | Team prepares, checks and approves audio; Founder uploads; script and revision lineage are separate, revisions do not overwrite, and provider terms and rights are unverified. | C |
| BLU-10 | [[academy-l2-learning-continuity-and-media-recovery-v1.0|Level 2 boundary]] | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-08, CD-11, CD-23]] | Offer last saved position and eligible revisit; explain outage and preserve authorised reading where technically possible; warn about unsaved work without promising recovery. | C |
| COR-01 | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-02]] | Approved curriculum is primary; permitted general knowledge may explain but is not approved Academy policy. | C |
| COR-02 | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-01, TK-03]]; [[academy-content-learning-delivery-detailed-specification-v1.3|CD-07, CD-17]] | Current persona, user, programme and task scope are checked; eligible earlier material remains subject to entitlement and programme rules. | C |
| COR-03 | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-02, TK-04, TK-05]] | Distinguish curriculum, learner facts and uncertain analysis; acknowledge uncertainty and preserve order without silent curriculum changes. | C |
| COR-04 | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-01, CD-13, CD-15]]; [[academy-cross-system-service-contracts-v1.2|SC-07]] | Vault is authoring, not automatic runtime; publication separately governs source, programme, version and audio lineage. Actual production pipeline remains unselected. | C |
| COR-12 | [[academy-l2-formal-assessment-and-certification-v1.0|Level 2 boundary]] | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-03, TK-10]]; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-03, AF-04, AF-05]] | Protect keys and private guidance from ordinary Tutor retrieval; independently assigned authorised human decides, AI is advisory. | C |
| COR-13 | [[academy-l2-persona-denial-decision-and-recheck-v1.0|Level 2 boundary]] | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-06, SG-07]] | Every actual denial remains blocked and routes via Nex/Masterpod to Founder; related retry events are retained, unrelated requests kept separate and decisions scoped to the request. | C |
| BLU-11 | [[academy-l2-lesson-delivery-and-content-lineage-v1.0|Level 2 boundary]] | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-07, CD-24]]; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-01]] | Required/optional labels and page/audio not proving competence are covered. Explicit Continue alone not proving formal pass was not located in reviewed Level 3 clauses; Level 2 states it. Further comparison required. | U |
| COR-07 | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-03]]; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-04]] | Keys, private guidance and unrelated organisation records are protected; explicit ordinary-Tutor exclusion of internal governance and private chats requires further source comparison. Not a confirmed gap. | U |
| BLU-01 | [[academy-l2-lesson-learning-and-release-gate-clarification-v1.0|approved Level 2 clarification]] | [[academy-lesson-design-and-release-review-amendment-batch-v0.1|Proposed lesson review batch]]; [[academy-content-learning-delivery-detailed-specification-v1.3|CD-02, CD-15, CD-19]] already cover related requirements. Draft clarifies source-specific conditions; exact text awaits Founder review. | Existing detail is partial; proposed condition-level elaboration awaits review. | D |
| BLU-14 | [[academy-l2-lesson-learning-and-release-gate-clarification-v1.0|approved Level 2 clarification]] | [[academy-lesson-design-and-release-review-amendment-batch-v0.1|Proposed lesson review batch]]; [[academy-content-learning-delivery-detailed-specification-v1.3|CD-02, CD-15, CD-19]] already cover related requirements. Draft clarifies source-specific conditions; exact text awaits Founder review. | Existing detail is partial; proposed condition-level elaboration awaits review. | D |

## Reconciliation

BLU-05 overlaps LEA-02 and TUT-01 on sequencing and optional practice; BLU-09/10 overlap learner continuity and content lineage; COR-01–04 and COR-12 overlap Tutor retrieval and assessment privacy; COR-13 overlaps persona denial governance. Do not count overlapping groups as separate atomic requirements. COR-07 and BLU-11 need additional search, not speculative new files. Reviewed wording does not establish all Level 2 clauses, individual content release evidence or tests. The prior four-topic batch remains draft.

**Subsequent decision:** D-492 approved both exact batches and integrated them into controlled successor specifications. Group status is maintained in the [[academy-level3-grouped-coverage-inventory-v0.1|current inventory]]; the comparison rows above preserve the earlier review state.
