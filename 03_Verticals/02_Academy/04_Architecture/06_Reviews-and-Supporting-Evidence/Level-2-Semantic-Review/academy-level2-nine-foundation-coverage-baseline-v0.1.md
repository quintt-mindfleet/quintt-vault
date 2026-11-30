---
title: "Academy — Nine foundational architectures Level 2 coverage working baseline"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related: ["[[academy-level2-completion-inventory-v0.1]]", "[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-nine-foundation-coverage-baseline-v0.1.md"
tags: [academy, architecture, level-2, coverage, baseline, draft]
---

# Nine foundational architectures — Level 2 coverage working baseline

This is a **provisional first-pass review baseline**, not the final requirement inventory requested by the Founder. Each review lists reviewer-defined grouped concerns against source sections and candidate approved Level 2 evidence. A grouping may contain several requirements; open subclauses and later decisions require further semantic review. Different foundation rows may address the same requirement, and one approved Level 2 file can cover many rows and foundations. Do not sum these rows as unique requirements or use them to calculate a completion percentage.

A = a preliminary match to approved Level 2 architecture at stated scope, not proof of implementation or exhaustive semantic equivalence. U = further verification needed. A and U partition only the current grouping list; they are not approved/draft/missing/change counts for every individual source requirement. In particular **draft awaiting approval, missing, and needing change are not yet established**, not zero. These reviews are themselves drafts; creating them is not Founder approval, implementation or an assessment that readiness gates are passed.

| Foundation | Working grouped concerns | Preliminary approved coverage matches (A) | Further verification (U) | Draft-only, missing and change counts |
|---|---:|---:|---:|---|
| [[academy-level2-operating-requirement-coverage-review-v0.1|Operating]] | 37 | 37 | 0 | Not established |
| [[academy-level2-authorization-requirement-coverage-review-v0.1|Authorisation]] | 21 | 21 | 0 | Not established |
| [[academy-level2-persona-requirement-coverage-review-v0.1|Persona Foundation]] | 25 | 25 | 0 | Not established |
| [[academy-level2-learning-requirement-coverage-review-v0.1|Learning Experience]] | 20 | 20 | 0 | Not established |
| [[academy-level2-programme-requirement-coverage-review-v0.1|Programme and Content]] | 15 | 15 | 0 | Not established |
| [[academy-level2-assessment-requirement-coverage-review-v0.1|Assessment and Certification]] | 17 | 17 | 0 | Not established |
| [[academy-level2-tutor-requirement-coverage-review-v0.1|Tutor]] | 16 | 16 | 0 | Not established |
| [[academy-level2-corpus-requirement-coverage-review-v0.1|Corpus and Persona Knowledge Boundary]] | 18 | 18 | 0 | Not established |
| [[academy-level2-blueprint-requirement-coverage-review-v0.1|Lesson Experience and Content Blueprint]] | 15 | 15 | 0 | Not established |

[[academy-level2-targeted-coverage-checks-v0.1|Targeted checks]] document the follow-up evidence for 32 previously unverified groups; the counts remain preliminary and do not establish subclause completeness.

**Authorisation detail:** [[academy-level2-authorisation-platform-role-cell-check-v0.1|Platform matrix check]] compares 17 actions / 68 cells; [[academy-level2-authorisation-organisation-role-cell-check-v0.1|organisation administration check]] compares 14 actions / 56 cells. They distinguish explicit role restatements from source-dependent references; they do not prove downstream enforcement. The remaining source matrices are compared in [[academy-level2-authorisation-learner-information-cell-check-v0.1|learner-information]], [[academy-level2-authorisation-teaching-assessment-cell-check-v0.1|teaching and assessment]] and [[academy-level2-authorisation-entitlement-cell-check-v0.1|entitlement]] checks: 28 actions / 148 cells. All 59 actions / 272 source cells have now been compared to the named Level 2 action documents; source-dependent role distinctions and downstream semantic comparisons remain incomplete. The approved explicit source-cell/action matrix now supplies Level 2 counterparts for the source cells; full independent downstream semantic equivalence remains unverified.

**Latest disposition:** [[academy-level2-remaining-nineteen-group-disposition-v0.1|All 19 previously unverified groups]] now have grouped approved Level 2 matches. Six Authorisation groups match through the approved, explicit source-cell/action matrix and [[academy-level2-authorisation-source-to-approved-matrix-verification-v0.1|cell-by-cell verification]], not merely through source incorporation. Full downstream semantic equivalence and the fine-grained audit of the earlier 165 preliminary matches remain open.

## Work required before a dependable baseline

1. Split grouped rows wherever a condition, actor, exception, timing or safeguard has an independent outcome; inventory every applicable Level 1 clause, not only representative statements. Confirm the unit-of-count and exclusions consistently across all nine foundations.
2. Compare each unit semantically with actual approved Level 2 wording, including scope, actor, conditions and failure paths. Use distinct statuses: approved covered, draft awaiting approval, change needed, missing or not yet verified. Track conflicts or evidence requiring controlled decisions; do not count later-layer policy choices as missing Level 2 by default.
3. Reconcile cross-architecture requirements with links to the same underlying requirement and each source location, without collapsing materially different conditions. A shared source or Level 2 file is not automatically proof of equivalence. Reconcile the 272 authorisation matrix cells against downstream meaning; transcription alone is not verification.
4. Give the Founder the requested per-foundation table and separately de-duplicated totals **only after** these steps; retain the evidence trail and report any unverified cells. Do not claim a complete baseline merely because all nine have draft reviews.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Linked nine preliminary grouped reviews; documented outstanding semantic, clause-level and cross-architecture reconciliation. |
| v0.1 | 2026-11-23 | Updated grouped Operating and Corpus working counts after six targeted comparisons; full verification remains open. |
| v0.1 | 2026-11-23 | Updated grouped counts after evidence-linked targeted checks; fine-grained and cross-foundation verification remain open. |
| v0.1 | 2026-11-23 | Linked seven additional grouped coverage checks; role-cell and atomic verification remain open. |
| v0.1 | 2026-11-23 | Linked platform and organisation action-by-action role-cell comparisons; full equivalence and implementation remain open. |
| v0.1 | 2026-11-23 | Compared remaining authorisation source matrices to Level 2 action wording; downstream semantic equivalence remains open. |
| v0.1 | 2026-11-23 | Linked nineteen-group comparison and five drafts; retained draft and partial concerns in U. |
| v0.1 | 2026-11-23 | Mapped COR-18 open work and linked the next four draft clarifications; Authorisation downstream equivalence and approvals remain open. |
| v0.1 | 2026-11-23 | Recorded D-490 approval of nine clarifications and updated grouped counts; Authorisation semantic review remains open. |
| v0.1 | 2026-11-23 | Mapped all six Authorisation groups to explicit approved Level 2 source-cell equivalents; downstream verification remains open. |
