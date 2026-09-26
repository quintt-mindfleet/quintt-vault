---
title: vehicles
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-vehicles-v1.0.md
tags: [distributor-os, data-model, rls, engineering-added]
---
# vehicles

> **Added 2026-09-25, not part of the original 20-table Notion migration.**
> Filling a gap in already-Approved canon: SPEC-DPE-001 (Dispatch Planning
> Engine) and its component doc P1-DPE-001 both require vehicle-capacity
> data as a planning input, but no `vehicles` table was ever added during
> the D82 schema reconciliation. This page follows the same structure and
> conventions as every other table page in this registry.

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → `tenants.id`)
label (text, not null) — plate number or vehicle nickname
vehicle_type (enum: BIKE | VAN | THREE_WHEELER | TRUCK | OTHER, not null, default VAN)
capacity_units (numeric, null) — v1 simplification, see Risk Notes
max_shops_per_route (int, null)
status (enum: ACTIVE | MAINTENANCE | INACTIVE, default ACTIVE)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: September 25, 2026
Indexes: PK: (id)
INDEX: (tenant_id, status)
Last edited time: September 25, 2026
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id)
- INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: capacity_units is a v1 simplification — a single scalar budget, not SKU-UOM-aware weight/volume modeling. Sufficient for max-shops/max-load style planning constraints, not for precise volumetric packing; revisit if that precision is ever needed.
Linked to `dispatch_assignments` via `vehicle_id` as of 2026-09-26 (DPE Phase 1, Stage 4: Staff Assignment). The link is nullable — an assignment can exist without a vehicle chosen yet.
No permanent staff-to-vehicle assignment is modeled; a vehicle may be used by different staff on different dispatch runs. If a fixed mapping is ever needed, add it then, not speculatively now.
Spec Link: Dispatch Planning Engine (SPEC-DPE-001), Dispatch Planning Engine component (P1-DPE-001)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🚚

Tenant-scoped fleet registry used by the Dispatch Planning Engine's capacity-constraint step (per-vehicle max load / max shops per route). Not an ERP-grade fleet-management table — only what the Planning Engine needs for deterministic capacity constraints.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `label` (text, not null) — plate number or vehicle nickname
- `vehicle_type` (text/enum, not null, default `VAN`) — `BIKE | VAN | THREE_WHEELER | TRUCK | OTHER`
- `capacity_units` (numeric, null) — see Risk Notes above for v1 scope limitation
- `max_shops_per_route` (int, null)
- `status` (text/enum, not null, default `ACTIVE`) — `ACTIVE | MAINTENANCE | INACTIVE`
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

Same pattern class as `skus`: tenant-wide admin/manager CRUD, staff read-only, deny-by-default otherwise.

</aside>

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-25 | Initial creation. Added to close a gap between already-Approved canon (SPEC-DPE-001, P1-DPE-001) and the D82 20-table reconciliation, which never included this table despite the Planning Engine spec requiring it. | ctopod (Engineering) |
| v1.0.1 | 2026-09-26 | Corrected stale claim: `dispatch_assignments.vehicle_id` now exists (DPE Phase 1, Stage 4). Updated Risk Notes from "not yet linked" to reflect the live link. | ctopod (Engineering) |