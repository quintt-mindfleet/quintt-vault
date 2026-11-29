---
title: "Academy — A11 Exception Review: Payment, Eligibility and Study"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-exception-review-payments-study-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-payment-entitlement-reconciliation-lifecycle-v1.0]]", "[[academy-learning-content-eligibility-lifecycle-v1.0]]", "[[academy-a11-component-flow-authoring-batch-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-exception-review-payments-study-v1.0.md"
tags: [academy, a11, exceptions, source-review, locked]
---

# Academy — A11 Exception Review: Payment, Eligibility and Study

> **Founder-approved selected logical exception review (D-447), not an amendment, test result, complete trace or implementation design.** Current approved source text governs. Failure behaviour is a requirement or a proposed safe authoring boundary, not an assertion that any runtime exists. Exact actor, access, durability, notice and recovery details remain subject to independent review and appropriate approval.

## Selected source anchors

Read [[academy-payment-entitlement-reconciliation-lifecycle-v1.0|the first approved lifecycle or component map]] and [[academy-learning-content-eligibility-lifecycle-v1.0|the second approved lifecycle or component map]] with the row-level linked specifications. [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]] keeps old Academy legacy historical by default; current approved requirements and applicable non-legacy canon remain.

## Exceptions and safe boundaries

| Exception | Principal source / reference | Source-backed outcome or safe boundary | Open design and human decision |
|---|---|---|---|
| Client says paid but verification unavailable | [[academy-payments-communications-detailed-specification-v1.1|PC-01–07]], [[academy-payment-entitlement-reconciliation-lifecycle-v1.0|payment lifecycle]] | Do not treat client success as verified payment or automatically activate; communicate known pending state. | Trust source, matching and reconciliation process remain to design; no demand for repeat payment merely because activation is delayed. |
| Replayed or contradictory payment message | PC-03–05; [[academy-cross-system-service-contracts-v1.2|SC-05/06]] | Avoid duplicate financial/access effects; investigate contradictions under appropriate human authority. | Define event identity, provider authenticity, ordering, corrections and dispute handling without inventing a refund policy. |
| FDE preview succeeds but AG completion is absent | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-03/04]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-09/19/25]] | Allow only the permitted preview under its checks; beyond it, require verified full Quintuple AG completion and applicable FDE entitlement. No teaching Tutor in free lessons. | Certificate issuance may remain pending after verified completion; external certificate or purchase alone is not equivalent. |
| Audio fails or access verification cannot be completed | CD-05/10; [[academy-learning-content-eligibility-lifecycle-v1.0|learning lifecycle]] | Separate audio outage from permission outage. Permitted reading may continue if available and its independent checks pass; affected protected access remains blocked if its required check fails. | Accessibility, notice and recovery need design; do not promise offline reading or treat audio outage as release approval. |

## Evidence and next action

**Candidate evidence:** minimally scoped verified payment and entitlement state, programme and lesson, prerequisite result and honest notice state. Design for delayed and duplicate events without using real transactions. No provider integration or payment testing is implied.

The rows are selected, not exhaustive; uncertain source conflicts require controlled analysis, not silent amendment. Before operational use, define authorised actors and specific failure/recovery checks, obtain independent review and separate build/release authority.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected logical failure and recovery review; no scenario executed. |
| v1.0 | 2026-11-23 | Founder approved selected authoring scope (D-447); further source coverage, decisions and checks remain open. |
