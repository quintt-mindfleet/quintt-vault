---
title: staff_profiles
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-staff_profiles-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion, engineering-added]
---
# staff_profiles

> **`max_shops_per_route` added 2026-09-26** — not part of the original Notion migration. Added for Dispatch Planning Engine Phase 0 (SPEC-DPE-001, DPE Build Plan §Staff capacity ceiling). Independent of `vehicles.max_shops_per_route` — combined via `MIN()` at the Phase 1 eligibility-filter stage, not merged in schema. `NULL` means no staff-specific override; the vehicle cap alone binds. See CHANGELOG.

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
user_id (uuid, null, FK → http://users.id) — optional
full_name (text, not null)
phone (text, null)
status (enum: ACTIVE | INACTIVE, default ACTIVE)
max_shops_per_route (int, null) — DPE staff-level route cap; NULL = no override, vehicle cap binds alone
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: INDEX: (tenant_id, status)
UNIQUE (optional): (tenant_id, user_id) WHERE user_id IS NOT NULL
UNIQUE (optional): (tenant_id, phone) if phone used for staff lookup
Last edited time: March 7, 2026 3:26 AM
Policies: ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id) AND id = current_staff_id(tenant_id)
- UPDATE: Denied (recommended; profile edits via manager)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: current_staff_id(tenant_id) must be correct; any bug can cause staff cross-access.
Avoid staff self-update unless absolutely necessary; prefer manager/RPC-controlled edits.
If user_id is enabled later, ensure uniqueness to prevent multiple staff_profiles per user per tenant.
Spec Link: Tenant Authentication & Authorization Model (../../Product%20Specifications/Specifications/Tenant%20Authentication%20&%20Authorization%20Model%2031976485bdd680008683ea2ae51397c7.md)
Tenant Scoped: Yes
Write Model: Staff-scoped (assigned-only)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧑‍✈️

Represents delivery staff used for dispatch assignment + execution. A `STAFF` membership maps to exactly one `staff_profiles` row per tenant (recommended). Enables staff-scoped RLS without exposing manager/admin data.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `user_id` (uuid, null, FK → `users.id`) — optional; allow “staff login” later
- `full_name` (text, not null)
- `phone` (text, null)
- `status` (text/enum: `ACTIVE | INACTIVE`, not null, default `ACTIVE`)
- `max_shops_per_route` (int, null) — DPE staff-level route-length cap, independent of `vehicles.max_shops_per_route`. Combined via `MIN()` at the Planning Engine's eligibility-filter stage (Phase 1), not merged in schema. `NULL` = no staff-specific override; vehicle cap alone binds. See Risk Notes.
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["auth.uid()"] --> B["tenant_memberships (role=STAFF)"]
	B --> C["current_staff_id(tenant_id)"]
	C --> D["SELECT: id = current_staff_id(tenant_id)\n(self-scope)"]
	E["Admin/Manager"] --> F["CRUD within tenant\nis_admin_or_manager(tenant_id)"]
	G["Writes"] --> H["Prefer manager edits / RPC\n(deny staff UPDATE)"]
```

<aside>
⚠️

RLS safety depends on `current_staff_id(tenant_id)` correctness—treat this helper as security-critical.

</aside>

### RLS posture

- **RLS Enabled:** ✅
- Staff can read only their own staff profile within tenant.
- Admin/Manager can read/manage within tenant.

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id) AND id = current_staff_id(tenant_id)
- UPDATE: Denied (recommended; profile edits via manager)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Index: `(tenant_id, status)`
- Unique (optional but recommended): `(tenant_id, user_id)` where user_id is not null
- Unique (optional): `(tenant_id, phone)` if phone used for staff lookup

## Risk Notes

- `current_staff_id(tenant_id)` helper must be correct; if it returns wrong id, staff can access others.
- Avoid staff updating their own profile directly unless necessary (keep writes controlled).
- `max_shops_per_route` is nullable by design — do not backfill a default value; `NULL` is a meaningful "no override" state, not missing data.

## Spec Link

- Link to: `SPEC-DPE-001 Dispatch Planning Engine` (staff assignment)
- Link to: `SPEC-AUTH-001 Tenant Authentication & Authorization Model`

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-09-26 | Added `max_shops_per_route` (int, null) — Dispatch Planning Engine Phase 0, SPEC-DPE-001 / DPE Build Plan. Staff-level route cap, independent of `vehicles.max_shops_per_route`; combined via `MIN()` at Phase 1 eligibility-filter stage. | ctopod (Engineering) |