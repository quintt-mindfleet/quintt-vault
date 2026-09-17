---
title: skus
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-skus-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# skus

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
sku_code (text, null) — optional external code
name (text, not null)
uom (enum: L | ML | KG | PCS)
is_active (boolean, default true)
is_perishable (boolean, default true)
shelf_life_days (int, null)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE (recommended): (tenant_id, name) OR (tenant_id, sku_code) if sku_code used
INDEX: (tenant_id, is_active)
Optional: (tenant_id, is_perishable)
Last edited time: March 7, 2026 3:26 AM
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id)
- INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Safe for staff read if SKU names already appear in route line items.
Do not store pricing here unless finance governance is ready.
Keep SKU catalog deterministic and minimal (not ERP-grade).
Spec Link: Inventory Allocation & FIFO Ledger (../../Product%20Specifications/Specifications/Inventory%20Allocation%20&%20FIFO%20Ledger%2031976485bdd6800f89d2e30d46f2f83a.md)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧾

Tenant-scoped SKU catalog used by dispatch planning, inventory allocation, invoicing, and staff delivery display (**read-only**). This is *not* an ERP-grade item master—only what MindFleet needs for deterministic execution.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `sku_code` (text, null) — optional external code
- `name` (text, not null)
- `uom` (text/enum, not null) — e.g., `L`, `ML`, `KG`, `PCS`
- `is_active` (boolean, not null, default true)
- `is_perishable` (boolean, not null, default true)
- `shelf_life_days` (int, null) — optional
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["Admin/Manager"] --> B["CRUD within tenant\nis_admin_or_manager(tenant_id)"]
	C["Staff"] --> D["Read-only\nis_staff(tenant_id)"]
	E["Writes"] --> F["Staff writes denied\nService role allowed"]
```

<aside>
💡

Keep this table **pricing-free** and **minimal**; pricing belongs in finance-governed tables.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id)
- INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique (recommended): `(tenant_id, name)` OR `(tenant_id, sku_code)` if sku_code used
- Index: `(tenant_id, is_active)`
- Optional: `(tenant_id, is_perishable)`

## Risk Notes

- Staff can read SKUs safely if you already expose SKU names in route line items.
- Do not store pricing here unless you are ready for finance governance.

## Spec Link

- Link to: `SPEC-INV-001 Inventory Allocation & FIFO Ledger`
- Link to: `SPEC-DPE-001 Dispatch Planning Engine`