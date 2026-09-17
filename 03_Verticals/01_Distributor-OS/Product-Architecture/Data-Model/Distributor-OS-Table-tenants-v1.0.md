---
title: tenants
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-tenants-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# tenants

Columns: id (uuid, PK)
name (text, not null)
slug (text, unique, not null)
status (enum: ACTIVE | SUSPENDED | CLOSED, default ACTIVE)
plan_id (text/uuid, not null)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: PK: (id)
UNIQUE: (slug)
Optional: (status) if you frequently filter ACTIVE
Last edited time: March 7, 2026 3:31 AM
Policies: AUTHENTICATED:
- SELECT: http://tenants.id IN my_tenants()

ADMIN/MANAGER:
- INSERT/UPDATE/DELETE: Denied (no client writes)

IMMUTABILITY:
- N/A (mutable table but only via service role)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed (provisioning + plan updates)
RLS Enabled: Yes
Risk Notes: High-impact table: broad read leaks tenant roster.
Never accept tenant_id from client; derive via membership.
Plan enforcement must be deterministic in API/middleware (not via RLS).
Spec Link: Tenant Provisioning & Onboarding Workflow (../../Product%20Specifications/Specifications/Tenant%20Provisioning%20&%20Onboarding%20Workflow%2031976485bdd68092903feef1b6c0f311.md), Tenant Authentication & Authorization Model (../../Product%20Specifications/Specifications/Tenant%20Authentication%20&%20Authorization%20Model%2031976485bdd680008683ea2ae51397c7.md), API Gateway & Plan Enforcement (../../Product%20Specifications/Specifications/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd680edb93efe000d094918.md)
Tenant Scoped: No
Write Model: Service-role only
tenant_id NOT NULL: No

## 🎯 Purpose

<aside>
🏢

**Canonical root entity for tenant isolation.** Every tenant-scoped row across the system references `tenants.id`. Anchor for provisioning, plan enforcement, and data partitioning.

</aside>

## Columns

- `id` (uuid, PK)
- `name` (text, not null)
- `slug` (text, unique, not null) — human-safe identifier
- `status` (text/enum: `ACTIVE | SUSPENDED | CLOSED`, not null, default `ACTIVE`)
- `plan_id` (text/uuid, not null) — references billing/plan catalog (can be internal enum initially)
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ❌ (this is the tenant root table)
- **tenant_id NOT NULL:** ❌ (not applicable)
- Notes:
    - Every other tenant-scoped table must include `tenant_id uuid not null` referencing `tenants.id`.

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["auth.uid()"] --> B["my_tenants()"]
	B --> C["SELECT allowed only if\ntenants.id IN my_tenants()"]
	D["Service role"] --> E["INSERT/UPDATE/DELETE\nAllowed (provisioning)"]
```

<aside>
🚫

No client writes: provisioning and plan updates happen via backend (service role) only.

</aside>

### RLS posture

- **RLS Enabled:** ✅ (recommended, with very tight exposure)
- **Default stance:** deny all

### Policies (recommended)

**Authenticated users**

- `SELECT`: allow only if the user has membership in the tenant.

Policy logic (conceptual):

- Allow read when `tenants.id IN my_tenants()`.

**Admin/Manager**

- No direct write from client. Provisioning handled by backend (service role) only.

**Service role**

- `INSERT/UPDATE/DELETE`: allowed (bypass RLS)

### Notion “Policies” field (paste this)

```
AUTHENTICATED:
- SELECT: tenants.id IN my_tenants()

ADMIN/MANAGER:
- INSERT/UPDATE/DELETE: Denied (no client writes)

IMMUTABILITY:
- N/A (mutable table but only via service role)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed (provisioning + plan updates)
```

## Indexing Strategy

- PK: `id` (uuid)
- Unique index: `slug`
- Optional index: `status` (only if you frequently filter active tenants)

## Risk Notes

- **High impact table**: any accidental broad read leaks tenant roster. Keep SELECT restricted to memberships.
- Do **not** accept `tenant_id` from client anywhere; backend derives tenant context from membership.
- Plan enforcement should not depend on RLS; enforce in API gateway / middleware (deterministic).

## Spec Link

- Link to: `SPEC-TON-001 Tenant Provisioning & Onboarding Workflow`
- Optionally also: `SPEC-AUTH-001 Tenant Authentication & Authorization Model`