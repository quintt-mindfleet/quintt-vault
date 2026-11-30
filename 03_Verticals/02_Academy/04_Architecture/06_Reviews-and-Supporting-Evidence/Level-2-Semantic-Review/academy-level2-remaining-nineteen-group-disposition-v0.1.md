---
title: "Academy — Remaining nineteen Level 2 group dispositions"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-level2-nine-foundation-coverage-baseline-v0.1]]", "[[academy-level2-targeted-coverage-checks-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-remaining-nineteen-group-disposition-v0.1.md"
tags: [academy, architecture, level-2, verification, draft]
---

# Remaining nineteen grouped concerns — disposition

This records a comparison and a disposition for each of the 19 previously U groups, **not completion of all Level 1 clauses**. The 165 prior A groups remain preliminary and are not independently reverified here. All 59 authorisation action rows and 272 transcribed cells were compared with the named approved Level 2 action boundaries; this does not establish equivalence in every consuming specification or implementation. No access control, release or test is performed.

Outcomes for this 19-group subset are mutually exclusive: **A** = grouped match to approved Level 2 at stated scope (not proof of atomic completeness); **D** = partial approved coverage, with a source-derived draft clarification awaiting Founder approval; **P** = comparison identifies partial/source-dependent coverage or unresolved independent condition; no full match asserted. P is not necessarily a missing document. One D draft can address more than one group; these counts are not unique requirements or document counts. The historic baseline A/U categorisation retains D/P in U pending approval or further resolution. Open later policy choices alone are not gaps.

| ID | Outcome | Source | Evidence / proposed amendment | Finding and remaining limit |
|---|---|---|---|---|
| AUT-04 | A | [[academy-authorization-architecture-v1.2|§2.2]] | [[academy-l2-data-service-and-operational-boundaries-v1.0]]; [[academy-system-and-component-architecture-v1.1]] | Shared infrastructure does not share records/authority; logical design requires independently enforced, tested isolation; dedicated topology and consumer representation are not selected. |
| AUT-08 | A | [[academy-authorization-architecture-v1.2|§§3–4.1]] | [[academy-level2-authorisation-platform-role-cell-check-v0.1]] | 10 actions/40 cells compared; some role distinctions are stated only through binding reference to source. No direct action-row contradiction identified; full downstream equivalence remains unchecked. [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|Approved explicit matrix]] and [[academy-level2-authorisation-downstream-action-check-v0.1|59-action downstream evidence check]] support source-to-Level-2 matching; independent downstream equivalence remains open. |
| AUT-09 | A | [[academy-authorization-architecture-v1.2|§4.2]] | [[academy-level2-authorisation-platform-role-cell-check-v0.1]] | 7 actions/28 cells compared; source-dependent cells and conditions remain; sensitive support has separate privacy/legal conditions. [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|Approved explicit matrix]] and [[academy-level2-authorisation-downstream-action-check-v0.1|59-action downstream evidence check]] support source-to-Level-2 matching; independent downstream equivalence remains open. |
| AUT-10 | A | [[academy-authorization-architecture-v1.2|§4.3]] | [[academy-level2-authorisation-organisation-role-cell-check-v0.1]] | 14 actions/56 cells compared; some distinctions require exact source reference. Ownership replacement and delegation policy remain open. [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|Approved explicit matrix]] and [[academy-level2-authorisation-downstream-action-check-v0.1|59-action downstream evidence check]] support source-to-Level-2 matching; independent downstream equivalence remains open. |
| AUT-11 | A | [[academy-authorization-architecture-v1.2|§4.4]] | [[academy-level2-authorisation-learner-information-cell-check-v0.1]] | 8 actions/48 cells compared; one action restates roles and others depend partly on source. Sponsor reports do not disclose protected evidence by default. [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|Approved explicit matrix]] and [[academy-level2-authorisation-downstream-action-check-v0.1|59-action downstream evidence check]] support source-to-Level-2 matching; independent downstream equivalence remains open. |
| AUT-12 | A | [[academy-authorization-architecture-v1.2|§4.5]] | [[academy-level2-authorisation-teaching-assessment-cell-check-v0.1]] | 10 actions/30 cells compared; 9 rows restate distinctions and one depends partly on source. Self-assessment is denied and separate assessor assignment applies. [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|Approved explicit matrix]] and [[academy-level2-authorisation-downstream-action-check-v0.1|59-action downstream evidence check]] support source-to-Level-2 matching; independent downstream equivalence remains open. |
| AUT-13 | A | [[academy-authorization-architecture-v1.2|§4.6]] | [[academy-level2-authorisation-entitlement-cell-check-v0.1]] | 10 actions/70 cells compared; all rows rely on the original matrix for at least one exact role distinction. Complimentary access and overrides remain distinct. [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|Approved explicit matrix]] and [[academy-level2-authorisation-downstream-action-check-v0.1|59-action downstream evidence check]] support source-to-Level-2 matching; independent downstream equivalence remains open. |
| BLU-01 | A | [[academy-lesson-experience-and-content-blueprint-v1.1|§2]] | [[academy-l2-lesson-learning-and-release-gate-clarification-v1.0]] | Approved action boundaries cover order and broad quality; approved clarification explicitly adds purposeful learning cycles, meaningful problems and accessible alternatives without screen inflation. |
| BLU-06 | A | [[academy-lesson-experience-and-content-blueprint-v1.1|§§7–8]] | [[academy-l2-illustrative-ag-and-fde-example-boundary-v1.0]] | Fictional, illustrative AG example and separately authorised FDE practice are explicitly addressed in a approved clarification; approved at stated scope (D-490). |
| BLU-14 | A | [[academy-lesson-experience-and-content-blueprint-v1.1|§12]] | [[academy-l2-lesson-learning-and-release-gate-clarification-v1.0]] | Existing quality and release checks partially match; approved clarification identifies six gate categories and limits of automation, at stated scope (D-490). |
| BLU-15 | A | [[academy-lesson-experience-and-content-blueprint-v1.1|§§13–14]] | [[academy-l2-learning-continuity-and-media-recovery-v1.0]]; [[academy-l2-ordered-lesson-content-boundaries-v1.0]]; [[academy-l2-programme-content-change-and-localisation-v1.0]] | Continuity and recovery are assigned; accessibility, non-AI alternatives, version transitions and technical contract decisions remain open, as the source allows. No database or implementation is authorised. |
| COR-05 | A | [[academy-corpus-and-persona-knowledge-boundary-v1.1|§§1–2]] | [[academy-l2-corpus-model-weight-authority-boundary-v1.0]] | Training, automatic import and provider selection are restricted in approved boundaries; approved clarification explicitly preserves the source non-authorisation of model-weight modification. |
| COR-18 | A | [[academy-corpus-and-persona-knowledge-boundary-v1.1|§4]] | [[academy-level2-targeted-coverage-checks-v0.1|item-by-item mapping]] | Every listed open-work theme is assigned to an approved Level 2 boundary or remains a later decision, with D-435/D-436 legacy applicability noted; no operational, legal or release gate is asserted complete. |
| PER-07 | A | [[academy-persona-foundation-architecture-v1.0|§1]] | [[academy-l2-persona-vision-and-legacy-source-boundary-v1.0]] | Approved lifecycle identifies broader vision; approved clarification explicitly addresses legacy-directory status and no automatic persona mapping. |
| PRO-04 | A | [[academy-programme-and-content-architecture-v1.3|§2]] | [[academy-l2-real-case-verification-and-approval-v1.0]] | Approved release path includes source, rights and review; the approved clarification explicitly checks facts, measurement, permissions, confidentiality and appropriate anonymisation before real-case teaching/public use. |
| PRO-05 | A | [[academy-programme-and-content-architecture-v1.3|§3]]; [[academy-lesson-experience-and-content-blueprint-v1.1|§3]] | [[academy-l2-fde-unit-and-programme-structure-clarification-v1.0]] | Both foundations say FDE uses units within modules; existing Level 2 says FDE may have units, potentially weakening the approved relationship. Draft clarifies without imposing FDE units on AG. |
| ASS-12 | A | [[academy-assessment-and-certification-architecture-v1.2|§8]] | [[academy-l2-assessment-review-window-and-delay-v1.0]]; [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]] | Existing Level 2 addresses delay notices and learner copy but not an explicitly shown expected review window in checked paths. Approved clarification adds that handoff without inventing a duration. |
| TUT-02 | A | [[academy-tutor-architecture-v1.2|§3]] | [[academy-l2-learner-in-lesson-prompt-preference-v1.0]] | Existing approach-selection and optional email reminders do not expressly cover reducing or turning off in-lesson prompts while preserving required sessions and essential notices. Approved clarification addresses the distinction. |
| LEA-03 | A | [[academy-learning-experience-architecture-v1.2|§4]] | [[academy-l2-tutor-teaching-and-context-v1.0]]; [[academy-l2-reviewed-learning-session-evidence-v1.0]] | AI identity and learner choice of approach are explicit; evidence is separated from revisable AI observations and uncertainty, not diagnosis. Specific in-lesson prompt reduction is separately addressed as TUT-02. |

