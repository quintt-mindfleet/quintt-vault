---
title: Financial Integrity Rules (Invoices & Payments)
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
  - "[[Distributor-OS-ADR-Governance-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-FIN-001-Financial-Integrity-Rules-Invoices-and-Payments-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Financial Integrity Rules (Invoices & Payments)

ADR ID: ADR-FIN-001
AI summary: Invoices are immutable after issuance, requiring corrections through adjustment invoices or credit notes. Server-calculated totals ensure accuracy, and payments must not exceed the outstanding balance. Financial actions must emit journal events, and operations should be idempotent to prevent duplicates. Positive outcomes include accounting reliability and audit compliance, while negative aspects involve the need for adjustment workflows.
Components: Event Journal (Append-only)
Consequences: Positive: accounting reliability, audit compliance, predictable reconciliation.
Negative: requires adjustment workflows instead of in-place edits; increased event volume and operational rigor.
Context: Invoices and payments are financial records used for reconciliation, accounting, taxation, and legal compliance. If these records are mutable, discrepancies become irreconcilable and audit trails break.
Created time: March 5, 2026 9:24 AM
Date: March 5, 2026
Decision Detail: 1) Invoice immutability: after issue, invoices cannot be edited; only state transitions (draft→issued→paid, draft→void, issued→void with approval). Corrections via adjustment invoice/credit note.
2) Server-calculated totals: client sends sku_id/qty/unit_price; server computes line_total/invoice_total/tax.
3) Payment safety: reject payment_amount > outstanding_balance with 409 PAYMENT_EXCEEDS_BALANCE.
4) Event journaling: emit events invoice.created, invoice.voided, payment.recorded, payment.reconciled.
5) Idempotency: require Idempotency-Key (or stable reference uniqueness) for POST /payments and POST /invoices to prevent duplicate charges/payments.
Last edited by: Quintuple Technology
Last edited time: March 6, 2026 1:28 AM
Related Specs: Event Journal Architecture
Status: Accepted

<aside>
💰

**ADR:** Financial Integrity Rules (Invoices & Payments)

Append-only, auditable financial facts. No edits after issue.

</aside>

---

## 🌍 Context

Invoices and payments represent **financial records**. Once issued, these records form the basis for:

- 🤝 distributor reconciliation
- 📚 accounting
- 🧾 taxation
- ⚖️ legal compliance

Mutable financial records create irreconcilable discrepancies.

---

## ✅ Decision

### 1) 🔒 Invoices are immutable after issue

Allowed transitions:

```
draft → issued → paid
draft → void
issued → void (manager approval)
```

Not allowed:

```
issued → edited
paid → edited
```

If correction is needed:

```
create adjustment invoice
or credit note
```

```mermaid
stateDiagram-v2
	[*] --> draft
	draft --> issued
	issued --> paid
	draft --> void
	issued --> void: manager approval
```

---

### 2) 🧮 Invoice totals must be server-calculated

Client payload may include:

- `sku_id`
- `qty`
- `unit_price`

Server calculates:

- `line_total`
- `invoice_total`
- `tax`

Never trust client totals.

```mermaid
flowchart TB
	IN["lines[] (qty, unit_price)"] --> CALC["Server compute"]
	CALC --> OUT1["line_total"]
	CALC --> OUT2["invoice_total"]
	CALC --> OUT3["tax"]
```

---

### 3) ⛔ Payments must never exceed outstanding balance

If:

```
payment_amount > outstanding_balance
```

Return:

```
409 PAYMENT_EXCEEDS_BALANCE
```

```mermaid
flowchart TB
	PAY["payment_amount"] --> CMP{"<= outstanding?"}
	CMP -- "No" --> OUT409["❌ 409 PAYMENT_EXCEEDS_BALANCE"]
	CMP -- "Yes" --> OK["✅ post payment"]
```

---

### 4) 🧾 Financial actions must emit journal events

Required events:

```
invoice.created
invoice.voided
payment.recorded
payment.reconciled
```

```mermaid
flowchart LR
	INV["🧾 Invoice"] --> EJ[("🧾 Event Journal")]
	PAY["💳 Payment"] --> EJ
	EJ --> AUD["🔍 Audit"]
	EJ --> REC["🔁 Reconciliation"]
```

---

### 5) 🔁 Financial operations must be idempotent

Use:

```
Idempotency-Key header
```

For:

```
POST /payments
POST /invoices
```

This prevents duplicate payments during retries.

```mermaid
flowchart TB
	REQ["request + Idempotency-Key"] --> D{"seen before?"}
	D -- "Yes" --> SAME["✅ return same result"]
	D -- "No" --> APPLY["🧾 apply once + event"]
```

---

## 🔍 Alternatives considered

### Allow invoice editing

Rejected because:

- breaks audit chain
- causes reconciliation mismatch

### Allow negative invoice adjustments

Rejected. Use credit notes or adjustments instead.

---

## 📈 Consequences

### ✅ Positive

- accounting reliability
- audit compliance
- predictable reconciliation

### ⚖️ Negative

- requires adjustment workflows instead of simple edits

---

## 📊 Failure modes prevented (illustrative)

```mermaid
pie title Financial failures prevented
	"invoice edits after issue" : 35
	"duplicate payments" : 30
	"overpayments" : 20
	"missing audit trail" : 15
```