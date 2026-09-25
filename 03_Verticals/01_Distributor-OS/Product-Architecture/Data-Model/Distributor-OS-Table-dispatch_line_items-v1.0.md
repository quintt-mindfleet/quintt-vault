---
title: dispatch_line_items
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_line_items-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# dispatch_line_items

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
dispatch_stop_id (uuid, not null, FK → dispatch_http://stops.id)
dispatch_version (int, not null)
sku_id (uuid, not null, FK → http://skus.id)
qty (numeric, not null)
source (enum: EXPLICIT | FORECAST | OVERRIDE)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE (recommended): (tenant_id, dispatch_stop_id, sku_id, dispatch_version)
INDEX: (tenant_id, sku_id)
INDEX: (tenant_id, dispatch_stop_id)
Last edited time: March 7, 2026 3:28 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/DELETE: RPC-only (creates versioned rows per stop)
- UPDATE: RPC-only (override workflow; no in-place mutation of old versions)

STAFF:
- SELECT: is_staff(tenant_id) AND EXISTS (dispatch_stops → dispatch_assignments where staff_id = current_staff_id(tenant_id))
- INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- On override: create new rows for dispatch_version + 1; do not mutate old rows
- Pricing: not stored here

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Staff should never see pricing—keep only qty + sku reference.
Versioning rule: no in-place updates on override; new version rows only.
Validate staff visibility through assignment join (not just tenant_id).
Spec Link: Dispatch Planning Engine` (../../Product%20Specifications/Specifications/Dispatch%20Planning%20Engine%60%2031976485bdd68067a47ed70baa0ec520.md), Dispatch Versioning & Artifact Integrity (../../Product%20Specifications/Specifications/Dispatch%20Versioning%20&%20Artifact%20Integrity%2031a76485bdd6803da19eccc9f570eb87.md)
Tenant Scoped: Yes
Write Model: RPC-only writes (Security Definer)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧾

SKU quantities per stop for execution + invoicing. Derived from hybrid demand logic + FIFO allocation + overrides. Supports staff read-only view (optional) and invoice generation post-completion.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `dispatch_stop_id` (uuid, not null, FK → `dispatch_stops.id`)
- `dispatch_version` (int, not null)
- `sku_id` (uuid, not null, FK → `skus.id`)
- `qty` (numeric, not null)
- `source` (text/enum: `EXPLICIT | FORECAST | OVERRIDE`, not null)
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Versioned

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["Hybrid demand logic + FIFO allocation"] --> B["dispatch_line_items\n(per stop × sku)"]
	C["Staff visibility"] --> D["EXISTS dispatch_stops → dispatch_assignments\nassigned-only"]
	E["Override"] --> F["dispatch_version++"]
	F --> G["New line-item rows\n(old versions remain)"]
	H["Pricing"] --> I["Not stored here\n(avoid leakage)"]
```

<aside>
🚫

**No pricing in this table.** Staff sees only `qty` + `sku_id` (and SKU name via `skus`).

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/DELETE: RPC-only (creates versioned rows per stop)
- UPDATE: RPC-only (override workflow; no in-place mutation of old versions)

STAFF:
- SELECT: is_staff(tenant_id) AND EXISTS (
    SELECT 1
    FROM dispatch_stops ds
    JOIN dispatch_assignments da ON da.id = ds.assignment_id
    WHERE ds.id = dispatch_line_items.dispatch_stop_id
      AND ds.tenant_id = dispatch_line_items.tenant_id
      AND da.staff_id = current_staff_id(dispatch_line_items.tenant_id)
  )
- INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique (recommended): `(tenant_id, dispatch_stop_id, sku_id, dispatch_version)`
- Index: `(tenant_id, sku_id)`
- Index: `(tenant_id, dispatch_stop_id)`

## Risk Notes

- Staff should not see pricing. Keep only qty + sku reference.
- On override, do not mutate old version rows; create new version rows.

## Spec Link

- Link to: `SPEC-DPE-001 Dispatch Planning Engine`
- Link to: `SPEC-INV-001 Inventory Allocation & FIFO Ledger`
- Link to: `SPEC-OVR-001 Override Governance System`