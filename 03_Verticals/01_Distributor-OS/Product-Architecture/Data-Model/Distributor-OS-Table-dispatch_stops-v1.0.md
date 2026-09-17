---
title: dispatch_stops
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_stops-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# dispatch_stops

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
dispatch_run_id (uuid, not null, FK → dispatch_http://runs.id)
assignment_id (uuid, not null, FK → dispatch_http://assignments.id)
dispatch_version (int, not null)
shop_id (uuid, not null, FK → http://shops.id)
stop_order (int, not null)
status (enum: PENDING | ARRIVED | DELIVERED | FAILED | SKIPPED, default PENDING)
arrived_at (timestamptz, null)
delivered_at (timestamptz, null)
failed_reason (text, null)
note (text, null)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE (required): (tenant_id, assignment_id, dispatch_version, stop_order)
INDEX: (tenant_id, dispatch_run_id, dispatch_version)
INDEX: (tenant_id, shop_id, created_at desc)
Last edited time: March 7, 2026 3:28 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/DELETE: RPC-only (creates new version rows on overrides)
- UPDATE: RPC-only (status transitions + version validation)

STAFF:
- SELECT: is_staff(tenant_id) AND EXISTS (dispatch_assignments where id=assignment_id and staff_id=current_staff_id(tenant_id))
- UPDATE: RPC-only (only mutable columns: status/timestamps/reason/note; validate dispatch_version)
- INSERT/DELETE: Denied

IMMUTABILITY:
- Structural immutability: stop_order/shop_id/assignment_id never change for a version
- Overrides create new rows for dispatch_version + 1

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Primary staff execution surface; lock down updates to status/timestamps only.
Prevent “jump back”: reject updates where dispatch_version != current assignment/run version.
Handle post-override writes with VERSION_CONFLICT at API.
Never allow staff to update assignment_id, stop_order, shop_id.
Spec Link: Dispatch Planning Engine` (../../Product%20Specifications/Specifications/Dispatch%20Planning%20Engine%60%2031976485bdd68067a47ed70baa0ec520.md), Dispatch Versioning & Artifact Integrity (../../Product%20Specifications/Specifications/Dispatch%20Versioning%20&%20Artifact%20Integrity%2031a76485bdd6803da19eccc9f570eb87.md)
Tenant Scoped: Yes
Write Model: RPC-only writes (Security Definer)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧾

Ordered list of delivery stops for a staff assignment. **Primary execution surface** for staff actions (Arrived/Delivered/Failed/Skipped). Must be safe under overrides and prevent “jump back” via version pinning.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `dispatch_run_id` (uuid, not null, FK → `dispatch_runs.id`)
- `assignment_id` (uuid, not null, FK → `dispatch_assignments.id`)
- `dispatch_version` (int, not null)
- `shop_id` (uuid, not null, FK → `shops.id`)
- `stop_order` (int, not null) — strictly increasing per assignment per version
- `status` (text/enum: `PENDING | ARRIVED | DELIVERED | FAILED | SKIPPED`, not null, default `PENDING`)
- `arrived_at` (timestamptz, null)
- `delivered_at` (timestamptz, null)
- `failed_reason` (text, null)
- `note` (text, null)
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Versioned (rows created per version; staff updates only status/timestamps)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["dispatch_assignments\n(staff boundary)"] --> B["dispatch_stops\n(ordered list)"]
	B --> C["Staff UPDATE\nstatus/timestamps only"]
	C --> D["RPC validates\ndispatch_version + ownership"]
	E["Manager override"] --> F["dispatch_version++"]
	F --> G["New stop rows\n(new version)"]
	H["Late staff write"] --> I["VERSION_CONFLICT\n(reject jump-back)"]
```

<aside>
🚨

To prevent “jump back”, staff writes must be **version-pinned**: reject updates unless `dispatch_version` matches the current version for the assignment/run.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id) AND EXISTS (
    SELECT 1
    FROM dispatch_assignments da
    WHERE da.id = dispatch_stops.assignment_id
      AND da.tenant_id = dispatch_stops.tenant_id
      AND da.staff_id = current_staff_id(dispatch_stops.tenant_id)
  )
- UPDATE: Recommended via RPC only (validate dispatch_version + lifecycle)
- INSERT/DELETE: Denied

IMMUTABILITY:
- Old versions are never mutated structurally; overrides create new version rows.

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique (required): `(tenant_id, assignment_id, dispatch_version, stop_order)`
- Index: `(tenant_id, dispatch_run_id, dispatch_version)`
- Index: `(tenant_id, shop_id, created_at desc)`
- Optional unique: `(tenant_id, dispatch_run_id, dispatch_version, id)` (usually redundant due PK)

## Risk Notes

- Staff writes must validate `dispatch_version` and that stop belongs to staff assignment.
- Do not allow staff to update `assignment_id`, `stop_order`, `shop_id` (API/RPC enforced).
- Race condition risk: staff updates arriving after manager override; handle via VERSION_CONFLICT at API.

## Spec Link

- Link to: `SPEC-DV-001 Dispatch Versioning & Artifact Integrity`
- Link to: `SPEC-OVR-001 Override Governance System`