---
title: "Academy — Foundational Architecture Coverage Audit"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related:
  - "[[academy-foundational-architecture-inventory-and-gap-assessment-v1.0]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.2-superseded-2026-11-23]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23]]"
  - "[[academy-foundation-batch-source-review-v0.1]]"
  - "[[academy-operating-architecture-v0.1-archived-2026-11-23]]"
  - "[[academy-persona-foundation-architecture-v0.1-archived-2026-11-23]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-foundational-architecture-coverage-audit-v0.1.md"
tags: [academy, pmo, architecture, coverage, reconciliation, draft]
---

# Academy — Foundational Architecture Coverage Audit

> **Draft coverage assessment, not a completion gate or independent compliance review.** The Founder requested verification of the Architecture folder while reviewing the two new foundation drafts. This assessment compares current folder files against the approved product scope and selected adjacent authorities. It does not approve PR #544's drafts, alter locked sources, establish that every programme and legacy document was audited, or authorise system/component design, development or release.


**Later status:** The Founder subsequently approved [[academy-operating-architecture-v1.0-superseded-2026-11-23|Operating Architecture v1.0]] and [[academy-persona-foundation-architecture-v1.0|Persona Foundation v1.0]]. The analysis below is a historical draft snapshot; its reconciliation findings and the A11 gate remain open until separately addressed.


**Subsequent controlled change:** The Founder approved the [[academy-ag-completion-before-fde-study-amendment-proposal-v0.1|AG-before-FDE amendment]], incorporated in revised locked sources. Verified full AG completion gates FDE study beyond the first two free preview lessons; verification implementation and unrelated reconciliation remain open. Earlier AG/FDE findings and options below are historical.

## 1. Verdict and method

**The folder contains substantial approved domain foundations, but the complete Academy-level foundational architecture set is not yet ready to be declared complete.** The cross-Academy operating architecture and shared persona architecture are drafts awaiting Founder review. There are material source-reconciliation questions and portions of Academy scope whose foundation is distributed across documents outside the folder, so a folder-only document count would be misleading.

This assessment inventories `04_Architecture` root files and the `Approved-Proposals` subfolder, then compares their stated scope and selected clauses with [[academy-product-scope-and-first-release-boundary-v0.2-superseded-2026-11-23|Product Scope v0.2]], [[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23|Governance Requirements]], approved journeys, [[academy-foundation-batch-source-review-v0.1|batch source review]] and [[academy-persona-authorization-governance-source-review-v0.1|persona source review]]. It is a conceptual-coverage review, not proof of correct implementation, a complete source-by-source audit of every programme/FQP lesson or historical ADR, a legal/security opinion or a readiness test. “Covered” below means a relevant approved source addresses the subject at the foundation level, **not** that all details or reconciliation are finished.

## 2. What is actually in the folder

At this assessment, the root contains **14 Markdown files**:

- **Six locked architecture/boundary documents:** [[academy-authorization-architecture-v1.1-superseded-2026-11-23|Authorization]], [[academy-learning-experience-architecture-v1.1-superseded-2026-11-23|Learning Experience]], [[academy-tutor-architecture-v1.1-superseded-2026-11-23|Tutor]], [[academy-programme-and-content-architecture-v1.1-superseded-2026-11-23|Programme and Content]], [[academy-assessment-and-certification-architecture-v1.1-superseded-2026-11-23|Assessment and Certification]], and [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus and Persona Knowledge Boundary]].
- **Two locked related foundations/decisions:** [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Experience and Content Blueprint]] and [[academy-lesson-and-tutor-delivery-decision-v1.1|Lesson and Tutor Delivery Decision]]. They are not automatically two additional new architecture projects.
- **One locked starting register:** [[academy-architecture-reconciliation-register-v0.1|Architecture Reconciliation Register]], a historical starting point—not proof reconciliation is complete.
- **Five drafts:** [[academy-operating-architecture-v0.1-archived-2026-11-23|Academy Operating Architecture]], [[academy-persona-foundation-architecture-v0.1-archived-2026-11-23|Persona Foundation Architecture]], [[academy-persona-function-interaction-matrix-v0.1|Persona–Function Interaction Matrix]], [[academy-persona-authorization-governance-source-review-v0.1|Authorization and Governance Source Review]], and [[academy-foundation-batch-source-review-v0.1|Foundation Batch Source Review]]. Only the first two are the currently proposed new foundational architectures; the other three are a matrix and analysis, not extra approved foundations.

