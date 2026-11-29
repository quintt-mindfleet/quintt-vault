---
title: "Academy — A11 Selected Exception Review Batch"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-a11-component-flow-authoring-batch-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]", "[[academy-a12-learning-safety-lifecycle-batch-v1.0]]", "[[academy-a12-logical-lifecycle-authoring-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-selected-exception-review-batch-v0.1.md"
tags: [academy, a11, exceptions, batch-review, draft]
---

# Academy — A11 Selected Exception Review Batch

> **Draft authoring review, not a complete exception inventory, implemented controls, executed tests or A11 closure.** Five selected reviews extend the [[academy-a11-component-flow-authoring-batch-v1.0|approved component maps]] (D-446) by making failure boundaries, open design decisions and possible evidence easier to see.

| Review | Why it matters | Remaining uncertainty |
|---|---|---|
| [[academy-a11-exception-review-accounts-seats-v0.1|Accounts, invitations and seats]] | Protect account separation and seat allocation during ambiguity and contention. | Timestamp ordering, concurrency and privacy-safe resolution. |
| [[academy-a11-exception-review-payments-study-v0.1|Payment, eligibility and study]] | Distinguish payment, entitlement, AG completion and actual permitted access. | Provider integration, event reconciliation, audio availability and recovery. |
| [[academy-a11-exception-review-personas-handoffs-v0.1|Persona handoffs and denials]] | Keep each handoff independently authorised and actual denials subject to Founder review. | Reliable event handling, emergency prioritisation and human capacity. |
| [[academy-a11-exception-review-assessment-fqp-v0.1|Assessment, FQP and certificates]] | Protect evidence and independent human decisions across programme-specific pathways. | Reviewer availability, assessment evidence and certificate verification. |
| [[academy-a11-exception-review-safety-recovery-v0.1|Trace, pause and recovery]] | Limit the affected capability on failed controls and retain Founder restart authority. | Durable evidence, actual recovery mechanisms and independent safety review. |

## Recommendation and scope

Review the five selected documents together. Each points to current source anchors and records what is known, the safe boundary and what remains unresolved; none changes an approved requirement or proves a real system works. The [[academy-a11-closure-work-plan-v0.1|A11 closure backlog]] still requires wider source-by-source coverage, integrated conflict review and a separate Founder decision. A12 authoring can continue in parallel.

The [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|earlier AG assessment controlled amendment]] remains separately pending, not included in this batch. Approval of these drafts would be limited to authoring and would not authorise development, system testing, live data, deployment or release.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Indexed five selected source-backed exception reviews and explicit unresolved boundaries. |
