---
title: tenant_settings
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-tenant_settings-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# tenant_settings

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
timezone (text, default 'Asia/Kolkata')
currency (text, default 'INR')
language_default (enum: EN | TA, default EN)
invoice_prefix (text, null)
invoice_sequence_start (int, default 1)
dispatch_policy (jsonb, null)
feature_flags (jsonb, null)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
updated_by_user_id (uuid, null, FK → http://users.id)
Creation Date: March 6, 2026
Indexes: UNIQUE: (tenant_id)
INDEX: (tenant_id)
Optional: GIN index on (feature_flags) or (dispatch_policy) only if query patterns demand it
Last edited time: March 7, 2026 3:32 AM
Policies: ADMIN:
- SELECT/INSERT/UPDATE/DELETE: is_admin(tenant_id)

MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied (recommended)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

DETERMINISM:
- Policy values snapshotted into dispatch_runs.inputs_hash at run creation

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Avoid storing secrets/credentials here.
Prevent manager writes without audit; prefer admin-only writes.
Dispatch computation must snapshot settings at run creation to keep deterministic execution.
Treat feature_flags changes as governed; record changes to event_journal.
Spec Link: Tenant Provisioning & Onboarding Workflow (../../Product%20Specifications/Specifications/Tenant%20Provisioning%20&%20Onboarding%20Workflow%2031976485bdd68092903feef1b6c0f311.md), Tenant Feature Flag Framework (../../Product%20Specifications/Specifications/Tenant%20Feature%20Flag%20Framework%2031976485bdd68089a45fd8d5917c3094.md)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
⚙️

Tenant-level configuration store for operational policies, localization, and feature flags that influence dispatch behavior, invoice generation, and UI presentation. Enables policy evolution **without schema changes** while preserving deterministic execution (policy values are read-only during dispatch computation).

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `timezone` (text, not null, default `'Asia/Kolkata'`)
- `currency` (text, not null, default `'INR'`)
- `language_default` (text/enum: `EN | TA`, not null, default `EN`)
- `invoice_prefix` (text, null) — e.g., `INV`
- `invoice_sequence_start` (int, not null, default `1`)
- `dispatch_policy` (jsonb, null)
    
    Example keys:
    
    - `max_stops_per_staff`
    - `max_distance_km`
    - `cadence_override_allowed`
    - `route_rebalance_threshold`
- `feature_flags` (jsonb, null)
    
    Example keys:
    
    - `enable_ai_explanations`
    - `enable_credit_alerts`
    - `enable_dead_stock_detection`
- `created_at` (timestamptz, not null, default `now()`)
- `updated_at` (timestamptz, not null, default `now()`)
- `updated_by_user_id` (uuid, null, FK → `users.id`)

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Mutable (configuration updates only)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["Admin updates settings"] --> B["tenant_settings UPDATE"]
	B --> C["event_journal: SettingsChanged"]
	D["Dispatch run creation"] --> E["Read tenant_settings"]
	E --> F["Snapshot into inputs_hash"]
	F --> G["Deterministic dispatch computation"]
	H["During computation"] --> I["Read-only config"]
	J["Feature flags"] --> K["UI gating + AI capabilities"]
```

<aside>
✅

Determinism guardrail: always snapshot settings at dispatch run creation (into `inputs_hash` / artifact) so later config edits don’t change past decisions.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN:
- SELECT/INSERT/UPDATE/DELETE: is_admin(tenant_id)

MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied (recommended)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique: `(tenant_id)`
- Index: `(tenant_id)`
- Optional: partial index for frequently accessed feature flags if needed

## Risk Notes

- Do not allow managers to modify operational policies without audit; prefer admin-only writes.
- Dispatch computation should **snapshot policy values** during run creation (`dispatch_runs.inputs_hash`) to preserve determinism.
- Avoid storing sensitive secrets or external credentials here.

## Spec Link

- Link to: `SPEC-DPE-001 Dispatch Planning Engine`
- Link to: `SPEC-AIO-001 AI Orchestration Control Plane` (feature flags)
- Link to: `SPEC-P1-GW-001 API Gateway & Plan Enforcement` (plan-dependent feature gating)