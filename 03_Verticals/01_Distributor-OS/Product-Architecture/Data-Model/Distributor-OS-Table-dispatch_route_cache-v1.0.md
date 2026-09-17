---
title: dispatch_route_cache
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_route_cache-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# dispatch_route_cache

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
dispatch_run_id (uuid, not null, FK → dispatch_http://runs.id)
dispatch_version (int, not null)
staff_id (uuid, not null, FK → staff_http://profiles.id)
assignment_id (uuid, null, FK → dispatch_http://assignments.id)
route_polyline (text, not null) — encoded polyline or GeoJSON
distance_km (numeric, default 0)
duration_min (numeric, default 0)
osrm_profile (text, default 'car')
osrm_response_hash (text, not null)
generated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE (required): (tenant_id, dispatch_run_id, dispatch_version, staff_id)
INDEX: (tenant_id, dispatch_run_id, dispatch_version)
INDEX: (tenant_id, staff_id, generated_at desc)
Last edited time: March 7, 2026 3:30 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied (recommended; backend only)

STAFF:
- SELECT: is_staff(tenant_id) AND staff_id = current_staff_id(tenant_id)
- INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)
- Invalidation via dispatch_version++

SERVICE ROLE:
- INSERT: Allowed (route generation worker)
RLS Enabled: Yes
Risk Notes: Never allow clients to write this table; route generation must be backend/service-role only.
Pick one geometry format and freeze it (encoded polyline recommended).
Cache invalidation is via version increment, not update-in-place (prevents route jumping).
Spec Link: Routing Cache Strategy (../../Product%20Specifications/Specifications/Routing%20Cache%20Strategy%2031a76485bdd680e7a3adc05242ac53e7.md), Routing Gateway & Worker Pool (../../Product%20Specifications/Specifications/Routing%20Gateway%20&%20Worker%20Pool%2031a76485bdd680acb9dad98679b016df.md), OSRM Routing Infrastructure (../../Product%20Specifications/Specifications/OSRM%20Routing%20Infrastructure%2031a76485bdd680fea6ace23d55ae2d19.md)
Tenant Scoped: Yes
Write Model: Append-only ledger
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🗺️

Cached route geometry + derived metrics per staff assignment per dispatch version. Prevents route recomputation, stabilizes staff UI, and blocks “route jumping back” by pinning to `(dispatch_run_id, dispatch_version, staff_id)`.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `dispatch_run_id` (uuid, not null, FK → `dispatch_runs.id`)
- `dispatch_version` (int, not null)
- `staff_id` (uuid, not null, FK → `staff_profiles.id`)
- `assignment_id` (uuid, null, FK → `dispatch_assignments.id`) — optional but useful
- `route_polyline` (text, not null) — encoded polyline or GeoJSON (choose one)
- `distance_km` (numeric, not null, default 0)
- `duration_min` (numeric, not null, default 0)
- `osrm_profile` (text, not null, default 'car')
- `osrm_response_hash` (text, not null)
- `generated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Append-only per version (effectively immutable; regenerate by inserting new row for new version)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["dispatch_assignments"] --> B["route generation worker"]
	B --> C["dispatch_route_cache\n(insert new row)"]
	C --> D["Staff reads\nby staff_id + version"]
	E["Manager override"] --> F["dispatch_version++"]
	F --> G["New cache rows\n(old remain)"]
	H["UPDATE/DELETE"] --> I["No policies => denied\n(immutability)"]
```

<aside>
🚫

Do not allow client writes. Cache invalidation must happen only by `dispatch_version++` (never update-in-place).

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied (recommended; backend only)

STAFF:
- SELECT: is_staff(tenant_id) AND staff_id = current_staff_id(tenant_id)
- INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed (route generation worker)
```

## Indexing Strategy

- Unique (required): `(tenant_id, dispatch_run_id, dispatch_version, staff_id)`
- Index: `(tenant_id, dispatch_run_id, dispatch_version)`
- Index: `(tenant_id, staff_id, generated_at desc)`

## Risk Notes

- Never let clients write this table. Only server job/service role.
- Pick exactly one geometry format and freeze it (encoded polyline is simplest).
- Cache invalidation is via version increment, not update-in-place.

## Spec Link

- Link to: `SPEC-RGW-001 Routing Gateway & Worker Pool`
- Link to: `SPEC-OSRM-001 OSRM Routing Infrastructure`
- Link to: `SPEC-DV-001 Dispatch Versioning & Artifact Integrity`
- Link to: `SPEC-RCACHE-001 Routing Cache Strategy`