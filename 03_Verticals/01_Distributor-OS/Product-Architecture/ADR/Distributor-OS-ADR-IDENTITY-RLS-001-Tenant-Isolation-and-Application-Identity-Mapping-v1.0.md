---
title: Tenant Isolation & Application Identity Mapping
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
  - "[[Distributor-OS-ADR-Governance-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-IDENTITY-RLS-001-Tenant-Isolation-and-Application-Identity-Mapping-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Tenant Isolation & Application Identity Mapping

ADR ID: ADR-IDENTITY-RLS-001
AI summary: Canonical tenant isolation + identity mapping model: enforce tenant_id on all tenant-scoped tables, use RLS as final boundary, derive tenant context via my_tenants(), resolve staff identity deterministically via current_staff_id(tenant_id), and gate writes by role (ADMIN/MANAGER/STAFF) primarily through security-definer RPCs.
Consequences: Positive: deterministic tenant boundary, consistent context resolution, auditable identity mapping, reduced risk of cross-tenant exposure. Risks: more complex RLS policies; mitigated by standard helper functions (my_tenants(), current_staff_id(), is_admin(), is_admin_or_manager()) and an ADR-required change process.
Context: MindFleet is multi-tenant; strict tenant isolation is mandatory to prevent cross-tenant leaks across dispatch, inventory, finance, AI usage, and audit subsystems. Identity is JWT-based with tenant membership + staff identity mapping; errors can cause data leaks and corrupted execution.
Created time: March 7, 2026 2:33 PM
Date: March 7, 2026
Decision Detail: Adopt tenant-scoped schema + PostgreSQL RLS for final enforcement; require tenant_id UUID NOT NULL on all tenant-scoped tables; derive active tenant context from tenant_memberships (my_tenants()); resolve operational staff identity via staff_profiles (current_staff_id(tenant_id)); restrict staff-scoped reads/writes by staff_id and role; route most writes through security-definer RPCs for deterministic validation.
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 2:34 PM
Status: Accepted

<aside>
🛡️

**Tenant Isolation & Application Identity Mapping**

- Final enforcement boundary: **PostgreSQL RLS**
- Deterministic tenant context + staff identity resolution
</aside>

---

## 🧩 Context

MindFleet is a multi-tenant operational platform where multiple distributors operate within the same infrastructure. All data must remain strictly isolated by tenant to prevent cross-tenant visibility, access, or mutation.

The platform architecture relies on:

- PostgreSQL Row Level Security (RLS)
- JWT-based identity from the authentication provider
- Tenant membership relationships
- Staff identity mapping for operational workflows

Several subsystems depend on tenant isolation correctness:

- dispatch planning
- routing assignments
- inventory allocation
- financial records
- AI usage accounting
- event journal audit trail

Incorrect identity mapping or RLS boundaries could cause:

- cross-tenant data leaks
- incorrect route visibility
- financial data exposure
- corrupted dispatch execution

Therefore, a deterministic model is required for:

1. how application users are mapped to tenants
2. how staff identities are resolved inside a tenant
3. how RLS policies enforce tenant isolation
4. how the application determines the current tenant context

This ADR freezes the canonical identity and tenant isolation strategy for the platform.

---

## ✅ Decision

### 1) Tenant isolation model (schema + RLS)

All tenant-scoped tables must include:

```
tenant_id UUID NOT NULL
```

Tenant isolation enforcement layers:

```mermaid
flowchart TD
	A["Database<br>RLS policies"] --> B["API layer<br>authz + validation"]
	B --> C["Application context<br>tenant + staff resolution"]
```

<aside>
🔒

**Rule**: the database remains the final enforcement boundary.

</aside>

### 2) Canonical identity sources

MindFleet identity is derived from three entities:

```
users
tenant_memberships
staff_profiles
```

Relationship model:

```mermaid
flowchart TD
	U["users"] --> TM["tenant_memberships"] --> SP["staff_profiles"]
```

### 3) Tenant membership rules

`tenant_memberships` is the authoritative table controlling tenant access.

Constraints:

```
UNIQUE (tenant_id, user_id)
```

Roles allowed:

```
ADMIN
MANAGER
STAFF
```

RLS policies must ensure a user can only read memberships associated with their own `auth.uid()`.

### 4) Staff identity mapping (deterministic)

Operational execution requires a deterministic mapping from application user to staff identity.

Resolution function:

```
current_staff_id(tenant_id)
```

Resolution path:

```
auth.uid()
↓
tenant_memberships
↓
staff_profiles
```

Recommended mapping rule:

> **Correction note (2026-09-25):** this section originally referenced a
> tenant_memberships.staff_profile_id column that was never part of the
> canonical schema. The decision itself (deterministic auth.uid() -> staff
> identity resolution via current_staff_id()) is unchanged; only the
> literal column reference was factually wrong and is corrected here.
> Implemented and verified in mindfleet-core-api migration
> 20260925120100_rls_helper_functions.sql.

```
staff_profiles.user_id = auth.uid()
```

### 5) Tenant context resolution

Active tenant context is derived using:

```
my_tenants()
```

Implementation pattern:

```
SELECT tenant_id
FROM tenant_memberships
WHERE user_id = auth.uid()
AND status = 'ACTIVE'
```

<aside>
🚫

**Rule**: clients must never provide `tenant_id` directly.

</aside>

### 6) RLS enforcement strategy

All tenant-scoped tables must enforce:

```
tenant_id IN my_tenants()
```

Example:

```
USING (tenant_id IN my_tenants())
```

Staff-scoped access must further restrict by staff identity:

```
staff_id = current_staff_id(tenant_id)
```

### 7) Write access model

Write privileges are limited by role.

| Role | Write access model |
| --- | --- |
| ADMIN | Full tenant-scoped writes |
| MANAGER | Operational writes |
| STAFF | Execution-only writes |
| SERVICE ROLE | System writes |

Most writes occur via:

```
RPC (Security Definer)
```

### 8) Immutable operational data

Certain tables must enforce append-only or versioned mutation models.

Examples:

- `inventory_ledger` → append-only
- `event_journal` → append-only
- `dispatch_assignments` → versioned
- `dispatch_stops` → versioned
- `payments` → append-only

---

## 🔄 Alternatives considered

### Alternative 1 — Tenant context from JWT claims

Rejected because users may belong to multiple tenants, tenant switching becomes complex, and claims risk becoming stale.

### Alternative 2 — No staff profile layer

Rejected because dispatch logic requires tenant-specific staff identity; the same user may act in different tenants.

### Alternative 3 — Application-only isolation

Rejected because application bugs could bypass checks; the database must remain the final isolation boundary.

---

## 📌 Consequences

### Positive outcomes

- deterministic tenant access model
- strong RLS enforcement
- auditable identity mapping
- secure dispatch execution
- consistent tenant context resolution

### Risks

Complexity in RLS policies.

Mitigation: standardize helper functions:

```
my_tenants()
current_staff_id()
is_admin()
is_admin_or_manager()
```

### Operational impact

All new tables must follow the tenant isolation rules defined in this ADR. Any deviation requires a new ADR.