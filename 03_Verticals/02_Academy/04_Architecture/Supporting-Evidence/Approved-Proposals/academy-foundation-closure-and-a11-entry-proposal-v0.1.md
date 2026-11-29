---
title: "Academy — Foundation Closure and A11 Entry Proposal"
type: vertical-kb
status: archived
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-foundational-architecture-inventory-and-gap-assessment-v1.0]]"
  - "[[academy-foundational-architecture-coverage-audit-v0.1]]"
  - "[[academy-operating-architecture-v1.1]]"
  - "[[academy-persona-foundation-architecture-v1.0]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.2-superseded-2026-11-23]]"
  - "[[academy-foundation-reconciliation-batch-proposal-v0.1]]"
  - "[[academy-ag-completion-before-fde-study-amendment-proposal-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/Approved-Proposals/academy-foundation-closure-and-a11-entry-proposal-v0.1.md"
tags: [academy, architecture, foundations, reconciliation, a11, draft]
---

# Academy — Foundation Closure and A11 Entry Proposal

> **Founder-approved closure decision package, archived after the approved status corrections were incorporated.** The Founder wants to complete foundation authoring and move to A11. This focused review distinguishes foundation-level work from later system design and release evidence, proposes targeted corrections of stale status notes, and recommends a bounded way forward. The approved corrections are incorporated into controlled source versions. The Founder accepted foundation coverage for A11 entry subject to those corrections. Historical technical ADRs remain individually binding or unresolved pending controlled review; no service selection, implementation or release is authorised.

## 1. Executive recommendation

**Do not create another foundation merely to complete the folder.** The two planned cross-domain foundations are approved, and substantive domain foundations exist. On the evidence reviewed below, no further standalone foundation is presently demonstrated as necessary. Recommend the Founder accept the foundation-level coverage and authorise **A11 conceptual system/component authoring after approval and controlled incorporation of the narrow historical-status corrections in §3**. This is an acceptance recommendation, not an assertion that every source, legal obligation or operational detail has been exhaustively reviewed.

A11 may map responsibilities, trust boundaries, identity, permitted interactions and failure paths without treating an unresolved historical ADR as cancelled or selecting a production product. Resolve the relevant ADR and inherited canon **before any A11 decision that conflicts with it is finalised or acted upon**, through individual impact review and the required controlled approval. If a newly discovered conceptual gap affects a foundation, return to the relevant foundation; do not create a blanket bypass.

## 2. Foundation coverage check

