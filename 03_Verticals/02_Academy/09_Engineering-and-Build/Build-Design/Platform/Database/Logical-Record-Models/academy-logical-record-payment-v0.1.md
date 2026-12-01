---
title: "Academy Logical Record Model — Order and payment reconciliation"
version: "0.1"
status: draft
---

# Order and payment reconciliation

**Logical owner(s):** Payments / authorised finance. Sources: [[academy-build-data-payment-reconciliation-integrity-v0.1]]; [[academy-transaction-payment-reconcile-v0.1]]; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope. This expands earlier working record/integrity packs; existing controlled decisions prevail.

| Conceptual record | Minimum facts / relationships to resolve | Ownership and transition condition | Important invariant / limit |
|---|---|---|---|
| Order | Order reference, authorised buyer/organisation, programme or seat selection and applicable approved terms. | Payments/order owner validates scope; a quote or order is not payment. | Price, refund and discount decisions are not introduced by this model. |
| Provider transaction observation | Provider reference, associated order, observed event/response, verification result and time as applicable. | Payments verifies event authenticity and association; source terms and mechanism are open. | Unverified or out-of-order events cannot alone grant entitlement; minimise provider payload exposure. |
| Reconciliation case | Order/transaction references, distinct verified, pending, conflicting or unknown evidence and attributable reviewer resolution. | Authorised financial operator or approved process investigates uncertainty. | A timeout is not proof of failure; reconcile before unsafe retry and retain meaningful correction history. |
| Fulfilment link | Verified payment evidence reference, applicable entitlement request/outcome and local event intent where appropriate. | Entitlements independently evaluates conditions after verified payment. | Provider effect and local transaction are not atomic; duplicate verified events must not duplicate fulfilment. |

**Open design:** Provider, financial policy, identity and ordering of events, charge retry, refund and statutory retention remain open.

**Boundary:** These are logical fact groupings, not a table list, wire contract, physical keys, column types, mandatory nullability, SQL or permission grant. Record/event histories and current views may later be represented differently. Field minimisation, actual schema, authority, retention and independent DB/file/tool enforcement require approval. Candidate tests are unexecuted; no development or data processing authorised.
