---
title: ai_usage_limits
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-ai_usage_limits-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# ai_usage_limits

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
period (enum: MONTHLY, default MONTHLY)
monthly_token_limit (bigint, not null)
hard_cap_tokens (bigint, not null)
soft_threshold_ratio (numeric, default 0.8)
overage_allowed (boolean, default false)
fallback_mode (enum: DISABLE_AI | SUMMARIZE_ONLY | EXPLAIN_ONLY, default EXPLAIN_ONLY)
updated_by_user_id (uuid, null, FK → http://users.id)
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: UNIQUE: (tenant_id, period)
INDEX: (tenant_id)
Last edited time: March 7, 2026 3:33 AM
Policies: ADMIN:
- SELECT/INSERT/UPDATE/DELETE: is_admin(tenant_id)

MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

GUARDRAILS:
- Enforcement in API middleware (DB is config store)
- Never allow managers to change budgets

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
RLS Enabled: Yes
Risk Notes: Enforce budget checks in API middleware; DB is config store.
Do not allow managers to change limits (prevents cost creep/internal misuse).
Make fallback behavior deterministic and auditable; log enforcement decisions to event_journal.
Spec Link: AI Budgeting & Token Metering (../../Product%20Specifications/Specifications/AI%20Budgeting%20&%20Token%20Metering%2031a76485bdd680bc83ecd9339c19c791.md)
Tenant Scoped: Yes
Write Model: Tenant-wide (Admin/Manager)
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧠

Per-tenant **AI budget caps + enforcement config**. Drives graceful degradation of the AI layer (fallbacks) **without impacting deterministic core**.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `period` (text/enum: `MONTHLY`, not null, default `MONTHLY`)
- `monthly_token_limit` (bigint, not null)
- `hard_cap_tokens` (bigint, not null)
- `soft_threshold_ratio` (numeric, not null, default 0.8) — e.g., 0.8
- `overage_allowed` (boolean, not null, default false)
- `fallback_mode` (text/enum: `DISABLE_AI | SUMMARIZE_ONLY | EXPLAIN_ONLY`, not null, default `EXPLAIN_ONLY`)
- `updated_by_user_id` (uuid, null, FK → `users.id`)
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Mutable (admin-controlled)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["AI request"] --> B["API middleware\nmeter tokens"]
	B --> C{"Hard cap reached?"}
	C -->|Yes| D["Block / DISABLE_AI"]
	C -->|No| E{"Soft threshold reached?"}
	E -->|Yes| F["Fallback mode\nEXPLAIN_ONLY / SUMMARIZE_ONLY"]
	E -->|No| G["Full AI features"]
	H["DB table"] --> I["ai_usage_limits\nconfig store"]
	I --> B
```

<aside>
🚫

**Managers must not change budgets.** Allow Admin-only writes to avoid cost creep and internal misuse.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN:
- SELECT/INSERT/UPDATE/DELETE: is_admin(tenant_id)

MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Unique: `(tenant_id, period)`
- Index: `(tenant_id)`

## Risk Notes

- Budget enforcement should be checked in API middleware; DB is config store.
- Never let managers change budgets (prevents cost creep via internal misuse).

## Spec Link

- Link to: `SPEC-AIB-001 AI Budgeting & Token Metering`