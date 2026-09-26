---
title: shops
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-shops-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion, engineering-added]
---
# shops

> **`priority_tier` added 2026-09-26** — not part of the original Notion migration. Added for Dispatch Planning Engine Phase 0 (SPEC-DPE-001, DPE Build Plan Decision A). Mechanism: drives assignment ordering, drop-order under overcapacity, and feeds `sla_risk_score`. See CHANGELOG.

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
name (text, not null)
address (text, null)
phone (text, null)
geo_lat (numeric/float, not null)
geo_lng (numeric/float, not null)
geo_precision (enum: ROOFTOP | APPROX | UNKNOWN, default UNKNOWN)
cadence (jsonb, null allowed) — shape: {"days": ["MON", "THU", ...]}, ISO 3-letter day codes; Founder-confirmed 2026-09-26 for DPE Phase 1 Stage 1 (Shop Selection)
status (enum: ACTIVE | INACTIVE, default ACTIVE)
priority_tier (smallint, not null, default 1) — 1 = highest priority; drives DPE assignment ordering, drop-order, and sla_risk_score input
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: INDEX: (tenant_id, status)
INDEX: (tenant_id, geo_lat, geo_lng)
Optional: (tenant_id, name)
Optional: PostGIS geospatial index later
Last edited time: March 7, 2026 3:26 AM
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id) AND EXISTS (dispatch_stops → dispatch_assignments where staff_id = current_staff_id(tenant_id))
- INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Minimize staff shop visibility; do not leak full shop list.
For offline UX, use API-controlled projections (not broader RLS).
Ensure the assignment join path is correct; wrong joins can broaden staff visibility.
Spec Link: Dispatch Planning Engine` (../../Product%20Specifications/Specifications/Dispatch%20Planning%20Engine%60%2031976485bdd68067a47ed70baa0ec520.md)
Tenant Scoped: Yes
Write Model: Staff-scoped (assigned-only)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🏪

Tenant-scoped delivery endpoints and commercial entities. Used by dispatch planning, routing, cadence enforcement, credit heuristics, and invoicing.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `name` (text, not null)
- `address` (text, null)
- `phone` (text, null)
- `geo_lat` (numeric/float, not null)
- `geo_lng` (numeric/float, not null)
- `geo_precision` (text/enum: `ROOFTOP | APPROX | UNKNOWN`, default `UNKNOWN`)
- `cadence` (jsonb, null allowed) — day-of-week array: `{"days": ["MON", "THU", ...]}`, three-letter ISO day codes. Founder-confirmed 2026-09-26 for DPE Phase 1 Stage 1 (Shop Selection): a shop is due for a `dispatch_run.dispatch_date` when that date's day-of-week appears in `cadence.days`. `NULL` cadence = shop never selected by the automated engine (manual-only).
- `status` (text/enum: `ACTIVE | INACTIVE`, not null, default `ACTIVE`)
- `priority_tier` (smallint, not null, default `1`) — ordinal, `1` = highest. Drives DPE assignment ordering, drop-order under capacity constraints, and `sla_risk_score` input. No DB-enforced upper bound (business-defined tier count). See Risk Notes.
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["Admin/Manager"] --> B["CRUD within tenant\nis_admin_or_manager(tenant_id)"]
	C["Staff"] --> D["Assigned-only read\nEXISTS dispatch_stops → dispatch_assignments"]
	D --> E["da.staff_id = current_staff_id(shops.tenant_id)"]
	F["Writes"] --> G["Staff writes denied\nService role allowed"]
```

<aside>
🔎

If staff needs a wider shop list for UX, prefer an API endpoint that returns a safe, minimal projection instead of relaxing RLS.

</aside>

### RLS posture

- **RLS Enabled:** ✅
- Admin/Manager: full within tenant
- Staff: read-only limited to shops they are assigned in current dispatch (recommended)

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id) AND EXISTS (
    SELECT 1
    FROM dispatch_stops ds
    JOIN dispatch_assignments da ON da.id = ds.assignment_id
    WHERE ds.tenant_id = shops.tenant_id
      AND ds.shop_id = shops.id
      AND da.staff_id = current_staff_id(shops.tenant_id)
  )
- INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Index: `(tenant_id, status)`
- Index: `(tenant_id, geo_lat, geo_lng)` (geo filtering)
- Optional: `(tenant_id, name)` for search
- Optional: geospatial index if using PostGIS later

## Risk Notes

- Staff shop visibility should be minimal; do not leak full shop list to staff.
- If staff app needs shop list for offline UX, use API-controlled projection rather than broad RLS relaxations.
- `priority_tier` is `NOT NULL DEFAULT 1` — no null-handling ambiguity by construction.
- `cadence IS NULL` means the shop is excluded from DPE Stage 1 automated selection entirely (not "due every day" or "due no days") — a deliberate opt-out state, same exclude-on-null principle as D102's vehicle capacity rule.

## Spec Link

- Link to: `SPEC-DPE-001 Dispatch Planning Engine`
- Link to: `SPEC-ROUTE-001 Routing Optimization Strategy`
- Link to: `SPEC-OSRM-001 OSRM Routing Infrastructure`

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-09-26 | Added `priority_tier` (smallint, not null, default 1) — Dispatch Planning Engine Phase 0, SPEC-DPE-001 / DPE Build Plan Decision A. Drives assignment ordering, drop-order under capacity constraints, and feeds `sla_risk_score`. | ctopod (Engineering) |
| v1.0.2 | 2026-09-26 | Pinned `cadence` (jsonb) shape: `{"days": [...]}` day-of-week array. Founder-confirmed for DPE Phase 1 Stage 1 (Shop Selection). No schema change — column already existed; this documents its first-ever specified contract. See Charter D106. | ctopod (Engineering) |