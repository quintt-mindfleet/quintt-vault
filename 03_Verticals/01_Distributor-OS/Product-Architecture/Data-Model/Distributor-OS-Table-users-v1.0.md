---
title: users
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-users-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# users

Columns: id (uuid, PK) — equals auth.uid()
full_name (text, not null)
phone (text, null, unique if used as login)
email (text, null, unique if used as login)
status (enum: ACTIVE | DISABLED, default ACTIVE)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: PK: (id)
UNIQUE: (phone) if login, (email) if login
Optional: (status)
Last edited time: March 7, 2026 3:25 AM
Policies: AUTHENTICATED:
- SELECT: http://users.id = auth.uid()
- UPDATE: http://users.id = auth.uid() (limit columns at API/RPC layer)

ADMIN/MANAGER:
- No cross-user access via RLS (admin operates through memberships + tenant-scoped tables)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed (system provisioning, backfills)
RLS Enabled: Yes
Risk Notes: Do not store tenant_id here; membership drives tenant isolation.
RLS cannot easily restrict columns—enforce column-level update restrictions in API/RPC.
Treat PII carefully; avoid wide SELECT exposure.
Spec Link: Tenant Authentication & Authorization Model (../../Product%20Specifications/Specifications/Tenant%20Authentication%20&%20Authorization%20Model%2031976485bdd680008683ea2ae51397c7.md)
Tenant Scoped: No
Write Model: RPC-only writes (Security Definer)
tenant_id NOT NULL: No

## 🎯 Purpose

<aside>
🧑‍💼

**Canonical application identity record.** A human user can belong to one or more tenants via `tenant_memberships`. Stable join target for audit trails (`event_journal.actor_user_id`) and AI metering (`ai_requests.user_id`).

</aside>

## Columns

- `id` (uuid, PK) — **must equal `auth.uid()`** (recommended to eliminate mapping complexity)
- `full_name` (text, not null)
- `phone` (text, null, unique per system if used as login)
- `email` (text, null, unique per system if used)
- `status` (text/enum: `ACTIVE | DISABLED`, not null, default `ACTIVE`)
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ❌ (global identity table)
- **tenant_id NOT NULL:** ❌
- Notes:
    - Tenant isolation is enforced through `tenant_memberships`, not in this table.

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["auth.uid()"] --> B["users.id"]
	B --> C["SELECT: users.id = auth.uid()\n(self-read)"]
	B --> D["UPDATE: users.id = auth.uid()\n(self-update via RPC/API)"]
	E["Service role"] --> F["Provisioning + backfills\n(bypass RLS)"]
```

<aside>
🔒

Prefer self-updates via RPC/API to enforce column-level restrictions (RLS can’t reliably lock down individual columns).

</aside>

### RLS posture

- **RLS Enabled:** ✅
- Users can see only themselves.

### Notion “Policies” field (paste this)

```
AUTHENTICATED:
- SELECT: users.id = auth.uid()
- UPDATE: users.id = auth.uid() (limit columns at API/RPC layer)

ADMIN/MANAGER:
- No cross-user access via RLS (admin operates through memberships + tenant-scoped tables)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed (system provisioning, backfills)
```

## Indexing Strategy

- PK: `id`
- Unique: `phone` (if login), `email` (if login)
- Optional: `status`

## Risk Notes

- Avoid storing tenant_id here (breaks multi-tenant membership model).
- Enforce column-level update restrictions in API/RPC (RLS cannot easily restrict columns).

## Spec Link

- Link to: `SPEC-AUTH-001 Tenant Authentication & Authorization Model`