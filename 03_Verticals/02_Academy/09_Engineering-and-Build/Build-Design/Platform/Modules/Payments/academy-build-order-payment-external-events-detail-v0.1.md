---
title: "Academy Detailed Build Design — 4. Orders, payment verification and communication effects"
version: "0.1"
status: draft
---

# 4. Orders, payment verification and communication effects

> **Working detailed design, not implementation authority.** Source requirements and controlled decisions take precedence. Candidate records, operations and checks are not final physical schema, approved technical protocols or executed tests; genuine open choices remain open.

**Source inputs:** [[academy-payment-entitlement-reconciliation-lifecycle-v1.2]], [[academy-contract-design-organisation-payment-v1.6]], [[academy-communications-business-event-review-bulk-v1.0]].

### Candidate records and operations
Payments owns order/purchase context, payment attempt, provider or manual evidence and reconciliation; Communications owns event-triggered message intent, approved-template linkage when available and delivery evidence. Candidate fields include scope, programme/order reference, attempted amount/currency (terms unresolved), provider reference, evidence provenance, purchase-time evidence, local outcome and audit reference. No raw payment credentials or secrets in logs or code.

| Operation | Preconditions | Outcome and boundary |
|---|---|---|
| Create order intent | Authorised buyer and eligible commercial path | Record requested purchase; not evidence of successful payment or access. |
| Receive provider event | Independently verify event provenance, order and amount where applicable | Store evidence with deduplication; unverified/contradictory remains pending/review, never a confirmed payment. |
| Manually verify applicable invoice | Specifically authorised reviewer and evidence | Traceable verification; no automatic approval merely from elapsed time. |
| Reconcile access | Verified payment + independent entitlement/organisation checks | Request scoped entitlement; use actual evidenced purchase time as anchor. Do not charge again due only to activation delay. |
| Prepare/dispatch communication | Approved business event and current permitted recipient | Record dispatch intent, independently attempt delivery, report evidenced status; 49 event requirements do not approve templates/providers/channels. |

### Failure strategy and tests
Record local effect plus dispatch intent atomically where appropriate; provider charge, email or storage effects remain external. Use operation-specific idempotency bound to actor, scope and fingerprint, but reconcile a timeout after an external side effect before retrying. Verify duplicates, out-of-order callbacks, forged payment, manual invoice review, paid-but-pending access and email failure. These checks are unexecuted. Razorpay remains a direction; API/provider selection, tax/financial terms, message wording, retry periods and retention remain open.

## Delivery handoff

Complete operation-to-record, policy, error, test and authorised human trace in the Tech PMO; resolve open choices before the affected approved build step. Apply change control to an approved decision or sequence. No code, environment, test, production data or release is authorised here.
