---
title: Payment Reconciliation Error
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-17
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-PAY-RECON-ERR-001-Payment-Reconciliation-Error-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Payment Reconciliation Error

Component: Internal Admin Control Center (../../Architecture/System%20Components/Internal%20Admin%20Control%20Center%2031976485bdd6806e8030ca70b8dc90a0.md), Event Journal (Append-only) (../../Architecture/System%20Components/Event%20Journal%20(Append-only)%2031976485bdd68079b989fab1605464aa.md), API Gateway & Plan Enforcement (../../Architecture/System%20Components/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd681f98374fb9a79face3e.md)
Created time: March 6, 2026 1:01 AM
Detection: Signals: payment without invoice link; payment amount != invoice balance; reconciliation job flags mismatch; increased mismatch_count; missing PaymentRecorded/InvoiceIssued correlation in event_journal.
Escalation: L1 Finance Operations
L2 Backend Engineer
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-PAY-RECON-ERR-001
Severity: SEV2
Steps: 1) Identify payment record (id, shop_id, invoice_id, amount, reference_no, received_at).
2) If invoice_id missing: determine intended invoice (shop/date/dispatch_run) or mark as on-account payment per policy.
3) Compare payment amount vs http://invoice.total_amount / outstanding balance.
4) If mismatch/incorrect payment: create compensating payment entry (negative/positive delta) rather than updating/deleting.
5) Update reconciliation status/reporting fields (where tracked) and link payment to correct invoice (if applicable).
6) Emit audit events to event_journal: PaymentRecorded / PaymentCorrected / PaymentLinkedToInvoice.
7) Re-run reconciliation job for affected invoice/shop.
8) If repeated mismatches: check idempotency and reference_no duplication; validate invoice totals computed server-side.
9) Document the correction reason + actor; attach evidence (UTR/receipt).
Trigger: Metric alert

## 🚨 Trigger

Payment recorded without matching invoice or amount mismatch.

## 🔍 Detection

Indicators:

1. Payment without invoice link.
2. Payment amount ≠ invoice balance.
3. Reconciliation job flags mismatch.

## 🛠️ Resolution Steps

```mermaid
flowchart TD
	A["Payment recorded"] --> B{"Invoice linked?"}
	B -->|No| C["Find intended invoice\nor treat as on-account"]
	B -->|Yes| D{"Amount matches outstanding?"}
	D -->|Yes| E["Mark reconciled"]
	D -->|No| F["Post compensating entry\n(+/- delta)"]
	F --> G["Update reconciliation status"]
	G --> H["Emit PaymentCorrected event"]
	H --> I["Re-run reconciliation job"]
```

<aside>
✅

Auditability rule: avoid UPDATE/DELETE on payments—use compensating entries + event_journal records.

</aside>

1. Identify payment record.
2. Compare invoice totals.
3. If payment incorrect:
- create compensating entry
1. Update reconciliation status.
2. Record correction event.

## 📣 Escalation

Level 1 — Finance Operations

Level 2 — Backend Engineer

## ✅ Recovery Verification

<aside>
✅

Success criteria: payment reconciles to invoice outstanding balance, and reconciliation report shows zero mismatch for the affected invoice/shop.

</aside>

1. Payment matches invoice balance.
2. Reconciliation report shows zero mismatch.

**Component:** Payments

**Severity:** SEV2