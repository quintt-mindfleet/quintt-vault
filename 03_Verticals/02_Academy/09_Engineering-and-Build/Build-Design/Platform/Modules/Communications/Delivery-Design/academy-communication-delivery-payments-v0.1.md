---
title: "Academy Communications Delivery — Payments and reconciliation"
version: "0.1"
status: draft
---

# Payments and reconciliation

**Status and authority:** candidate design linked to [[academy-communications-event-detail-batch-v0.1|49 event details]] and [[academy-communication-delivery-contract-v0.1|delivery contract]]. Controlled decisions prevail over copied historical wording. A recipient class below is a *candidate*, not an access grant or an approved legal basis, channel, message template or timing. Authoritative domain records decide facts; communication cannot create them. Probe cases are design examples, not executed tests.

**Source:** [[academy-communications-event-detail-payment-uncertainty-v0.1|Payments and reconciliation event detail]]. This table specifies proposed handoffs, not new business events. Recipient relationships and factual status are rechecked under the shared contract.

| Event and owning fact | Candidate recipient and minimum fact | Current-state and disclosure boundary | Synthetic probe — unexecuted |
|---|---|---|---|
| CM-P01: Payments: initiated/pending payment transaction | Authorised buyer sees current pending state and approved terms | Client success is not verified provider evidence; no invented amounts or tax. | Client reports success but provider unknown: no paid confirmation. |
| CM-P02: Payments/Entitlements: verified payment but activation pending | Authorised buyer receives confirmed payment and separate actual access status | No repeat-payment request solely for delayed activation; no qualification implied. | Payment verified while entitlement delayed: display distinct payment and access states. |
| CM-P03: Payments: unresolved payment outcome | Authorised buyer gets uncertainty and permitted case reference | Reconcile trusted provider or authorised review before unsafe repeat; omit provider payload. | Provider timeout after charge: no blind duplicate charge or false failure. |
| CM-P04: Organisations/Payments: accepted quote or invoice payment review | Authorised organisation actor sees appropriate quote and review status | Quote is not guaranteed discount; default invoice receipt manually verified before invitation approval. | Invoice uploaded without verification: no paid or invitation-authorised claim. |
| CM-P05: Payments/support: dispute or refund request received | Authorised requester sees recorded request and known progress | Human review and approved policy decide; do not invent refund right, amount or deadline. | Refund requested but unreviewed: acknowledge request without promising refund. |

**Dependencies and unresolved work:** event producer/owner, exact payload and permitted recipient policy must be agreed with the owning domain; legal basis, audience conditions, approved copy, provider/channel, failure response and operating capacity remain open. Define and execute tests only during authorised development.
