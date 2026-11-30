---
title: "Academy — Authorisation Level 2 requirement coverage review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-level2-completion-inventory-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-authorization-requirement-coverage-review-v0.1.md"
tags: [academy, architecture, level-2, review, requirement-coverage, draft]
---

# Authorisation — Level 2 coverage review

Working grouped comparison against [[academy-authorization-architecture-v1.2]]. Rows are **reviewer-defined groupings**, not atomic source requirements; they can contain multiple conditions and overlap other foundations. Source-to-Level-2 comparison is preliminary; finer-grained completeness and cross-foundation reconciliation are still required. A denotes a preliminary match to the named locked, Founder-approved Level 2 evidence at its stated scope; U denotes further verification, not a proven gap. An approved document does not establish that each subclause, role cell or later design is complete or implemented. Source text and later approved amendments remain authoritative; no permission, operational activity, test result or release is granted here.

| ID | Source | Requirement grouping | Level 2 evidence | Status |
|---|---|---|---|---|
| AUT-01 | §2 | Default-deny requires identity, action, scope, role, relationship, entitlement and conditions; explicit restrictions override grants. | [[academy-l2-scoped-authorisation-boundaries-v1.0|Level 2 boundary]] | A |
| AUT-02 | §2 | Persona, user and credential are distinct; read, advise, request and execute and each handoff require independent authorisation. | [[academy-l2-scoped-authorisation-boundaries-v1.0|Level 2 boundary]] | A |
| AUT-03 | §2.1–2.2 | Platform, organisation, cohort, assignment and own scopes are distinct; B2C and each sponsored organisation use separate accounts and records. | [[academy-l2-current-context-and-revocation-v1.0|Level 2 boundary]] | A |
| AUT-04 | §2.2 | Pooled infrastructure and shared content do not establish isolation; no dedicated infrastructure or hierarchy is mandated. | [[academy-l2-data-service-and-operational-boundaries-v1.0]]; [[academy-system-and-component-architecture-v1.1]] | A |
| AUT-05 | §2.3–2.5 | Unique associated addresses, two-address limit, independently verified A/B, active email and B2B organisational approval apply. | [[academy-l2-secondary-email-verification-and-recovery-v1.0|Level 2 boundary]] | A |
| AUT-06 | §2.4 | Secondary expires after 30 days inactivity; five-day reminder and active-address expiry notice; renewal grace is 15 days, not continued verification. | [[academy-l2-secondary-email-verification-and-recovery-v1.0|Level 2 boundary]] | A |
| AUT-07 | §2.5 | Recover via verified unexpired secondary only; additional checks govern replacing lost active email and reuse never transfers account records. | [[academy-l2-secondary-email-verification-and-recovery-v1.0|Level 2 boundary]] | A |
| AUT-08 | §3–4.1 | Platform governance matrix: verify each source role/action cell and its condition, including appointments, policies and audit access. | [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|approved explicit role/action matrix]]; [[academy-level2-authorisation-source-to-approved-matrix-verification-v0.1|source-to-Level-2 verification]] | A |
| AUT-09 | §4.2 | Platform operations/support matrix: verify each source role/action cell, scoped exceptions and limitations. | [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|approved explicit role/action matrix]]; [[academy-level2-authorisation-source-to-approved-matrix-verification-v0.1|source-to-Level-2 verification]] | A |
| AUT-10 | §4.3 | Organisation administration matrix: check each owner, admin, coordinator and other role cell, delegation and conditions. | [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|approved explicit role/action matrix]]; [[academy-level2-authorisation-source-to-approved-matrix-verification-v0.1|source-to-Level-2 verification]] | A |
| AUT-11 | §4.4 | Learner information/reporting matrix: check each role cell and distinctions between own, assigned, sponsor-visible and private information. | [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|approved explicit role/action matrix]]; [[academy-level2-authorisation-source-to-approved-matrix-verification-v0.1|source-to-Level-2 verification]] | A |
| AUT-12 | §4.5 | Teaching and assessment matrix: check each role cell, formal assessor assignment versus learner-own and faculty access, certificate authority and self-assessment restriction. | [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|approved explicit role/action matrix]]; [[academy-level2-authorisation-source-to-approved-matrix-verification-v0.1|source-to-Level-2 verification]] | A |
| AUT-13 | §4.6 | Entitlement/payment/seat matrix: check each role/action cell including complimentary access, overrides and suspension/restoration. | [[academy-l2-authorisation-exact-source-matrix-boundary-v1.0|approved explicit role/action matrix]]; [[academy-level2-authorisation-source-to-approved-matrix-verification-v0.1|source-to-Level-2 verification]] | A |
| AUT-14 | §5.1–2 | One learner seat may carry AG or AG+FDE; verification/payment precede invitations, which reserve one seat for seven days with fresh checks on resend. | [[academy-l2-organisation-seats-and-entitlements-v1.0|Level 2 boundary]] | A |
| AUT-15 | §5.1 | Per-request 25/26 learner-seat threshold and organisation quote/payment verification are separate from access or invitation. | [[academy-l2-organisation-seat-quote-and-payment-verification-v1.0|approved Level 2 evidence]] | A |
| AUT-16 | §5.3–4 | Programme removal and credit use paid-content-weighted thresholds, programme-specific credits and seat/entitlement distinctions. | [[academy-l2-organisation-seats-and-entitlements-v1.0|Level 2 boundary]] | A |
| AUT-17 | §5.5 | Suspension and restoration do not themselves constitute removal, credits or automatically pause the programme period. | [[academy-l2-paid-programme-start-validity-and-expiry-v1.0|Level 2 boundary]] | A |
| AUT-18 | §5.6–7 | Progress corrections are authorised and traceable; users can see prescribed programme information; disputes receive human review, not automatic refund. | [[academy-l2-progress-disclosure-and-correction-v1.0|approved Level 2 evidence]]; [[academy-l2-support-disclosure-and-human-review-v1.0|approved Level 2 evidence]] | A |
| AUT-19 | §6 | AI cannot self-grant access or certify; every actual persona denial remains blocked and routes to Founder with independent rechecks. | [[academy-l2-persona-denial-decision-and-recheck-v1.0|Level 2 boundary]] | A |
| AUT-20 | §7–8 | Protect sensitive support, privileged and emergency access; trace appropriate reasons and actions; no self-grant or self-assessment. | [[academy-l2-scoped-authorisation-boundaries-v1.0|Level 2 boundary]] | A |
| AUT-21 | §7–9 | Negative and cross-boundary verification, role cells, timing, exception and policy/legal decisions remain open; no implemented enforcement is asserted. | [[academy-l2-scoped-authorisation-boundaries-v1.0|Level 2 boundary]] | A |

