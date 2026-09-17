---
title: payments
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-payments-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# payments

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
shop_id (uuid, not null, FK → http://shops.id)
invoice_id (uuid, null, FK → http://invoices.id) — nullable for on-account
amount (numeric, not null)
method (enum: CASH | UPI | BANK | CARD | OTHER)
reference_no (text, null)
received_at (timestamptz, not null)
received_by_user_id (uuid, null, FK → http://users.id)
note (text, null)
created_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: INDEX: (tenant_id, shop_id, received_at desc)
INDEX: (tenant_id, invoice_id)
INDEX: (tenant_id, received_at desc)
Optional: (tenant_id, method, received_at desc)
Last edited time: March 7, 2026 2:30 PM
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

AUDITABILITY:
- Prefer corrections via compensating payments (negative amounts)
- Emit PaymentRecorded / PaymentCorrected events to event_journal

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Prefer corrections via compensating (negative) payments rather than UPDATE/DELETE.
Validate invoice_id belongs to same tenant + shop (if present).
Ensure reference_no uniqueness where relevant (method-dependent) to prevent duplicate postings.
Always emit PaymentRecorded to event_journal for audit trail.
Spec Link: Financial Documents & Payment Recording Model (../../Product%20Specifications/Specifications/Financial%20Documents%20&%20Payment%20Recording%20Model%2031c76485bdd680a2a7d1c25eace18aff.md)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
💲

Records payment collection against shops and optionally invoices. Supports invoice-to-cash visibility + aging analytics. Not a full reconciliation system, but must be **auditable**.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `shop_id` (uuid, not null, FK → `shops.id`)
- `invoice_id` (uuid, null, FK → `invoices.id`) — nullable for on-account payments
- `amount` (numeric, not null)
- `method` (text/enum: `CASH | UPI | BANK | CARD | OTHER`, not null)
- `reference_no` (text, null) — UTR/txn id
- `received_at` (timestamptz, not null)
- `received_by_user_id` (uuid, null, FK → `users.id`)
- `note` (text, null)
- `created_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Mutable (but typically insert-only + occasional correction via compensating record)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["Payment received"] --> B["payments INSERT"]
	B --> C["event_journal: PaymentRecorded"]
	D["Correction"] --> E["Compensating payment\n(negative amount)"]
	E --> F["event_journal: PaymentCorrected"]
	G["Admin/Manager"] --> H["CRUD within tenant"]
	I["Staff"] --> J["Denied (financial separation)"]
```

<aside>
✅

For auditability, prefer **insert-only** behavior: do not UPDATE/DELETE payments; post a compensating entry instead.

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

- Index: `(tenant_id, shop_id, received_at desc)`
- Index: `(tenant_id, invoice_id)`
- Index: `(tenant_id, received_at desc)`
- Optional: `(tenant_id, method, received_at desc)`

## Risk Notes

- Prefer corrections as compensating payments (negative amounts) rather than UPDATE/DELETE.
- Emit `PaymentRecorded` events into `event_journal` for auditability.

## Spec Link

- Link to: `SPEC-EJ-001 Event Journal Architecture`
- Link to: `SPEC-INV-001 Inventory Allocation & FIFO Ledger` (invoice-to-cash linkage)