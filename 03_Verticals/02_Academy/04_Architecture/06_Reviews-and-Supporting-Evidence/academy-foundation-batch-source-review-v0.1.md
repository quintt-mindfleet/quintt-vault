---
title: "Academy — Foundation Architecture Batch Source Review"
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
  - "[[academy-persona-authorization-governance-source-review-v0.1]]"
  - "[[academy-operating-architecture-v0.1-archived-2026-11-23]]"
  - "[[academy-persona-foundation-architecture-v0.1-archived-2026-11-23]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.2-superseded-2026-11-23]]"
  - "[[academy-learning-experience-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-tutor-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-programme-and-content-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-assessment-and-certification-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[academy-lesson-experience-and-content-blueprint-v1.1]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-foundation-batch-source-review-v0.1.md"
tags: [academy, foundation, architecture, reconciliation, source-review, draft]
---

# Academy — Foundation Architecture Batch Source Review

> **Focused draft review, not a completed vault audit, approval or amendment.** This records the checked sources and material dependencies used to draft the two proposed foundational architectures together. The sources remain authoritative in their domains; identified differences need controlled review. No implementation, repository action, provider choice or release follows.


**Later status:** The Founder subsequently approved [[academy-operating-architecture-v1.0-superseded-2026-11-23|Operating Architecture v1.0]] and [[academy-persona-foundation-architecture-v1.0|Persona Foundation v1.0]]. The analysis below is a historical draft snapshot; its reconciliation findings and the A11 gate remain open until separately addressed.


**Subsequent controlled change:** The Founder approved the [[academy-ag-completion-before-fde-study-amendment-proposal-v0.1|AG-before-FDE amendment]], incorporated in revised locked sources. Verified full AG completion gates FDE study beyond the first two free preview lessons; verification implementation and unrelated reconciliation remain open. Earlier AG/FDE findings and options below are historical.

## 1. Reviewed foundations

| Source / checked clauses | What the batch preserves | Open issue or follow-up |
|---|---|---|
| [[academy-product-scope-and-first-release-boundary-v0.2-superseded-2026-11-23|Product Scope v0.2]] §§2–4, 6, 9–10 | Four named persona functions, human support, verified free lessons with prepared audio and no teaching Tutor, paid entitlement, account separation and first-release release gates. | The daily free AI-support limit, human capacity, detailed persona control and operational evidence remain open. |
| [[academy-persona-authorization-governance-source-review-v0.1|Authorization and governance source review]] | Default-deny, purpose/organisation/entitlement, sensitive support approval, trace privacy and human reserved authority. | Draft review only. Reconcile human support exceptions separately from mandatory Founder review of each denied persona request. Propose scoped amendments if the clause-level analysis warrants them. |
| [[academy-learning-experience-architecture-v1.1-superseded-2026-11-23|Learning Experience v1.1]] §§3–8, 10–12 | Fixed programme order with personalised teaching, free-preview Tutor exclusion, faculty review of disclosed milestones, independent human assessment. | Distinct Support/Ethics handoffs and free support need comparison with scope v0.2; do not assume all ordinary Tutor conversation is human-reviewed. Source §2 describes the corpus as earlier legacy for reconciliation although Corpus Boundary v1.1 has since been approved; assess a contextual correction through controlled change. |
| [[academy-tutor-architecture-v1.1-superseded-2026-11-23|Tutor Architecture v1.1]] §§3–12 | Seven behaviour families and 16 styles, honest uncertainty, guided learning memory, teacher-in-the-loop, protected assessment and minimal risk-focused tests. | §12 retains a historical AG FQP reconciliation note despite the approved study-gate amendment. Review contextual wording and new persona handoffs without rewriting the Tutor or assuming all test details are settled. |
| [[academy-programme-and-content-architecture-v1.1-superseded-2026-11-23|Programme and Content v1.1]] §§2–8 | AG and FDE are separate; Quintuple controls current curriculum, faculty and assessment; authorised content versions and controlled corrections. | §2 states AG completion is not a general prerequisite for FDE learning, whereas Scope v0.2 §4.2 says whether it is a prerequisite remains open. Reconcile this source difference with the Founder; do not decide it in the draft architectures. Historical AG FQP notes also need contextual review against the approved gate amendment. |
| [[academy-assessment-and-certification-architecture-v1.1-superseded-2026-11-23|Assessment and Certification v1.1]] §§4–9 | Disclosed evidence and permitted assistance, assigned independent approved human decision, feedback/challenge, scoped certificate and post-expiry review of valid submissions. | Its historical AG FQP reconciliation note predates the approved gate amendment; check contextual status. Persona assistance, evidence access and qualification remain to be reconciled without weakening human decisions. |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Experience Blueprint v1.1]] §§3–6, 10–14 | Approved lesson sequence, complete written content, teaching before practice, no automatic formal pass; candidate step types are not a schema. | New persona boundaries and operational details require review without imposing fixed screens, mandatory audio playback or dynamic path redesign. |
| [[academy-lesson-and-tutor-delivery-decision-v1.1|Lesson and Tutor Delivery v1.1]] §§2–5 | Written English source, separate script and prepared audio, paid text Tutor, first two free lessons without Tutor, continuity and controlled learner error reports. | Preserve prepared-audio release requirement, audio-owner and controlled-provider boundaries; no live voice or production implied. |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary v1.1]] §§1–4 | Approved Academy content is Tutor's primary source; general model knowledge may help explain and create examples; protected and internal materials remain scoped. | Persona details, legacy technical constraints and operational verification remain open. Later scope v0.2 establishes first-release persona roles and Founder decisions do not automatically rewrite this locked source. |

