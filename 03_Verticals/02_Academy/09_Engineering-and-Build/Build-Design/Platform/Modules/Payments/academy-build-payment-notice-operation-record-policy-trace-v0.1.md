---
title: "Academy Build Design — Payment, notification and reconciliation operations trace"
version: "0.1"
status: draft
---

# Payment, notification and reconciliation operations: operation, record, policy and verification trace

> **Working design — not runnable or complete.** The [[academy-contract-integrity-verification-batch-approval-v1.0|D-560 cohort]] is approved at its stated scope. These new operation traces are proposals; data names are logical, not DDL, and all checks below are unexecuted. Approved requirements and controlled amendments govern.

**Sources:** [[academy-build-order-payment-external-events-detail-v0.1]], [[academy-build-transaction-recovery-ledger-v0.1]], [[academy-communications-business-event-review-bulk-v1.0]].

| Operation | Trusted inputs / context | Candidate records read/written | Required guard and atomicity | Factual output | Candidate verification |
|---|---|---|---|---|---|
| Create purchase intent | authorised buyer, applicable programme/offer | order and buyer scope | verify eligibility and applicable terms; intent is not proof of payment or access | recorded order/pending state | P-01 unauthorised buyer or unselected offer |
| Receive and verify evidence | provider or authorised manual verifier, purchase and evidence | payment attempt, evidence provenance, purchase-time fact | independently verify origin and relevant amount/order; duplicate evidence never produces duplicate effects | verified, review or uncertain with trace | P-02 forged/duplicate provider event; P-03 contradictory timestamp |
| Reconcile access | verified evidence and independently checked entitlement context | order, payment, entitlement and operation receipt | must not infer access from provider callback alone or request a second payment merely for activation delay | confirmed scoped entitlement or pending/review | P-04 provider success but entitlement dependency unavailable |
| Prepare permitted notice | approved business event, current recipient and permitted payload | event and dispatch intent | 49 business events are approved; actual templates, channel/provider and recipient privacy independently governed | local dispatch intent not proof of delivery | P-05 permission revoked after intent but before send |
| Dispatch or reconcile remote effect | authorised worker, durable intent, idempotency and provider evidence | attempt and receipt/unknown outcome | independent external checks; timeout may mean success and requires verification before risky repeat | confirmed/pending/failed/uncertain based on evidence | P-06 crash after send; P-07 external success then timeout |

## Open dependencies and implementation boundary

Payment provider/terms, notification wording, rate limits, retry schedule, exact retention, provider signature mechanism and evidence interfaces remain undecided. Correlation is not idempotency.

Resolve exact field types, per-resource policy, error and transaction interfaces, test fixtures, approved packages and environment before authorising development. Do not infer execution, provider integrations, passed tests or release from this document.