## Grouped working status by foundation

A includes previously preliminary matches, not newly audited atomic requirements. All 19 now have grouped approved Level 2 matches; approval does not establish implementation or downstream equivalence. Unique requirements and individual subclause equivalence remain unestablished.

| Foundation | Groups | Preliminary approved match (A) | Draft awaiting approval (D) | Partial / source-dependent (P) |
|---|---:|---:|---:|---:|
| Operating | 37 | 37 | 0 | 0 |
| Authorisation | 21 | 21 | 0 | 0 |
| Persona | 25 | 25 | 0 | 0 |
| Learning | 20 | 20 | 0 | 0 |
| Programme | 15 | 15 | 0 | 0 |
| Assessment | 17 | 17 | 0 | 0 |
| Tutor | 16 | 16 | 0 | 0 |
| Corpus | 18 | 18 | 0 | 0 |
| Blueprint | 15 | 15 | 0 | 0 |
| **Total** | **184** | **184** | **0** | **0** |

## Reconciliation and next decisions

- Shared underlying concerns are deliberately **not added as unique requirements**: TUT-02's specific optional-prompt control relates to LEA-03's broader engagement choice; PRO-05 shares FDE unit structure with Blueprint §3; BLU-01/14 share lesson design and release reviews; PRO-04 connects real-case evidence to the same content release process. Authorisation cells are counted once by their source action/role, not added to grouped totals.
- Eight targeted architecture clarifications addressing nine groups and the exact-matrix architecture were Founder-approved at stated scope under D-490. The matrix supports Level 1-to-Level 2 matching of the six Authorisation groups but does not establish independent downstream equivalence. Locked sources remain preserved. Any required release, legal/security review, technical contracts, implementation and testing remain separate.
- All six Authorisation groups have an explicit approved Level 2 restatement of each source cell and condition plus existing action-boundary mappings. Some individual downstream specifications continue to be source-dependent and have not been exhaustively reconciled; do not describe them as independently equivalent or implemented.
- The nineteen A group matches do not prove every subclause in all nine foundations. Previously published A remains preliminary. The complete atomic, de-duplicated status and missing-document totals are not established by this register.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Recorded all 19 grouped comparisons and five initial proposed clarifications, explicitly retaining unresolved and approval gates. |
| v0.1 | 2026-11-23 | Mapped remaining corpus open work; proposed four further source clarifications and recorded comparison of cited downstream authorisation requirements. |
| v0.1 | 2026-11-23 | Recorded D-490 approval and updated nine matched groups; six Authorisation groups remain under review. |
| v0.1 | 2026-11-23 | Completed source-to-approved-Level-2 matrix comparison for six Authorisation groups; retained explicit downstream equivalence limitations. |
