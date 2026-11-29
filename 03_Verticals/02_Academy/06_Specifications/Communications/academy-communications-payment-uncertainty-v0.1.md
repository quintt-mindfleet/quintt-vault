---
title: "Academy — Purchase, payment and reconciliation notices"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-communications-specification-batch-v0.1]]", "[[academy-communications-delivery-contract-v0.1]]", "[[academy-payments-communications-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Communications/academy-communications-payment-uncertainty-v0.1.md"
tags: [academy, communications, functional-specification, draft]
---

# Purchase, payment and reconciliation notices

> **Draft functional requirements for Founder review.** Source requirements prevail. Message IDs, wording, timing beyond explicitly approved rules, channel/provider and delivery mechanisms are proposals—not authorised live communications. Checks are unexecuted; no real person or system was contacted.

**Sources:** [[academy-payments-communications-detailed-specification-v1.1]] PC-01–07/13; [[academy-payment-entitlement-reconciliation-lifecycle-v1.0]].

| ID / trigger | Recipient and message | Boundary / open detail |
|---|---|---|
| CM-P01 Payment initiated | Authorised buyer sees factual pending state and applicable approved terms. | No price, discount, refund or tax invented; client success is not trusted verification. |
| CM-P02 Verified payment, activation pending | Show confirmed payment and independent pending entitlement status; provide investigation route. | Do not request repeat payment solely for delayed access; purchase is not qualification or AG completion. |
| CM-P03 Unknown payment outcome | Explain uncertainty and how to seek help; use only permitted payment case reference. | Reconcile with trusted provider or authorised reviewer before retrying a non-idempotent effect; no provider payload in notification. |
| CM-P04 Verified organisation quote/invoice | Authorised organisation user sees accepted quote / payment review status where applicable. | Quote does not guarantee discount; default invoice receipt must be manually verified before invitation approval. |
| CM-P05 Dispute or refund request | Confirm request receipt and share only known status. | Human review and policy needed; no automatic refund, deadline or right invented. |

**Candidate checks:** duplicate callbacks produce one verified effect; forged client success not presented as paid; payment success with access unavailable prompts investigation, not a repeat charge. Unexecuted.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked message requirements and candidate checks; no send or testing. |