## Working counts

| Measure | Count |
|---|---:|
| Reviewer-defined grouped concerns | 21 |
| Preliminary approved coverage matches | 21 |
| Further verification needed | 0 |
| Missing | Not established |
| Needs change | Not established |

These are a preliminary grouping and match count, not an authoritative inventory of atomic requirements. U rows, embedded subclauses, later decisions, and cross-foundation duplication require follow-up. The cited evidence is not necessarily the only applicable Level 2 document. An open later-layer policy or decision is not automatically a missing Level 2 architecture. No draft is promoted and no implementation, testing or legal review is implied.

**Detailed checks in progress:** [[academy-level2-authorisation-platform-role-cell-check-v0.1|Platform]] and [[academy-level2-authorisation-organisation-role-cell-check-v0.1|organisation administration]] compare 31 actions and 124 source cells. Further checks cover [[academy-level2-authorisation-learner-information-cell-check-v0.1|learner information]], [[academy-level2-authorisation-teaching-assessment-cell-check-v0.1|teaching/assessment]] and [[academy-level2-authorisation-entitlement-cell-check-v0.1|entitlements]]: 28 actions and 148 cells. Across all 59 actions, some Level 2 wording defers exact role distinctions to the source, the newly approved explicit matrix reproduces all source cells and their conditions and supplies the Level 2 action boundary; downstream design/code equivalence is not demonstrated.

**Matrix limitation:** the six matrix groupings are not 272 separately verified cells. [[academy-level2-authorisation-role-cell-reconciliation-v0.1|The existing 272-cell transcription]] is not semantic comparison or proof of downstream equivalence. The approved Authorisation view amendment is separately controlled; source role cells remain authoritative.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Began source-to-Level-2 grouped coverage review; finer-grained and unresolved comparisons remain open. |
| v0.1 | 2026-11-23 | Compared selected outstanding groupings to named approved Level 2 text; atomic and cross-source verification remains open. |
| v0.1 | 2026-11-23 | Mapped AUT-18 to approved evidence after direct grouped comparison; individual conditions remain subject to finer-grained review. |
| v0.1 | 2026-11-23 | Linked action-by-action platform and organisation matrix checks; full downstream role-cell equivalence remains open. |
| v0.1 | 2026-11-23 | Linked comparisons of remaining learner-information, teaching/assessment and entitlement source role cells. |
| v0.1 | 2026-11-23 | Updated grouped comparison; detailed limits and other dispositions are recorded in [[academy-level2-remaining-nineteen-group-disposition-v0.1]]. |
| v0.1 | 2026-11-23 | Compared all source action cells and conditions to the approved D-490 explicit Level 2 matrix; downstream semantic equivalence remains open. |