The **nine files** in `Approved-Proposals/` preserve approved amendments after incorporation; they are historical approval records, not nine outstanding architectures. The [[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23|locked Governance Requirements]] and [[academy-product-scope-and-first-release-boundary-v0.2-superseded-2026-11-23|locked Product Scope]] live outside `04_Architecture` but are relevant authorities. There is no requirement to move or rename them merely to improve folder coverage.

## 3. Academy-level domain coverage

| Academy domain | Relevant coverage | Assessment and outstanding foundation question |
|---|---|---|
| Academy-wide operating model, ownership and domain relationships | [[academy-product-definition-and-vision-v0.2|Vision]], Scope v0.2; [[academy-operating-architecture-v0.1-archived-2026-11-23|Operating Architecture draft]] | **Draft foundation, not yet accepted.** Review whether the draft adequately connects all domains and human/AI responsibilities without duplicating locked authorities. |
| Identity, B2C/B2B, organisation scope and access | Authorization v1.1 §§2–4; Scope v0.2 §3 | **Approved foundation exists; targeted reconciliation needed.** Persona identities, tools, handoffs and existing human exceptions need source-level comparison. Detailed authentication, account recovery and controls are later work. |
| Sponsorship, seats, entitlements, invitations and credits | Authorization v1.1 §§4.6–5; Scope v0.2 §§4–5 | **Substantive approved coverage exists.** One learner seat can carry multiple programme entitlements; credits are programme-specific. Scope contains older wording that bundled-seat accounting “must be reconciled” even though Authorization v1.1 now records the approved direction. Verify contextual update through controlled amendment; finance values, lifecycle mechanics and payment policies remain open rather than automatically requiring a new foundation. |
| Programme ownership, curriculum and content | Programme and Content v1.1 §§2–8; Corpus Boundary v1.1 | **Approved foundation exists; one material source difference.** Scope §4.2 leaves AG completion as an FDE learning prerequisite open, whereas Programme and Content §2 says it is not a general prerequisite. Seek Founder direction on controlled reconciliation; do not confuse this with AG FQP study. |
| Learner journey, teaching and prepared audio | Learning Experience v1.1; Tutor v1.1; Lesson Blueprint and Delivery Decision v1.1 | **Approved foundation and delivery direction exist.** Orbi must not bypass free-lesson Tutor exclusion; persona handoffs need reconciliation. Audio production, provider rights, accessibility and technical delivery remain later evidence/design, not proof of a missing foundation. |
| Practice, formal assessment, evidence and certificates | Assessment and Certification v1.1 §§3–9; Scope v0.2 §8 | **Approved foundation exists.** Review persona assistance and data sharing against disclosed assessment rules, assigned independent human decision, challenge and certificate boundaries. Operational procedures and retention are open. |
| Faculty, assessor and FQP qualification | Scope v0.2 §6; Authorization v1.1 §4.5; assessment architecture and approved programme/FQP sources | **Foundational direction is distributed across approved sources, including outside the folder.** Operating draft maps responsibility but does not replace programme-specific FQP sources. Check experienced-entry FDE pre-check, AG FQP study verification, qualification versus assignment and reviewer capacity. Decide whether the operating foundation needs more conceptual detail after source review; do not assume a standalone faculty architecture is required. |
| Personas, AI authority and cross-vertical collaboration | Scope v0.2 §9.1; Corpus Boundary v1.1; [[academy-persona-foundation-architecture-v0.1-archived-2026-11-23|Persona Foundation draft]] | **Direction approved; detailed foundation still draft.** Review distinct identities, human reviewer, independent permissions, bounded handoffs, denial review and kill-switch principles. The draft matrix is not an approved grant. |
| Support, human escalation and Ethics | Scope v0.2 §9.1; Governance Requirements §§4–5; Authorization v1.1 §4.2 | **Approved directions across sources; reconciliation required.** Distinguish existing human support exceptions from Founder decisions on denied persona requests, and advisory Pris from enforcement. Whether a separate support/ethics foundation is needed remains conditional—not established. |
| Privacy, security, audit and incidents | Governance Requirements §§3–9; Authorization v1.1 §§7–8; Scope v0.2 §9.1 | **Governance foundation exists outside the folder; persona-specific coverage needs review.** Minimise interaction events without blanket private-chat recording. Legal basis, retention, incident operations and specialist review remain open; these do not automatically mean a new foundational architecture is required. |
| Cross-vertical relationship and knowledge boundary | Corpus Boundary v1.1; Scope v0.2; Operating and Persona Foundation drafts | **Boundary approved in part; integrated foundations still draft.** Academy is the first vertical, not blanket authority over future MindFleet or Campus. Review draft separation of shared principles from vertical-specific permissions. |
| User experience, accessibility and continuity | [[academy-user-experience-and-journeys-v0.1-superseded-2026-11-23|Approved journeys]]; learning, lesson/delivery and governance sources | **Conceptual coverage is distributed.** Review whether Academy Operating Architecture adequately maps the human journey, supported devices, continuity and accessibility obligations; interface specification and acceptance tests belong later. |

