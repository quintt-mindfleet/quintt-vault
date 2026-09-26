---
title: shop_sku_profiles
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-26
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
  - "[[Distributor-OS-Table-shops-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-shop_sku_profiles-v1.0.md
tags: [distributor-os, data-model, rls, engineering-added]
---
# shop_sku_profiles

> **Added 2026-09-26, not part of the original 20-table Notion migration.**
> Named as an optional v1 data dependency in `P1-DPE-001` (component doc)
> but never built until now. Realizes **DR** ("explicit SKU quantities")
> demand for the Dispatch Planning Engine's Stage 2 (Build Demand),
> per Founder decision 2026-09-26: DR is a **persistent per-shop standing
> profile** ("shop X always wants ~N units of SKU Y until changed"), not
> a per-run input parameter. See Charter D108.

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → `tenants.id`, ON DELETE CASCADE)
shop_id (uuid, not null, FK → `shops.id`, ON DELETE CASCADE)
sku_id (uuid, not null, FK → `skus.id`, ON DELETE CASCADE)
standing_qty (numeric, not null, CHECK > 0) — the shop's declared standing demand for this SKU
status (enum: ACTIVE | PAUSED, not null, default ACTIVE)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: September 26, 2026
Indexes: PK: (id)
UNIQUE: (tenant_id, shop_id, sku_id)
INDEX: (tenant_id, shop_id, status)
Last edited time: September 26, 2026
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: FK behavior is deliberately CASCADE (not RESTRICT) on both shop_id and sku_id — a profile row is the join itself, not an independent reference to something with its own operational lifecycle (unlike inventory_batches.warehouse_id or dispatch_assignments.vehicle_id, both RESTRICT since those referenced rows have live operational meaning worth protecting).
standing_qty has no null state and no zero-or-negative state by design — a demand profile with no meaningful quantity isn't a demand signal at all; deleting the row is the correct way to remove a demand line, not nulling or zeroing its quantity. DB-enforced via CHECK (standing_qty > 0).
STAFF has zero access — this is standing commercial configuration, not an execution-surface concern, same posture as inventory_batches.
Spec Link: Dispatch Planning Engine (SPEC-DPE-001), Dispatch Planning Engine component (P1-DPE-001)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
📋

Tenant-scoped standing demand configuration: how much of a given SKU a shop is expected to order each dispatch cycle, absent any forecasting. This is the DPE's **DR** (explicit demand) input for Stage 2 (Build Demand) — distinct from **IR** (inferred demand, Phase 4's rolling-average-over-`invoice_lines` fallback).

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`, `ON DELETE CASCADE`)
- `shop_id` (uuid, not null, FK → `shops.id`, `ON DELETE CASCADE`)
- `sku_id` (uuid, not null, FK → `skus.id`, `ON DELETE CASCADE`)
- `standing_qty` (numeric, not null, `CHECK (standing_qty > 0)`) — the shop's declared standing demand for this SKU, every cycle, until changed
- `status` (text/enum: `ACTIVE | PAUSED`, not null, default `ACTIVE`) — pausing suspends a line item from Stage 2 demand-building without deleting the row's history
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
	C["Staff"] --> D["No access\n(standing commercial config, not execution surface)"]
	E["Writes"] --> F["Staff denied entirely\nService role allowed"]
```

<aside>
💡

Same pattern class as `inventory_batches`: admin/manager can read and manage, staff has zero visibility. Unlike `vehicles`/`warehouses` (staff read-only), there's no execution-surface reason for staff to see standing demand configuration.

</aside>

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-26 | Initial creation. Realizes DR demand for DPE Phase 1 Stage 2, per Founder decision: persistent per-shop standing profile, not per-run input. Named as an optional v1 dependency in `P1-DPE-001` but never built until this decision. | ctopod (Engineering) |