## 2. Inherited technical ADRs checked for later reconciliation

These documents remain locked; this source review does **not** supersede or select their technical decisions. Source-level descriptions are historical requirements, not proof of the currently running system.

| Source | Identified dependency or tension | Next step |
|---|---|---|
| [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001 Inference Portability]] §§Intent, Context and Decision | Specifies a permanent self-hosted LiteLLM production gateway on Fly.io Mumbai and a particular inference/embedding path, whereas current directions allow LiteLLM for local testing and leave production routing and model choice open. | Compare the exact commitments, inherited canon, residency and fresh-build direction; prepare a controlled proposal if change is required before any technical selection. Do not claim the old gateway is live. |
| [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002 Vector Store]] §§Context and Decision | Selects Supabase Postgres/pgvector for the Tutor corpus with legacy phases and corpus separation. Current Corpus Boundary v1.1 leaves production store and retrieval design open. | Reconcile approved protections and specific technology requirements individually; no automatic reuse, removal or supersession. |
| [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003 RAG Pipeline]] decisions A–C | Locks heading-aware chunks, numerical retrieval thresholds, fusion and evaluation gates tied to the earlier corpus contract. Current corpus direction leaves representation and detailed evaluation open. | Determine which protective requirements remain appropriate; propose changes and impact review before selecting a retrieval pipeline. Retain traceability and denied/protected assessment tests without assuming the old numeric thresholds are approved for the new build. |

## 3. Boundary and next work

The [[academy-operating-architecture-v0.1-archived-2026-11-23|Academy Operating Architecture]] and [[academy-persona-foundation-architecture-v0.1-archived-2026-11-23|Persona Foundation Architecture]] are draft foundations informed by these sources. They do not choose a system decomposition, override locked technical decisions, or make the related [[academy-persona-function-interaction-matrix-v0.1|interaction matrix]] an approved authority. This review is focused on those listed sources; it does not claim full programme-by-programme, legal, privacy, security or vault-wide validation. Check affected programme/FQP sources and other inherited canon independently and obtain separate Founder approval for each actual locked-source amendment.

Before A11, reconcile material source differences and obtain Founder acceptance of required foundations and the foundation gate under the approved [[academy-foundational-architecture-inventory-and-gap-assessment-v1.0|working inventory]]. The AG/FDE prerequisite discrepancy is distinct from the already approved AG FQP study gate. Repository name, code, infrastructure, migration, audio and deployment remain separately authorised work.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Recorded focused source checks, source-level differences and legacy technical ADR dependencies for the foundational architecture draft batch. |
| v0.1 | 2026-11-23 | Added later foundation-approval status; preserved the analysis as a historical snapshot. |
| v0.1 | 2026-11-23 | Added later AG-before-FDE controlled amendment status; historical analysis retained. |
