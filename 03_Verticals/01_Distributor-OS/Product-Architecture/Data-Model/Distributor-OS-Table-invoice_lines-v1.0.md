---
title: invoice_lines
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-invoice_lines-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# invoice_lines

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
invoice_id (uuid, not null, FK → http://invoices.id)
sku_id (uuid, not null, FK → http://skus.id)
qty (numeric, not null)
unit_price (numeric, not null, default 0)
line_amount (numeric, not null, default 0)
created_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: INDEX: (tenant_id, invoice_id)
UNIQUE (recommended): (tenant_id, invoice_id, sku_id) if one SKU per invoice line
INDEX: (tenant_id, sku_id)
Last edited time: March 7, 2026 2:30 PM
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

GUARDRAILS:
- Ensure tenant_id matches parent invoice tenant_id
- Do not expose unit_price/line_amount to staff endpoints

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Do not expose price fields (unit_price, line_amount) to staff endpoints.
Enforce tenant_id consistency with parent invoice (API + DB constraint/trigger).
Prefer insert-only behavior post-issuance; corrections via credit/debit note pattern or compensating events.
Spec Link: Financial Documents & Payment Recording Model (../../Product%20Specifications/Specifications/Financial%20Documents%20&%20Payment%20Recording%20Model%2031c76485bdd680a2a7d1c25eace18aff.md)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧾

Line items for invoices. Derived from delivered quantities and SKU catalog. Contains **financial amounts** — **manager/admin only**.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `invoice_id` (uuid, not null, FK → `invoices.id`)
- `sku_id` (uuid, not null, FK → `skus.id`)
- `qty` (numeric, not null)
- `unit_price` (numeric, not null, default 0)
- `line_amount` (numeric, not null, default 0)
- `created_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Mutable (but typically insert-only per invoice issuance)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["dispatch_line_items (qty)"] --> B["pricing rules / contract"]
	B --> C["invoice_lines\n(unit_price, line_amount)"]
	C --> D["invoices totals\n(subtotal/tax/total)"]
	E["Admin/Manager"] --> F["CRUD within tenant"]
	G["Staff"] --> H["Denied (no financials)"]
```

<aside>
🚫

Do not expose `unit_price` / `line_amount` to staff. If staff needs item confirmation, expose only SKU + qty via dispatch tables.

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

- Index: `(tenant_id, invoice_id)`
- Unique (recommended): `(tenant_id, invoice_id, sku_id)` (if one SKU per invoice line)
- Index: `(tenant_id, sku_id)`

## Risk Notes

- Do not expose price fields to staff endpoints.
- Ensure `tenant_id` matches the parent invoice tenant (enforce in API / DB constraint if desired).

## Spec Link

- Link to: `SPEC-EJ-001 Event Journal Architecture` (InvoiceIssued event)