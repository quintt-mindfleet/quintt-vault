---
title: tenant_memberships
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-tenant_memberships-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# tenant_memberships

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
user_id (uuid, not null, FK → http://users.id)
role (enum: ADMIN | MANAGER | STAFF)
status (enum: ACTIVE | INVITED | SUSPENDED | REMOVED, default ACTIVE)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE: (tenant_id, user_id)
INDEX: (user_id)
INDEX: (tenant_id, role, status)
Last edited time: March 7, 2026 3:25 AM
Policies: AUTHENTICATED:
- SELECT: user_id = auth.uid()

ADMIN (within tenant):
- SELECT/INSERT/UPDATE/DELETE: is_admin(tenant_id)

MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied (recommended) OR limited to INVITED flows via RPC

IMMUTABILITY:
- Role escalation: Denied (enforce via RPC/constraints)

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: This table controls tenant isolation; bugs can cause full RLS bypass.
Prevent self-escalation of role/status via UPDATE.
Prefer admin-only writes; invitations should be RPC-only with server-side validation.
Spec Link: Tenant Authentication & Authorization Model (../../Product%20Specifications/Specifications/Tenant%20Authentication%20&%20Authorization%20Model%2031976485bdd680008683ea2ae51397c7.md)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧬

**Authoritative mapping of `users` → `tenants` with role + status.** This is the *only source of truth* for tenant access used by RLS helper functions (`my_tenants()`, `my_role(tenant_id)`).

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `user_id` (uuid, not null, FK → `users.id`)
- `role` (text/enum: `ADMIN | MANAGER | STAFF`, not null)
- `status` (text/enum: `ACTIVE | INVITED | SUSPENDED | REMOVED`, not null, default `ACTIVE`)
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- Notes:
    - This table is tenant-scoped but also user-visible for self-scope access.

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["auth.uid()"] --> B["tenant_memberships.user_id"]
	B --> C["my_tenants()"]
	B --> D["my_role(tenant_id)"]
	E["Self-scope"] --> F["SELECT: user_id = auth.uid()"]
	G["Admin manage"] --> H["CRUD within tenant\nis_admin(tenant_id)"]
	I["Invite flow"] --> J["RPC-only\nserver-side validation"]
```

<aside>
🚨

Treat as Tier-0 security surface: any incorrect policy here can bypass tenant isolation.

</aside>

### RLS posture

- **RLS Enabled:** ✅
- Two access modes:
    1. **Self-scope**: user can read their own memberships.
    2. **Admin manage**: admin can manage memberships within their tenant.

### Notion “Policies” field (paste this)

```
AUTHENTICATED:
- SELECT: user_id = auth.uid()

ADMIN (within tenant):
- SELECT/INSERT/UPDATE/DELETE: is_admin(tenant_id)

MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied (recommended) OR limited to INVITED flows via RPC

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique: `(tenant_id, user_id)` (prevents duplicates)
- Index: `(user_id)` (fast my_tenants lookup)
- Index: `(tenant_id, role, status)` (tenant admin pages)

## Risk Notes

- **This table controls tenant isolation.** Bugs here = full RLS bypass.
- Prefer admin-only writes; invite flows should use RPC with server-side validation.
- Do not allow users to self-escalate role via UPDATE.

## Spec Link

- Link to: `SPEC-AUTH-001 Tenant Authentication & Authorization Model`
- Link to: `SPEC-TON-001 Tenant Provisioning & Onboarding Workflow`