## 4. Material items before closing the foundation layer

1. **Founder review:** neither new foundation is approved. Review each separately, including whether the Academy-wide map is sufficiently complete; approval of a batch does not automatically approve unrelated matrix, source review or amendments.
2. **FDE prerequisite:** reconcile the approved Scope v0.2 §4.2 open statement with Programme and Content v1.1 §2's “not a general prerequisite” statement through an explicit Founder decision and controlled amendment. The AG + FDE purchase bundle and AG FQP study gate are separate questions.
3. **Persona authorization and governance:** finish clause-level review of Orbi/Pris/Nex, human support exceptions versus all-denial Founder review, scoped trace access and pause authority. Propose only necessary changes to locked sources; draft reviews are not amendments.
4. **Historical status wording:** check stale reconciliation statements in Scope v0.2 (bundled-seat and AG FQP notes), Learning, Tutor, Programme and Content, and Assessment sources against the approved Authorization v1.1 and AG FQP study-gate amendment. Preserve history and seek controlled amendments for substantive locked-source corrections; do not treat old notes as proof that an approved change did not happen.
5. **Future authority and technical boundaries:** individually reconcile locked historical [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]], [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]], [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] and applicable inherited canon before relevant technical decisions. Past specific technology mandates and current open production choices cannot be silently treated as identical or superseded.
6. **Cross-domain conceptual gaps:** assess whether the operating draft sufficiently maps faculty/FQP, B2B organisation lifecycle, entitlement/payment decisions, support, privacy, accessibility and continuity. Avoid creating standalone foundations merely because later specifications or operations need greater detail. Decide any genuine additional foundation with the Founder.
7. **Acceptance gate and evidence:** agree what constitutes foundation completion and how open decisions are handled before A11. Specifications, data/contracts, system components and operational evidence remain later stages; security/privacy/legal reviews and release gates still apply.

## 5. Recommendation and limits

Keep the present **two new foundational architecture drafts as the working candidates**, not as proof of a final count. Complete the targeted source reconciliations and review of the Academy-wide map. If that review uncovers an unowned conceptual boundary, bring a specific additional foundation proposal to the Founder; otherwise extend the appropriate existing source through controlled amendment or place implementation detail in its later PMO layer. Do not proceed to A11 merely because all 14 folder files have been counted.

No document, source, programme, proposal or repository has been renamed or moved as a result of this audit. No architecture, matrix, implementation, production system, model provider, legal conclusion or release is approved by it.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Prepared a focused Academy-level foundation coverage audit and identified draft, reconciliation and later-layer boundaries for Founder review. |
| v0.1 | 2026-11-23 | Added later foundation-approval status; preserved the analysis as a historical snapshot. |
| v0.1 | 2026-11-23 | Added later AG-before-FDE controlled amendment status; historical analysis retained. |
