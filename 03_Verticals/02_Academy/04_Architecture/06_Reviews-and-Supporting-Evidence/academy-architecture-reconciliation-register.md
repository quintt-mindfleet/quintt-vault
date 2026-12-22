---
title: "Quintuple Academy — Architecture Reconciliation and Conflict Register"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod, ethicspod]
related:
  - "[[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]"
  - "[[academy-user-experience-and-journeys]]"
  - "[[academy-governance-ethics-privacy-security-requirements]]"
  - "[[academy-authorization-architecture-v1.0-superseded-2026-11-23]]"
  - "[[ag-fqp-complete-qualification-proposal-v0.1-superseded-2026-11-23]]"
  - "[[academy-product-definition-and-vision-v0.1-superseded-2026-11-23]]"
  - "[[academy-legacy-archive-index-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-architecture-reconciliation-register.md"
tags: [academy, architecture, reconciliation, decisions, approved]
---

# Academy — Architecture Reconciliation and Conflict Register

> **Founder-approved and locked starting register.** This is a focused starting register, not a completed audit of all Academy authorities. It records known differences and proposed next actions; it does not amend, supersede, delete or change the status of any source. Source changes require scoped proposals and the applicable controlled approval process. No product development or external-system action is authorised here.

## 1. Authority and fresh-build direction

The Founder clarified that **old MVP implementation documents are no longer the blueprint for the fresh build**. Fresh authoring produces the requirements, architecture, specifications and build guidance for that build. Old implementation documents remain historical references and potential lessons, not automatically current requirements or automatic code-reuse instructions. Their existing file statuses have not been changed by this register. Identify constraints worth carrying forward through explicit review, not by blanket adoption.

This does **not** retire the current approved Academy architectures, product scope, experience and governance documents, protected programmes or tutor scripts. Those remain authoritative within their scope until changed through controlled approval. The old MVP and its repositories are to remain untouched; their future is for a later decision after the local build and relevant gates have been completed. Completing authoring does not itself authorise development, database work, deployment or product-code push.

The current locked documents are not evidence that controls are implemented. Older materials may have historical `Accepted` or `Locked` metadata; archive location, this register and fresh-build direction do not silently rewrite that metadata or automatically supersede them. Identify any further status changes individually for approval.

## 2. Known reconciliation items

| ID | Sources and difference | Founder direction / proposed reconciliation | Open matters / action |
|---|---|---|---|
| AR-01 | [[academy-authorization-architecture-v1.0-superseded-2026-11-23|Authorization Architecture]] §5.1 calls seats and credits programme-specific. [[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23|Approved scope]] §§4–5 and PMO D-079–D-083 distinguish one learner seat from multiple programme entitlements. | Propose a controlled amendment separating learner-seat allocation from programme-specific entitlements and credits. Show seat and entitlement counts separately; removing AG alone keeps the same allocated seat when FDE remains active. Removing the last entitlement ends that learner's allocation. Reassignment requires valid entitlements or credits; allocation alone confers no access. | Preserve separate identity, organisation and access controls. Define seat and entitlement lifecycle, availability, accounting, permitted reassignment and amendment wording. Credit value and finance terms remain open. |
| AR-02 | Authorization Architecture §5.1–5.4 uses programme-specific credit bands and says invitation expiry remains open. Approved scope §5 and PMO D-081, D-084 set a seven-day invitation and preserve separate programme credits and progress-band transparency. | Propose replacing the open expiry statement with seven days and reconciling reservation release and credit language. Preserve bands: 0–20% inclusive full, >20–50% inclusive half, >50% none; combine two halves for the same programme. Suspension alone does not calculate removal credit. | Programme paid-content weights are defined before sale. Credit expiry, value, eligible bundle application and transaction mechanics remain open; an FDE credit does not by itself buy or grant standalone FDE access, and an AG credit does not pay for all of AG + FDE. Do not invent payment terms. |
| AR-03 | [[ag-fqp-complete-qualification-proposal-v0.1-superseded-2026-11-23|Locked AG FQP qualification proposal]] §2 allows study after required AG learning before certificate issuance while requiring both formal components before role qualification. Approved scope §6 and PMO D-082 require verified completion of **all** AG requirements, including formal components, before study. | Propose controlled amendment: FQP study is gated on verified full AG completion; physical or administrative certificate issuance may follow if pending. Provisional acceptance can permit eligible bundle purchase before completion, not early FQP study. | Define who verifies, evidence and access timing. Preserve role-specific selection, supervised demonstration, human qualification and later assignment. No qualification follows automatically from payment, nomination or FQP lesson completion. |
| AR-04 | [[academy-product-definition-and-vision-v0.1-superseded-2026-11-23|Locked Product Definition and Vision]] §8 describes the reported existing MVP and an assess-retain/improve/replace approach; its next-step wording predates later fresh-build direction. Approved scope §1 and PMO D-004/D-086 set fresh development and preservation of old repositories. | Propose a **vault-document wording amendment** that preserves the historical MVP fact, clarifies that old repositories/implementation documents are not the default build blueprint, and points to fresh authoring. This would not operate on or modify the old MVP. | Scope and exact text need Founder approval under controlled amendment. No status change to the vision or old repositories is made here. |
| AR-05 | [[academy-assessment-and-certification-architecture-v1.0-superseded-2026-11-23|Assessment Architecture]] §7 references programme-weighted completed paid-content progress for seat credits; approved scope and later directions distinguish that from programme overview and learner-facing information. | Check consistency with the eventual authorization amendment without changing the approved numerical bands. All users, including B2C, should see programme weight, lesson names and short descriptions; organisation credit decisions show the relevant programme, progress band and credit returned. | Clarify what numerical weights or detail to show and how; keep B2C progress visibility distinct from B2B credit entitlement. Email verification remains required for programme information, and the first two AG and FDE lessons remain free in text and prepared audio, without AI tutor. |

