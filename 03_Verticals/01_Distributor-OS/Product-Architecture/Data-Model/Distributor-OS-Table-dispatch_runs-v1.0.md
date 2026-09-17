---
title: dispatch_runs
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_runs-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# dispatch_runs

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
dispatch_date (date, not null)
status (enum: PLANNED | APPROVED | IN_PROGRESS | COMPLETED | CANCELLED)
dispatch_version (int, default 1)
locked_at (timestamptz, null)
started_at (timestamptz, null)
approved_at (timestamptz, null)
completed_at (timestamptz, null)
inputs_hash (text, not null)
objective_config (jsonb, null)
created_by_user_id (uuid, null, FK → http://users.id)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE (recommended): (tenant_id, dispatch_date) for active runs
If multiple runs/day later: (tenant_id, dispatch_date, run_seq)
INDEX: (tenant_id, status, dispatch_date desc)
INDEX: (tenant_id, dispatch_date desc)
Last edited time: March 7, 2026 3:28 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT: is_admin_or_manager(tenant_id)
- UPDATE: RPC-only (enforce state machine + dispatch_version rules)
- DELETE: Denied (recommended)

STAFF:
- SELECT: is_staff(tenant_id) AND EXISTS (dispatch_assignments where staff_id = current_staff_id(tenant_id) and dispatch_run_id = dispatch_http://runs.id)
- INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- After APPROVED: no silent recompute; changes require override workflow + dispatch_version++

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Critical invariant: no silent recompute after APPROVED.
Enforce status transitions + version increments in API/RPC.
inputs_hash must be stable for determinism tests.
Ensure staff visibility only via assignment join.
Spec Link: Dispatch Planning Engine` (../../Product%20Specifications/Specifications/Dispatch%20Planning%20Engine%60%2031976485bdd68067a47ed70baa0ec520.md), Dispatch Versioning & Artifact Integrity (../../Product%20Specifications/Specifications/Dispatch%20Versioning%20&%20Artifact%20Integrity%2031a76485bdd6803da19eccc9f570eb87.md)
Tenant Scoped: Yes
Write Model: RPC-only writes (Security Definer)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🚁

Top-level dispatch execution record for a tenant + date. Enforces the dispatch lifecycle state machine, versioning, and immutability boundaries (lock/start). Parent key for assignments, stops, route cache, and journal events.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `dispatch_date` (date, not null)
- `status` (text/enum: `PLANNED | APPROVED | IN_PROGRESS | COMPLETED | CANCELLED`, not null)
- `dispatch_version` (int, not null, default 1) — increments only via override workflow
- `locked_at` (timestamptz, null) — set on APPROVED
- `started_at` (timestamptz, null) — set on IN_PROGRESS
- `approved_at` (timestamptz, null)
- `completed_at` (timestamptz, null)
- `inputs_hash` (text, not null) — determinism proof
- `objective_config` (jsonb, null) — weights/config used
- `created_by_user_id` (uuid, null, FK → `users.id`)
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
	A["PLANNED"] --> B["APPROVED\nlocked_at set"]
	B --> C["IN_PROGRESS\nstarted_at set"]
	C --> D["COMPLETED\ncompleted_at set"]
	B --> E["CANCELLED"]
	F["Override workflow"] --> G["dispatch_version++\nnew versioned artifacts"]
	H["Staff visibility"] --> I["EXISTS dispatch_assignments\nassigned-only"]
```

<aside>
✅

Prefer **RPC-only updates** to enforce lifecycle transitions and prevent edits that bypass `dispatch_version`.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: is_staff(tenant_id) AND EXISTS (
    SELECT 1
    FROM dispatch_assignments da
    WHERE da.tenant_id = dispatch_runs.tenant_id
      AND da.dispatch_run_id = dispatch_runs.id
      AND da.staff_id = current_staff_id(dispatch_runs.tenant_id)
  )
- INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- Enforced at application layer (status transitions + version rules); DB denies staff writes.

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique (recommended): `(tenant_id, dispatch_date)` **for active runs**
    - If you need multiple runs/day later, convert to `(tenant_id, dispatch_date, run_seq)`
- Index: `(tenant_id, status, dispatch_date desc)`
- Index: `(tenant_id, dispatch_date desc)`

## Risk Notes

- Critical invariant: no silent recompute after APPROVED. Any change requires `dispatch_version++` and new versioned rows.
- Enforce state transitions in API (DB constraints optional but helpful).
- `inputs_hash` must be stable for same inputs; used for determinism tests.

## Spec Link

- Link to: `SPEC-DPE-001 Dispatch Planning Engine`
- Link to: `SPEC-DV-001 Dispatch Versioning & Artifact Integrity`