| Boundary | Approved conceptual ownership / evidence reviewed | Verdict for foundation authoring; next layer |
|---|---|---|
| Academy-wide operating model | [[academy-operating-architecture-v1.1|Operating Architecture]] §§2–6 connects programmes, people, entitlements, learning, assessment, support and governance. | Covered as a cross-domain map; system responsibilities and interfaces belong to A11. |
| AI workforce, Support, Ethics and Masterpod | [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§1–7, [[academy-product-scope-and-first-release-boundary-v0.3-superseded-2026-11-23|Scope v0.3]] §9.1, [[academy-authorization-architecture-v1.2|Authorization v1.2]] and [[academy-governance-ethics-privacy-security-requirements-v0.2-superseded-2026-11-23|Governance Requirements v0.2]]. | Foundational responsibilities and limits are covered; no separate Support or Ethics foundation is presently demonstrated as necessary. Persona charters, direct human-support capacity, queue and enforceable tool controls remain later work. |
| B2C/B2B lifecycle, entitlements and payment boundaries | Authorization §§2–5, Scope §§3–5 and [[academy-user-experience-and-journeys-v0.2-superseded-2026-11-23|Journeys]] §§3–4 establish separation, organisation verification, invitations, seats, programme credits and human-handled disputes. | Conceptual boundaries exist; onboarding, payment/credit accounting, recovery, identity, transition and exceptions need specifications. No implementation or cost outcome is established. |
| Faculty, FQP, teaching and assessment | Operating §3, [[academy-assessment-and-certification-architecture-v1.1-superseded-2026-11-23|Assessment Architecture]] §§2–8, Scope §§6 and 8 and approved FQP sources establish Quintuple appointment, assignments, role qualification and independent human decisions. | Conceptual ownership exists. AG FQP full-completion gate and FDE FQP experienced-entry pre-check are separate; verification, reviewer capacity and operations remain later work. |
| Learning, access, accessibility and continuity | [[academy-learning-experience-architecture-v1.1-superseded-2026-11-23|Learning Architecture]], [[academy-lesson-and-tutor-delivery-decision-v1.1|Delivery Decision]], Journeys §§5–7 and Governance §§3–8 establish written/audio direction, human support, initial accessibility aims and degraded-operation principles. | Foundation direction exists; accessibility acceptance tests, legal review, support capacity, outage handling and service guarantees are not proven and remain release/specification work. |
| Privacy, knowledge and cross-vertical separation | Governance §§3–4, Authorization §§2 and 8, [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] and Persona Foundation §§3–6. | Scope, purpose, separate accounts, protected assessments and no automatic cross-vertical sharing are covered conceptually. Legal basis, trace fields, privacy review, retention and provider/data-flow verification remain open. |

This is a focused check of the named sources and boundary questions, not an exhaustive programme-by-programme or independent accessibility, privacy, security or legal audit. The [[academy-persona-function-interaction-matrix-v0.1|interaction matrix]] is still a draft and not a grant; individual charters and operational designs remain unapproved.

## 3. Narrow correction package for Founder review

Certain locked documents still say that **already approved** bundled-seat/credit direction or AG FQP study-gate amendments have not yet been reconciled. These are historical status statements, not a request to change either decision. Propose controlled, version-preserving corrections only, after Founder approval, without changing commercial amounts, lesson/script content, faculty standards or operational requirements:

| Source and location | Proposed correction | What stays open |
|---|---|---|
| Scope v0.3 §§1, 2, 5, 6, 11–12 | Replace descriptions of bundled seats and the AG FQP gate as wholly unresolved with references to [[academy-authorization-architecture-v1.2|Authorization]] §5 and the [[academy-ag-fqp-study-gate-amendment-proposal-v0.1|approved AG FQP amendment]]. Preserve AG/FDE study rules and source history. | Seat-credit valuation, validity and accounting, operational verification, role assignment and implementation. |
| [[academy-governance-ethics-privacy-security-requirements-v0.2-superseded-2026-11-23|Governance Requirements v0.2]] §1 and §10 | Replace historical statements that both foundational decisions still lack reconciliation with references to current approved sources and pending implementation/review. | Qualified legal/privacy/security review, evidence, controls and operations. |
| [[academy-user-experience-and-journeys-v0.2-superseded-2026-11-23|Journeys v0.2]] §§4, 6 and 8 | Replace stale FQP gate and seat-reconciliation status with references to approved rules; preserve free preview, bundle, programme clocks and learner journeys. | Evidence, notices, accessible handling, payments and capacity. |
| [[academy-learning-experience-architecture-v1.1-superseded-2026-11-23|Learning Experience]] §12, [[academy-tutor-architecture-v1.1-superseded-2026-11-23|Tutor]] §12, [[academy-programme-and-content-architecture-v1.2-superseded-2026-11-23|Programme and Content]] §§2 and 9, [[academy-assessment-and-certification-architecture-v1.1-superseded-2026-11-23|Assessment and Certification]] §§7 and 11 | Replace outdated AG FQP timing/reconciliation notices with the approved verified-full-completion-before-study gate and current source link. Leave certificate issuance, curriculum, formal assessment and human qualification safeguards intact. | Verification role/evidence, operations, faculty capacity and affected individual source review. |

**Controlled wording principle:** “The approved AG FQP sources require verified full AG completion, including formal requirements, before AG FQP study; certificate issuance may follow verified completion. Verification and operating arrangements remain to be specified.” “Authorization §5 records the approved multi-entitlement seat and programme-specific credit direction; commercial valuation and implementation remain open.” Apply only where context fits, with exact clause review and version history. If a statement affects teaching, script meaning, pricing or a substantive rule beyond this package, flag it for a separate decision rather than silently rewriting it.

## 4. Explicit A11 carry-forward conditions

| Carry-forward | Before a relevant design is finalised or used |
|---|---|
| [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001: inference and gateway]] | Reconcile its specified gateway/hosting/embedding commitments, portability and India safeguards with current AWS-first and open production choices. Its frontmatter says locked while its body still says draft; verify authority and approval history, not assume either label settles it. Preserve location, provider, privacy and portability safeguards as applicable. |
| [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002: vector store and corpus]] | Reconcile its Supabase/pgvector selection and corpus admission/isolation rules with the approved Corpus Boundary and open service decisions. Its frontmatter says locked while its body says draft; verify authority and approval history. Do not discard content protection or select a vector service by implication. |
| [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003: retrieval and evaluation]] | Accepted in its source; it sets specific chunking, retrieval, abstention and evaluation values. Before a conflicting retrieval design is finalised, individually assess those values and the applicable inherited authorities, and obtain controlled amendment if needed. Preserve meaningful grounding, protection, abstention and test evidence. |
| Legacy RLS / identity | Reconcile [[Academy-Platform-Data-Model-and-RLS-v1.0|historical data and RLS model]] with separate accounts, scoped actors and multi-organisation boundaries before schema or implementation decisions. |
| Verification and release evidence | Define AG completion verification, identity, oversight, privacy/security/legal review, test cases, support capacity, prepared audio, provider/region and operational readiness in later layers before build or release; opening A11 is not approval of any of them. |

## 5. Decisions requested

1. Approve the **narrow status-correction package in §3**, with prior versions preserved and no substantive teaching, commercial or policy changes beyond the already approved decisions.
2. After those corrections are incorporated, accept the reviewed foundation coverage as sufficient for **starting A11 authoring**, with the explicit carry-forward constraints in §4. This is not acceptance of all implementation, safety or release evidence and does not select any AWS service, provider or technical ADR outcome.

If the Founder prefers, the two decisions may be considered separately. The PMO foundation gate remains open until the Founder accepts the closure and the stated correction condition is satisfied.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Prepared focused foundation coverage review, narrowly scoped status correction proposal and conditional A11 entry recommendation. |
| v0.1 | 2026-11-23 | Founder approved corrections and conditional A11 entry; archived after corrections were incorporated. |
