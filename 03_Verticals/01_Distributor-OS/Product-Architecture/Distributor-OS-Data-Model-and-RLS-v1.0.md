---
title: Distributor OS — Data Model & Canonical RLS Pattern
type: vertical-kb
status: migrated-review-pending
canon_version: v1.0
last_updated: 2026-05-21
migrated_from: https://www.notion.so/31976485bdd6813c969dedc58938e7eb
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - legalpod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
  - "[[Distributor-OS-System-Architecture-v1.0]]"
  - "[[Legal-and-Governance-Blueprint-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Distributor-OS-Data-Model-and-RLS-v1.0.md
tags: [distributor-os, data-model, rls, tenant-isolation, supabase, postgres, migrated-from-notion, review-pending]
---

> [!note]
> Migrated from Notion (Data Model & RLS — Canonical RLS Pattern) to Quintuple-KB vault on 2026-05-21. Status: **migrated-review-pending**. This is canonical engineering doctrine — every SQL block, helper function, and policy template should be preserved verbatim. Mano to verify against current production policies.

## Tenant Isolation Model

> [!info] Canonical RLS baseline (apply everywhere)
> Tenant isolation, no role escalation, staff self-scope (assigned-only), deterministic core, no circular dependencies, and auditable policy text.

> [IMAGE: Tenant Isolation & RLS infographic — recreate in Figma for vault]

## RLS Policy Pattern — MindFleet (Supabase / Postgres)

```mermaid
flowchart TD
	A["auth.uid()"] --> B["current_user_id()"]
	A --> C["tenant_memberships"]
	C --> D["my_tenants()"]
	C --> E["my_role(tenant_id)"]
	D --> F["Tenant isolation\nrow.tenant_id IN my_tenants()"]
	E --> G["Admin/Manager policies\nTenant-wide"]
	E --> H["Staff policies\nAssigned-only via EXISTS join"]
	I["Service role"] --> J["Bypass RLS\nBackend jobs only"]
```

> [!success] Deterministic core
> Helper functions are `STABLE`; no JWT-claim role parsing; no external calls; RLS only answers *who can see/change*, not business logic.

## Intent

Define a **single canonical RLS pattern** that:

- guarantees **tenant isolation**
- prevents **role escalation**
- supports **staff self-scope** (assigned-only)
- keeps **deterministic core** stable (no AI in DB logic)
- avoids **circular RLS dependencies**
- is **auditable in KB** ("Policies" field)

This is the baseline we will apply to every table.

---

## Core Design Rules

### 1) Always derive tenant + role from `auth.uid()`

Never trust client-provided tenant_id/role.
RLS should infer permissions from `tenant_memberships` only.

### 2) All tenant tables must have `tenant_id uuid not null`

If `Tenant Scoped = true`, then:

- `tenant_id NOT NULL = true`
- RLS must enforce: `row.tenant_id IN my_tenants()`

### 3) Split policy into 3 tiers

- **Admin/Manager policies**: tenant-wide access
- **Staff policies**: *subset* access via assignment join
- **Service role**: bypass RLS (backend jobs only)

### 4) Prefer "deny by default"

If you don't add a policy, access is denied.

---

## Canonical Helper Functions (DB)

### Function Set (Required)

#### 1) `current_user_id()`

Maps `auth.uid()` to your internal `users.id`.

- If you use `users.id = auth.uid()`, you can skip this and use auth.uid directly.
- If not, create mapping table or store auth_user_id in users.

#### 2) `my_tenants()`

Returns tenant ids where the user has an active membership.

#### 3) `my_role(tenant_id)`

Returns role for current user in that tenant.

#### 4) Role predicates

- `is_admin_or_manager(tenant_id)`
- `is_admin(tenant_id)`
- `is_staff(tenant_id)`

#### 5) Staff identity

- `current_staff_id(tenant_id)` returns staff_profiles.id for that tenant.

**These functions should be `STABLE` and non-volatile.**
Do not call external APIs. Do not parse JWT claims beyond auth.uid.

---

## Canonical Policy Templates (Copy-Paste Patterns)

### A) Tenant-Scoped "Business Tables" (most tables)

Examples: shops, skus, dispatch_runs, invoices

#### SELECT

```sql
USING (
  tenant_id IN (SELECT tenant_id FROM my_tenants())
)
```

#### INSERT / UPDATE / DELETE

Use role checks and always validate tenant scope:

```sql
USING (
  is_admin_or_manager(tenant_id)
)
WITH CHECK (
  is_admin_or_manager(tenant_id)
)
```

