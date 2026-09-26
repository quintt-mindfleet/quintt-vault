---
title: dispatch_assignments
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
  - "[[Distributor-OS-Table-vehicles-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_assignments-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion, engineering-added]
---
# dispatch_assignments

> **`vehicle_id` added 2026-09-26** — not part of the original Notion migration. Added for Dispatch Planning Engine Phase 1 (SPEC-DPE-001, Stage 4: Staff Assignment). Links a staff assignment to the vehicle used for that run, closing the gap the `vehicles` table page (D98) explicitly deferred to this moment. Nullable FK, `ON DELETE RESTRICT`. See CHANGELOG.

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
dispatch_run_id (uuid, not null, FK → dispatch_http://runs.id)
dispatch_version (int, not null)
staff_id (uuid, not null, FK → staff_http://profiles.id)
vehicle_id (uuid, null, FK → vehicles.id, ON DELETE RESTRICT)
stops_count (int, default 0)
distance_est_km (numeric, null)
sla_risk_score (numeric, null)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE (recommended): (tenant_id, dispatch_run_id, dispatch_version, staff_id)
INDEX: (tenant_id, staff_id, dispatch_run_id)
INDEX: (tenant_id, dispatch_run_id, dispatch_version)
Last edited time: March 7, 2026 3:28 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT: RPC-only (creates versioned assignments for a dispatch_run)
- UPDATE/DELETE: RPC-only (override workflow; no in-place mutations)

STAFF:
- SELECT: is_staff(tenant_id) AND staff_id = current_staff_id(tenant_id)
- INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- Versioning: overrides create new rows for dispatch_version + 1 (no in-place updates)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: RLS boundary for staff visibility—never widen staff reads to tenant scope.
Enforce versioning rule: no in-place assignment updates on override.
If staff_id mapping is wrong, staff can read another staff route; treat current_staff_id() as security-critical.
Spec Link: Dispatch Planning Engine` (../../Product%20Specifications/Specifications/Dispatch%20Planning%20Engine%60%2031976485bdd68067a47ed70baa0ec520.md), Dispatch Versioning & Artifact Integrity (../../Product%20Specifications/Specifications/Dispatch%20Versioning%20&%20Artifact%20Integrity%2031a76485bdd6803da19eccc9f570eb87.md)
Tenant Scoped: Yes
Write Model: RPC-only writes (Security Definer)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧭

Per-staff assignment inside a dispatch run. This table is the **RLS boundary** for staff visibility: staff can only see rows where `staff_id = current_staff_id(tenant_id)`.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `dispatch_run_id` (uuid, not null, FK → `dispatch_runs.id`)
- `dispatch_version` (int, not null) — denormalized for safety
- `staff_id` (uuid, not null, FK → `staff_profiles.id`)
- `vehicle_id` (uuid, null, FK → `vehicles.id`, `ON DELETE RESTRICT`) — DPE Phase 1 Stage 4 (Staff Assignment). Nullable: an assignment can exist before a vehicle is chosen, or under a fallback flow with no vehicle recorded. Combined with `vehicles.capacity_units`/`max_shops_per_route` and `staff_profiles.max_shops_per_route` (`MIN()`, per D103) to enforce capacity constraints during assignment.
- `stops_count` (int, not null, default 0)
- `distance_est_km` (numeric, null)
- `sla_risk_score` (numeric, null)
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
	A["dispatch_runs"] --> B["dispatch_assignments\n(one per staff)"]
	B --> C["dispatch_stops\n(via assignment_id)"]
	D["Staff session"] --> E["current_staff_id(tenant_id)"]
	E --> F["SELECT: staff_id = current_staff_id(tenant_id)"]
	G["Override"] --> H["dispatch_version++\nnew assignment rows"]
```

<aside>
🚨

This table is the staff visibility boundary. Do not allow staff reads based only on tenant_id; always require staff_id match.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id) AND staff_id = current_staff_id(tenant_id)
- INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique (recommended): `(tenant_id, dispatch_run_id, dispatch_version, staff_id)`
- Index: `(tenant_id, staff_id, dispatch_run_id)`
- Index: `(tenant_id, dispatch_run_id, dispatch_version)`

## Risk Notes

- Versioning rule: do not mutate assignments in-place on override; create new rows for `dispatch_version + 1`.
- Staff access must remain assignment-bound; never widen staff reads to tenant scope.
- `vehicle_id IS NULL` does not mean unconstrained — it means no vehicle has been assigned yet at this point in the pipeline. The capacity check itself (D102) treats a vehicle with `capacity_units IS NULL` as excluded from selection; this is a separate null, at a different stage.

## Spec Link

- Link to: `SPEC-DPE-001 Dispatch Planning Engine`
- Link to: `SPEC-DV-001 Dispatch Versioning & Artifact Integrity`

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-09-26 | Added `vehicle_id` (uuid, null, FK → `vehicles.id`, `ON DELETE RESTRICT`) — Dispatch Planning Engine Phase 1, SPEC-DPE-001 Stage 4 (Staff Assignment). Closes the link `vehicles` (D98) explicitly deferred. | ctopod (Engineering) |