---
title: Financial Documents & Payment Recording Model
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-FIN-SPEC-001-Financial-Documents-and-Payment-Recording-Model-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Financial Documents & Payment Recording Model

AI summary: Deterministic, tenant-isolated financial document model for invoices and payments with server-side totals, append-only corrections, and event_journal audit trail.
Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), Event Journal (Append-only) (../../Architecture/System%20Components/Event%20Journal%20(Append-only)%2031976485bdd68079b989fab1605464aa.md), API Gateway & Plan Enforcement (../../Architecture/System%20Components/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd681f98374fb9a79face3e.md)
Created time: March 7, 2026 2:28 PM
Doc ID: FIN-SPEC-001
Last edited time: March 7, 2026 5:38 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
💰

**Financial Documents & Payment Recording Model**

- MindFleet product specification
- Deterministic computation • Tenant isolation • Audit-first governance
</aside>

---

## 🎯 Intent

Define the deterministic and auditable model for financial document creation and payment recording in MindFleet.

The financial subsystem must guarantee:

- **Financial integrity**
- **Tenant isolation**
- **Deterministic computation**
- **Auditability of all financial state changes**

Financial state must always remain reconstructible through database records and event history.

---

## 🧩 Scope

This specification governs the following database tables:

- `invoices`
- `invoice_lines`
- `payments`

Related supporting systems:

- `event_journal` (audit trail)
- `dispatch_runs` (invoice linkage)
- `shops` (invoice ownership)
- `users` (actor identity)

Out of scope:

- accounting integrations
- GST/tax filing
- external ERP synchronization

---

## 🏛️ Architecture

### 🔑 Core principle

Financial documents are **system-of-record artifacts** and must follow strict governance rules.

Key principles:

1. **Server-side computation** (never trust client totals)
2. **Append-first correction model** (no destructive edits)
3. **Tenant-isolated access** (RLS-first design)
4. **Audit-first architecture** (every state change emits an event)

<aside>
✅

**Non-negotiables**

- Totals are derived from line items, always
- Once an invoice is issued, financial fields are immutable
- Payments are append-only; corrections use compensating entries
</aside>

---

## 🔁 Financial document lifecycle

### 🧾 Invoice lifecycle

```mermaid
stateDiagram-v2
	[*] --> DRAFT
	DRAFT --> ISSUED: issue
	ISSUED --> CANCELLED: cancel
```

Rules:

- Invoices may be edited only in **DRAFT**
- Once **ISSUED**, financial fields become immutable
- Cancellation must create an audit event

### 💳 Payment lifecycle (append-only)

```mermaid
flowchart TD
	A["PaymentRecorded"] --> B["PaymentCorrected<br>(compensating negative entry)"]
```

Rules:

- Updates/deletes of existing payment rows are **not allowed**
- Corrections create new rows that reference the original payment

---

## 🧱 Data model (structure + determinism)

### Invoice structure

Invoices consist of:

```
invoice
   ↓
invoice_lines
```

Totals must always be derived from line items.

Example computation:

```
subtotal_amount = SUM(invoice_lines.line_amount)
total_amount = subtotal_amount + tax_amount
```

Totals must never be client-provided.

### Operational traceability (dispatch → invoice → payment)

```mermaid
flowchart TD
	DR["dispatch_runs"] --> DS["dispatch_stops"]
	DS --> I["invoices"]
	I --> IL["invoice_lines"]
	I --> P["payments"]
	I --> EJ["event_journal"]
	P --> EJ
```

---

## 🧾 Event logging (audit-first)

All financial state changes must emit events.

Example events:

- `InvoiceCreated`
- `InvoiceIssued`
- `InvoiceCancelled`
- `PaymentRecorded`
- `PaymentCorrected`

These events are stored in:

```
event_journal
```

<aside>
🧷

**Audit rule**: a reader must be able to reconstruct invoice and payment state from database rows + `event_journal` history.

</aside>

---

## 🔌 Interfaces (API behaviors)

### API: Create invoice

```
POST /invoices
```

Behavior:

- validates shop ownership
- computes totals server-side
- inserts invoice row
- inserts invoice_lines rows
- emits `InvoiceCreated`

### API: Issue invoice

```
POST /invoices/{id}/issue
```

Behavior:

- validates invoice status = `DRAFT`
- computes totals
- locks financial fields
- emits `InvoiceIssued`

### API: Record payment

```
POST /payments
```

Behavior:

- validates invoice ownership
- records payment row
- emits `PaymentRecorded`

### API: Correct payment

```
POST /payments/correct
```

Behavior:

- inserts negative payment entry
- references original payment
- emits `PaymentCorrected`

---

## ⚠️ Failure modes & mitigations

### Duplicate invoice numbers

Cause:

- race condition during invoice creation

Mitigation:

- UNIQUE constraint:

```
UNIQUE (tenant_id, invoice_no)
```

### Incorrect totals

Cause:

- client-calculated totals

Mitigation:

- compute totals server-side
- ignore client total fields

### Payment recorded against wrong tenant

Cause:

- API validation failure

Mitigation:

- validate tenant_id across:

```
payment
invoice
shop
```

### Financial data tampering

Cause:

- manual updates to financial rows

Mitigation:

- deny UPDATE/DELETE for issued invoices
- deny UPDATE/DELETE for payments
- enforce corrections via compensating entries

---

## 📈 Observability

### Metrics

- `invoice_creation_rate`
- `payment_record_rate`
- `payment_correction_rate`
- `invoice_issue_latency`

### Logs

Financial logs must include:

- tenant_id
- invoice_id
- payment_id
- actor_user_id

### Event stream

All financial actions must produce events in:

```
event_journal
```

Required attributes:

- event_type
- ref_type
- ref_id
- actor_user_id
- timestamp

---

## 🧩 Components referenced

- Dispatch Planning Engine — `P1-DPE-001`
- Event Journal — `P1-EJ-001`
- API Gateway & Plan Enforcement — `P1-GW-001`

---

## 🔐 Security constraints

- staff users must never access financial tables
- only ADMIN and MANAGER roles may interact with financial APIs
- financial endpoints must require JWT authentication

---

## 🧪 Determinism guarantees

The financial subsystem must ensure:

- totals are deterministic
- invoice issuance is idempotent
- payment corrections are append-only

This guarantees full reconstruction of financial state from database history.

---

## 🧷 Registry linkage

These tables must link to this spec through the **Spec Link** relation in the Data Model & RLS registry:

- `invoices`
- `invoice_lines`
- `payments`

---

## 🏷️ Version

Version: **1.0**

Status: **Draft** (Pending Approval)

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-03-07 | Initial creation (Notion), migrated to vault 2026-09-17. | Quintuple Technology |
| v1.0.1 | 2026-09-27 | Linked to ADR-FIN-002 (D139): `sku_prices` catalog + payment-terms columns extend this spec's invoice model; `issue_invoice` resolves price server-side per ADR-FIN-002's rule (INVOICE_PRICE_NOT_FOUND / InvoicePriceOverridden). Status inconsistency flagged for Founder clarification — not resolved in this entry. | ctopod (Engineering) |