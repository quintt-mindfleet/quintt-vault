---
title: invoices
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
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-invoices-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# invoices

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
invoice_no (text, not null) — tenant-unique
shop_id (uuid, not null, FK → http://shops.id)
dispatch_run_id (uuid, null, FK → dispatch_http://runs.id)
invoice_date (date, not null)
status (enum: DRAFT | ISSUED | CANCELLED, default ISSUED)
subtotal_amount (numeric, default 0)
tax_amount (numeric, default 0)
total_amount (numeric, default 0)
issued_by_user_id (uuid, null, FK → http://users.id)
issued_at (timestamptz, null)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE: (tenant_id, invoice_no)
INDEX: (tenant_id, shop_id, invoice_date desc)
INDEX: (tenant_id, status, invoice_date desc)
Optional: (tenant_id, dispatch_run_id)
Last edited time: March 7, 2026 2:31 PM
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- Prefer append-only invoice events in event_journal for audit trail

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Staff must never access invoices (financial separation).
Invoice totals must be computed server-side (deterministic + auditable).
If cancellations are allowed, capture reason + actor in event_journal (compensating events).
Spec Link: Financial Documents & Payment Recording Model (../../Product%20Specifications/Specifications/Financial%20Documents%20&%20Payment%20Recording%20Model%2031c76485bdd680a2a7d1c25eace18aff.md)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
💵

Invoice header record generated from dispatch outcomes. Tracks issuance status and ties back to dispatch for auditability. This is **minimal invoice recording** (not full accounting).

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `invoice_no` (text, not null) — tenant-unique
- `shop_id` (uuid, not null, FK → `shops.id`)
- `dispatch_run_id` (uuid, null, FK → `dispatch_runs.id`) — link for traceability
- `invoice_date` (date, not null)
- `status` (text/enum: `DRAFT | ISSUED | CANCELLED`, not null, default `ISSUED`)
- `subtotal_amount` (numeric, not null, default 0)
- `tax_amount` (numeric, not null, default 0)
- `total_amount` (numeric, not null, default 0)
- `issued_by_user_id` (uuid, null, FK → `users.id`)
- `issued_at` (timestamptz, null)
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Mutable (manager-controlled)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["dispatch_runs COMPLETED"] --> B["invoice generation job"]
	B --> C["invoices INSERT / UPDATE"]
	C --> D["event_journal: InvoiceIssued / InvoiceCancelled"]
	E["Admin/Manager"] --> F["CRUD within tenant"]
	G["Staff"] --> H["Denied (financial separation)"]
```

<aside>
🚫

**No staff access to financials.** Keep invoices restricted to Admin/Manager + service role.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique: `(tenant_id, invoice_no)`
- Index: `(tenant_id, shop_id, invoice_date desc)`
- Index: `(tenant_id, status, invoice_date desc)`
- Optional: `(tenant_id, dispatch_run_id)`

## Risk Notes

- Staff must never access invoices (financial separation).
- Invoice totals must be computed server-side (deterministic, auditable).

## Spec Link

- Link to: `SPEC-INV-001 Inventory Allocation & FIFO Ledger` (if allocation informs invoicing)
- Link to: `SPEC-EJ-001 Event Journal Architecture` (InvoiceIssued event)