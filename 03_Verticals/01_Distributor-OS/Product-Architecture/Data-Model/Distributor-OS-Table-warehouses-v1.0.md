---
title: warehouses
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-25
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
  - "[[Distributor-OS-Table-vehicles-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-warehouses-v1.0.md
tags: [distributor-os, data-model, rls, engineering-added]
---
# warehouses

> **Added 2026-09-25, not part of the original 20-table Notion migration**
> (same batch as `vehicles`, committed separately). Filling a gap in
> already-Approved canon: SPEC-DPE-001 and P1-DPE-001 list `warehouses`
> as a Planning Engine data dependency, but no table was ever added
> during the D82 reconciliation.
>
> **v1 scope limitation, stated plainly:** this table has no consumer
> yet. `inventory_batches` has no `warehouse_id` column — no multi-
> warehouse inventory tracking exists. The Planning Engine has no route-
> origin logic that reads from this table. It exists now so the schema
> is ready; wiring it in is future work, same discipline as `vehicles`
> not yet being linked to `dispatch_assignments`.

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → `tenants.id`)
name (text, not null)
address (text, null)
geo_lat (numeric, not null)
geo_lng (numeric, not null)
geo_precision (enum: ROOFTOP | APPROX | UNKNOWN, default UNKNOWN)
status (enum: ACTIVE | INACTIVE, default ACTIVE)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: September 25, 2026
Indexes: PK: (id)
INDEX: (tenant_id, status)
INDEX: (tenant_id, geo_lat, geo_lng)
Last edited time: September 25, 2026
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id)
- INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: No consumer wired yet — see the note above. Do not assume multi-warehouse inventory tracking exists just because this table does; inventory_batches remains warehouse-agnostic until a separate schema/RPC change adds that link.
STAFF read-only chosen deliberately over shops' join-based pattern (staff see only their assigned route's shops) — no staff-to-warehouse relationship exists to join against yet. If route-origin visibility becomes a real need, add a join-based policy then, matching how vehicles' dispatch_assignments link is deferred until actually consumed.
Spec Link: Dispatch Planning Engine (SPEC-DPE-001), Dispatch Planning Engine component (P1-DPE-001)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🏭

Tenant-scoped warehouse/depot registry, referenced by SPEC-DPE-001 as a Planning Engine input (route origin points, potential future multi-warehouse inventory sourcing). Exists now to close the canon gap; not yet consumed by any built code.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `name` (text, not null)
- `address` (text, null)
- `geo_lat` (numeric, not null)
- `geo_lng` (numeric, not null)
- `geo_precision` (text/enum, not null, default `UNKNOWN`) — `ROOFTOP | APPROX | UNKNOWN`, same pattern as `shops`
- `status` (text/enum, not null, default `ACTIVE`) — `ACTIVE | INACTIVE`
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

Same pattern class as `vehicles` and `skus`: simple tenant-wide admin/manager CRUD, staff read-only. Not the join-based pattern `shops` uses, since no staff-route-to-warehouse relationship exists yet to join against.

</aside>

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-25 | Initial creation. Added alongside `vehicles` to close a gap between already-Approved canon (SPEC-DPE-001, P1-DPE-001) and the D82 20-table reconciliation. No consumer wired yet — see the scope-limitation note at the top of this page. | ctopod (Engineering) |