---
title: "Academy Data Design — 03 — Purchase, payment and reconciliation"
version: "0.1"
status: draft
---

# 03 — Purchase, payment and reconciliation: record and integrity design

> **Working logical design, not DDL or implementation approval.** Builds on [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] and authoritative sources. Record names/fields are candidate concepts; R means required for the stated record or state, C means conditional—not a database nullability decision. No tests have been executed.

**Source inputs:** [[academy-data-design-entitlement-payment-v1.5]], [[academy-build-contract-payment-dispatch-v0.1]], [[academy-payment-entitlement-reconciliation-lifecycle-v1.2]].

| Candidate record | Minimum logical facts | Scope and integrity |
|---|---|---|
| Purchase/order | purchase_ref R; buyer_scope R; offer_ref R; programme_ref R; amount/currency R where applicable; state R | Authorised commercial path and selected terms required. An order intent alone proves neither payment nor access; actual prices and financial rules remain open. |
| Payment attempt and evidence | attempt_ref R; purchase_ref R; source_ref C; provenance R; verification_state R; verified_purchase_instant C | Verify provider origin or authorised manual evidence before using actual purchase time. Unverified/contradictory time stays pending/review. |
| Reconciliation | reconciliation_ref R; purchase_ref R; evidence_ref C; result R; operation_ref C | Reconcile entitlement separately; duplicate callbacks can be retained as attempts without duplicating the paid/access effect. |
| External effect and delivery receipt | dispatch_ref R; source_event_ref R; recipient_scope R; attempt_ref R; external_receipt C; outcome R | An outbox/intent is not delivery; a timeout may be uncertain. Local database transaction cannot guarantee provider charge or message send. |

## Transaction, policy and lifecycle

Bind applicable idempotency to authenticated actor, action, scope and request fingerprint; validate authority when replaying a stored result. Reconcile uncertain external outcomes before risky repeated effects. Preserve actual purchase-time evidence separately from activation and prohibit asking for another payment solely because activation is delayed. Do not store provider credentials or unrestricted personal data in traces.

## Candidate checks and decisions

Test forged provider event, replayed callback, uncertain timeout after charge, invalid amount/order association and charge succeeded with delayed activation. Unexecuted. Open: provider, verification mechanism, tax/amount scale, response timing, retention and retry budget.

Apply the [[academy-build-postgres-ownership-enforcement-v0.1|cross-domain PostgreSQL ownership and enforcement draft]] and [[academy-build-policy-resource-boundary-matrix-v0.1|policy matrix]] with locked sources. Specific types, key design, SQL/RLS, physical isolation, deployment and release require separately approved design and verification.
