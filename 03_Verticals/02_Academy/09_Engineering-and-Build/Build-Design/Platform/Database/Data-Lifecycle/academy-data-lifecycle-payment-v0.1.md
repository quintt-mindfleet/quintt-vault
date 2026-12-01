---
title: "Academy Data Lifecycle — Order and payment evidence"
version: "0.1"
status: draft
---

# Order and payment evidence

**Logical owners:** Payments / authorised finance. Sources: [[academy-build-data-payment-reconciliation-integrity-v0.1]]; [[academy-handoff-verified-payment-v0.1]]; [[academy-communications-event-detail-batch-approval-v1.0|D-576]] approves communications details at working scope. Existing controlled data/privacy decisions prevail.

| Lifecycle concern | Candidate design facts | Guardrail / unresolved boundary |
|---|---|---|
| Authoritative facts | Order, provider transaction reference, verified payment event, reconciliation state and any authorised adjustment. | Client response, provider event and local entitlement are distinct; an unknown outcome is not a confirmed payment. |
| Change / correction | Attribute verification, dispute, reconciliation and authorised correction rather than silently rewriting historical facts. | Resolve duplicate/out-of-order events and contradictory evidence before a non-idempotent retry; remote calls are not locally atomic. |
| Use / sharing | Share only permitted status and the minimum case reference with the authorised buyer or finance/support actor. | Do not expose provider payload, credentials or another organisation’s transaction through a general notice or persona. |
| Retention / disposal | Identify transaction, tax/accounting evidence, provider data, logs and dispute evidence separately for legal review. | Actual statutory retention, deletion, processor terms and financial policy are undecided; do not claim compliance from this draft. |

**Decision work:** Provider, refund/valuation policy, reconciliation authority and legal retention decisions remain open.

**Synthetic review (unexecuted):** Trace one permitted and one denied request through its authoritative source, current scope, correction and disposal/hold decision; verify database, objects and tools independently where applicable. Record actual legal authority, accountable owner, retention, legal hold, data-subject rights and permitted processors before approving implementation. This draft grants no access, defines no physical schema or retention period, and is not proof of legal compliance.
