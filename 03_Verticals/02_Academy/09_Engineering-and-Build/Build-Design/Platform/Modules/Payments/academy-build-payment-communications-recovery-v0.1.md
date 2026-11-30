---
title: "Academy Build Design — 06 — Payments, communications and cross-boundary recovery"
version: "0.1"
status: draft
---

# 06 — Payments, communications and cross-boundary recovery

> **Connected working design — not approved implementation.** Drafted from approved requirements, current controlled amendments and the Founder-approved pre-product mental model. Proposed operations and states are not physical schemas, services or evidence of completed tests. Where specifics are open, do not invent them. No development or release authorised.

**Source anchors:** [[academy-payment-entitlement-reconciliation-lifecycle-v1.2]], [[academy-payments-communications-detailed-specification-v1.2]], [[academy-contract-design-organisation-payment-v1.6]], [[academy-communications-business-event-review-bulk-v1.0]]. Follow later controlled amendments where they apply; linkages here are scoped inputs, not an atomic completeness audit.

### Boundary and ownership
Payments own order, payment evidence and reconciliation status; entitlements independently determine access; communications owns approved business-event intent and delivery reporting. Razorpay is a direction, not a completed integration. The 49 approved communication business-event requirements do not approve message templates, channels, providers or actual sends.

### Proposed interaction pattern
Capture a payment/order reference and programme purchase context; verify trustworthy provider evidence before confirming the relevant paid access condition and anchor. When evidence is absent or contradictory, hold pending/review and preserve the exact purchase-time question; do not silently assume a timestamp or request a second payment due only to activation delay. Record a traceable intended communication and link it to its triggering approved business event; a delivery failure remains visible and does not change payment, entitlement or invitation clocks.

### Transactions and retry
A local transaction may atomically persist local facts and an intent to dispatch, but cannot atomically guarantee payment-provider, email or S3 effects. Recommend independently verifiable receipts, idempotent operation keys for retries, bounded reconciliation and an explicit unknown outcome where effects cannot yet be determined. Correlation links work but is not idempotency. Use human handoff when reliable verification or correction cannot proceed; no invented refund, delivery or service response promise.

### Candidate verification and open decisions
Test duplicate events, forged/unverified payment evidence, successful charge with delayed activation, timeout after external success, failed dispatch, delayed invitation email and out-of-order events. Unexecuted. Open: provider contract and reconciliation, template/channel approval, financial terms, message delivery evidence, retry timeframes and legally required notices.

**Build and handoff:** Define concrete interfaces, ownership, safe failure modes, schema, package versions, test cases and sequence in the coordinated Tech PMO after design decisions. Interfaces between modules cannot bypass independent authorisation. Infrastructure requirements follow the approved design.
