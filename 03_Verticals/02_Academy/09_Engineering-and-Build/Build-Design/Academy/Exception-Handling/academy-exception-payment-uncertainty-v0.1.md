---
title: "Academy Exception Handling — Payment uncertainty and reconciliation"
version: "0.1"
status: draft
---

# Payment uncertainty and reconciliation

**Selected operational design, not a live process.** Sources: [[academy-handoff-verified-payment-v0.1]]; [[academy-transaction-payment-reconcile-v0.1]]; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves selected handoff details at working scope only. Existing controlled policies prevail.

| Trigger | Safe immediate treatment | Information to affected people | Ownership and evidence / open work |
|---|---|---|---|
| Payment response lost after remote call | Treat remote effect as unknown and prevent an unsafe repeat charge until the outcome is reconciled. | Payer receives a truthful pending/unknown status, not a claim of payment or a request to pay again blindly. | Payments owner preserves order, attempt and provider references; finance/support authority and provider lookup remain to be approved. |
| Provider event fails authentication or order association | Do not use the event to grant an entitlement; preserve the unverified or conflicting evidence. | Only an authorised person sees an appropriate pending/review status. | Payments owner verifies source and matching under the chosen provider terms; fraud handling and notification wording remain open. |
| Duplicate or out-of-order payment events | Use verified current evidence and approved deduplication/reconciliation; do not create duplicate fulfilment. | Avoid presenting repeated events as repeated successful purchases. | Preserve each relevant observation and resolution without logging credentials; event ordering and unique-key scope remain open. |
| Verified payment but local entitlement pending | Keep the payment fact distinct from entitlement activation and investigate the affected local transition. | Communicate payment confirmation separately from the pending entitlement when each is supported by evidence. | Authorised operator reconciles; do not initiate a new payment merely to repair local activation. |

## Boundaries

These are draft logical treatments, not a promise of response time, a complete incident catalogue, notification templates or permission to access personal data. Role names describe functional ownership, not pre-approved individuals or blanket rights. Final human authority, escalation, retention and user experience require approval; examples remain unexecuted. No development or deployment is authorised.