These entries are proposals and traces, **not** authority to implement or to make an in-place edit to locked content. Other locked documents may also need review; absence from this table is not a finding of compatibility. Capture material ADRs where required, obtain Founder approval of proposed source changes, then update affected authorities and PMO links together. Dependencies may be refined as detailed specifications are authored.

## 3. Old MVP implementation documents: historical examples, not the build blueprint

The [[academy-legacy-archive-index-v0.1|legacy archive index]] is the relocation map and preserves provenance. The following are **examples**, not a complete inventory or a declaration of supersession:

| Historical reference | Prior subject | Fresh-build treatment |
|---|---|---|
| [[Academy-Platform-API-Backend-Spec-v1.0]] | API/backend implementation specification | Historical reference and lessons only; author fresh API requirements and contracts. |
| [[Academy-Platform-Data-Model-and-RLS-v1.0]] | Earlier data model and isolation design | Historical reference; author a fresh local model and test isolation under current authority. |
| [[Academy-Platform-Infra-Spec-v1.0]] | Earlier infrastructure specification | Historical reference; fresh infrastructure design and later work require separate authorisation. |
| [[Academy-Platform-Frontend-Spec-v1.0]] and [[Academy-Platform-Tutor-Spec-v1.0]] | Earlier interface and tutor implementation specifications | Historical references; derive fresh specifications from approved experiences, scripts and current architectures. |
| [[Academy-Platform-Assessment-Engine-v1.0]] and [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]] | Earlier assessment implementation and integrity decision | Historical references; assess applicable safeguards and author current specifications against approved human-assessment authority. |
| [[Academy-Platform-ADR-P004-Repo-Topology-v1.0]] | Earlier repository topology | Historical reference; no automatic repository reuse or present authority to modify repositories. |

Do not infer that every archived document is obsolete, that a control has been implemented, or that the current system has been independently verified. Approved content and the seven currently locked architecture/decision documents remain distinct from old MVP implementation material.

## 4. Open work and review sequence

1. Founder has approved this starting register. Approval does **not** approve the actual edits in AR-01–AR-05; omissions and corrections require controlled updates.
2. Complete a source-by-source review of the seven current locked architecture/decision documents and affected approved programme sources; identify additional material conflicts and dependencies. The historical inventory in §3 is illustrative, not complete.
3. For each actual change, prepare a scoped proposed amendment and an ADR where appropriate, including source text, impact, preserved rules, open details and required review. Obtain the applicable approval before changing locked documents.
4. Trace the accepted outcomes into future specifications, data/contract and operational requirements. Keep financial terms, onboarding fields and provider/legal review explicitly open until separately decided.
5. Finish all required vault authoring before any separately authorised local implementation. Preserve old repositories until a later decision after local build and gates.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created a draft starting register for known seat, credit, FQP and fresh-build reconciliation and listed illustrative historical implementation references. |
| v0.1 | 2026-11-23 | Founder approved and locked the starting register; source review and approval of individual amendments remain separate. |