**Important:** `WITH CHECK` prevents writing rows into other tenants.

---

### B) Staff-Scoped Operational Tables (assignment-bound)

Examples: dispatch_assignments, dispatch_stops, dispatch_route_cache

#### Staff SELECT (assigned-only)

Use `EXISTS` join — never rely only on tenant_id.

#### dispatch_assignments

```sql
USING (
  is_staff(tenant_id)
  AND staff_id = current_staff_id(tenant_id)
)
```

#### dispatch_stops (via assignment_id)

```sql
USING (
  is_staff(tenant_id)
  AND EXISTS (
    SELECT 1
    FROM dispatch_assignments da
    WHERE da.id = dispatch_stops.assignment_id
      AND da.tenant_id = dispatch_stops.tenant_id
      AND da.staff_id = current_staff_id(dispatch_stops.tenant_id)
  )
)
```

#### Staff UPDATE (only mutable columns)

For staff write operations, avoid giving raw UPDATE rights if you can. Preferred:

- **Option 1 (Preferred):** staff writes via RPC (`SECURITY DEFINER`) that validates dispatch_version + ownership.
- **Option 2:** direct UPDATE policy but tightly constrained by `USING/WITH CHECK`.

If using direct UPDATE, constrain to assignment ownership and prevent tenant spoofing:

```sql
USING (
  is_staff(tenant_id)
  AND EXISTS (
    SELECT 1
    FROM dispatch_assignments da
    WHERE da.id = dispatch_stops.assignment_id
      AND da.staff_id = current_staff_id(dispatch_stops.tenant_id)
  )
)
WITH CHECK (
  tenant_id = tenant_id -- (no-op placeholder; real check is ownership)
  AND EXISTS (
    SELECT 1
    FROM dispatch_assignments da
    WHERE da.id = dispatch_stops.assignment_id
      AND da.staff_id = current_staff_id(dispatch_stops.tenant_id)
  )
)
```

But again: **RPC is safer** for versioning tables.

---

### C) Append-Only Ledger Tables (immutability enforcement)

Examples: event_journal, inventory_ledger, ai_requests

#### SELECT

Admin/Manager within tenant:

```sql
USING (
  is_admin_or_manager(tenant_id)
)
```

#### INSERT

Prefer **service role only**, or RPC-only.

If allowing authenticated inserts:

```sql
WITH CHECK (
  is_admin_or_manager(tenant_id)
)
```

#### UPDATE / DELETE

**No policies** → denied.
That's your immutability guarantee.

---

## Canonical RLS Posture per Table Class

### 1) Identity Tables

- `tenants`: mostly service role; limited read for members
- `users`: self-read
- `tenant_memberships`: self-read; admin manages
- `staff_profiles`: staff self-read; manager reads all

### 2) Tenant Master Data

- `shops`, `skus`: manager write, staff read-limited

### 3) Dispatch / Versioned Tables

- manager full within tenant
- staff assigned-only
- writes ideally via RPC to enforce dispatch_version + lifecycle state

### 4) Financial Tables

- manager/admin only (staff none)

### 5) Append-only Journal & Ledger

- no UPDATE/DELETE policies
- insert via backend/service role

---

## KB "Policies" Field Template (Vault-Ready)

When documenting each table, write policies like this (verbatim structure):

```text
ADMIN/MANAGER:
- SELECT/INSERT/UPDATE/DELETE: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: <rule>
- UPDATE: <rule or "RPC only">

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)

SERVICE ROLE:
- Insert allowed (bypass RLS)
```

This makes the RLS posture readable in <10 seconds.

---

## Non-Negotiable Guardrails (MindFleet-Specific)

### 1) No staff access to financials

- `invoices`, `payments`, `invoice_lines`: **deny staff entirely**

### 2) Versioned dispatch safety

For dispatch tables (`dispatch_runs`, `dispatch_stops`, `dispatch_line_items`):

- staff reads pinned by assignment
- staff writes must validate `dispatch_version`
- overrides only via manager APIs; DB should not allow mutation patterns that bypass version increments

### 3) Don't encode business logic in RLS

RLS validates *who can see/change*, not dispatch algorithms.

---

## Recommendation

### Adopt this single standard:

1. `tenant_memberships` as the *only* source of tenant/role truth
2. Staff scope always via `EXISTS` join to assignment tables
3. Append-only enforced by **absence** of UPDATE/DELETE policies
4. Versioned write paths via **RPC** (Security Definer), not direct UPDATE

This keeps the system deterministic, prevents leakage, and stays auditable.
