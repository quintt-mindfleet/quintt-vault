---
title: "Academy Source-to-Design Trace T02-07 — Invoice verification before invitations"
version: "0.1"
status: draft
---

# T02-07 — Invoice verification before invitations

**Controlled source:** [[academy-level4-state-integrity-and-decisions-bulk-batch-v1.3|L4 S05 payment and entitlement activation]]. **Existing design evidence:** [[academy-communication-delivery-payments-v0.1|Payment handoff]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
For invoice-basis custom quotes, `VerifyInvoiceReceipt` records evidence and a separately authorised human finance verification before an invitation can be approved. Keep quote acceptance, payment verification, capacity, invitation and access as distinct facts.

## Permission and data boundary
Only a finance-authorised human may record the manual verification; organisation request or upload and client success do not verify payment.

## Failure and recovery design
Absent, contradictory or unknown receipt remains pending/reconciliation; do not issue paid invitations or request repeat payment solely for activation delay. Capture correction without overwriting original evidence.

## Verification example — unexecuted
A buyer uploads a bank receipt but finance has not verified it: no payment-verified event or paid invitation approval.

## Remaining dependencies
Actual invoice terms, trusted evidence, verifier staffing, integration and retention remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
