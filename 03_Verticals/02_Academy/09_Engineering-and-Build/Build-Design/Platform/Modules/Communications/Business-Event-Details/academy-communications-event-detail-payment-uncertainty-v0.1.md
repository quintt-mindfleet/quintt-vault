---
title: "Academy Communications Event Detail — Payment Uncertainty"
version: "0.1"
status: draft
---

# Payment Uncertainty

**Logical event owner(s):** Payments / authorised finance review. Source: [[academy-communications-business-event-review-bulk-v1.0|D-551 approved business-event requirements]]; [[academy-exception-handling-batch-approval-v1.0|D-575]] approves prior exception designs at working scope. This pack expands the approved rows for design; it does not approve copy, a provider, a channel, a new recipient grant or legal basis. Later controlled decisions override older source text.

## Source-linked event requirements

The rows below reproduce the original business-event source so its original scope remains inspectable. **Later approved decisions prevail where copied open language is superseded**, especially D-551 weights, D-552 half-credit validity and D-553 paid FQP start and same-pathway restriction.

| Candidate message / trigger | Draft recipient and content | Draft boundary and open detail |
|---|---|---|
| CM-P01 Payment initiated | Authorised buyer sees factual pending state and applicable approved terms. | No price, discount, refund or tax invented; client success is not trusted verification. |
| CM-P02 Verified payment, activation pending | Show confirmed payment and independent pending entitlement status; provide investigation route. | Do not request repeat payment solely for delayed access; purchase is not qualification or AG completion. |
| CM-P03 Unknown payment outcome | Explain uncertainty and how to seek help; use only permitted payment case reference. | Reconcile with trusted provider or authorised reviewer before retrying a non-idempotent effect; no provider payload in notification. |
| CM-P04 Verified organisation quote/invoice | Authorised organisation user sees accepted quote / payment review status where applicable. | Quote does not guarantee discount; default invoice receipt must be manually verified before invitation approval. |
| CM-P05 Dispute or refund request | Confirm request receipt and share only known status. | Human review and policy needed; no automatic refund, deadline or right invented. |

## Design handoff

- **Business fact and source:** Distinguish initiated, provider-verified, local activation pending, remote outcome unknown and human dispute/refund review.
- **Recipient and disclosure check:** Do not expose provider payload or ask for repeat payment merely because access is delayed; price, refund and timing rules remain separately open.
- **Delivery boundary:** record business event, permitted recipient and communication intent separately from provider attempt, acceptance and confirmed delivery. Recheck recipient permission before dispatch; treat an unconfirmed remote outcome as unknown and reconcile before unsafe retry. The exact identity/deduplication, lawful basis, templates, channel and provider are open.
- **Synthetic design review (not executed):** A provider times out after a possible charge; status is unknown until verified/reconciled, not success or failure.
- **Human experience and accessibility:** use only factual authorised status and safe next steps; exact copy, timing not fixed by existing decisions, response capacity, accessible presentation and screens require Founder-led product and operational design. Do not introduce a service-level promise.

## Completion boundary

The accountable human role, exact fields, retention, source contract, evidence location and candidate test criteria must be decided in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. No event has been sent by this draft and no check has run. Existing statutory duties and independent human assessment remain.
