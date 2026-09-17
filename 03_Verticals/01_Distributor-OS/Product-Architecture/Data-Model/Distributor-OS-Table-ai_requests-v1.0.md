---
title: ai_requests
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-ai_requests-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# ai_requests

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
user_id (uuid, null, FK → http://users.id)
feature_tag (text, not null)
provider (text, not null)
model (text, not null)
request_id (text, not null)
tokens_in (int, default 0)
tokens_out (int, default 0)
cost_estimate (numeric, default 0)
status (enum: OK | ERROR | BLOCKED)
error_code (text, null)
created_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: INDEX: (tenant_id, created_at desc)
INDEX: (tenant_id, feature_tag, created_at desc)
INDEX: (tenant_id, request_id)
Optional: (tenant_id, status, created_at desc)
Last edited time: March 7, 2026 3:33 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: Denied (recommended)

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)

SERVICE ROLE:
- INSERT: Allowed (backend logs every AI call)

DATA MINIMIZATION:
- Do not store raw prompts/responses; store hashes/redacted snippets only if required
RLS Enabled: Yes
Risk Notes: Never store raw prompts/responses if they can contain sensitive data.
Ensure every AI call writes a record (including BLOCKED/ERROR) for audit completeness.
Keep cost_estimate deterministic (versioned pricing table; avoid ad-hoc logic).
Spec Link: AI Budgeting & Token Metering (../../Product%20Specifications/Specifications/AI%20Budgeting%20&%20Token%20Metering%2031a76485bdd680bc83ecd9339c19c791.md)
Tenant Scoped: Yes
Write Model: Append-only ledger
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🧾

Append-only audit + metering record of AI calls for token/cost tracking per tenant and feature. Supports budget enforcement, anomaly detection, and usage reporting.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `user_id` (uuid, null, FK → `users.id`)
- `feature_tag` (text, not null) — e.g., `command_center_query`, `explain_dispatch`, `summarize_day`
- `provider` (text, not null) — e.g., `openai`
- `model` (text, not null)
- `request_id` (text, not null) — trace correlation
- `tokens_in` (int, not null, default 0)
- `tokens_out` (int, not null, default 0)
- `cost_estimate` (numeric, not null, default 0)
- `status` (text/enum: `OK | ERROR | BLOCKED`, not null)
- `error_code` (text, null)
- `created_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Append-only (no update/delete)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["AI request"] --> B["Policy check\nai_usage_limits"]
	B -->|Allowed| C["Provider call"]
	B -->|Blocked| D["BLOCKED response"]
	C --> E["Write ai_requests row"]
	D --> E
	E --> F["Usage reporting + anomaly detection"]
	G["UPDATE/DELETE"] --> H["No policies => denied\n(append-only)"]
```

<aside>
🔒

Data minimization: never store raw prompts/responses here. Store only tokens/cost + identifiers (and optionally hashes/redacted snippets).

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: Denied (recommended)

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)

SERVICE ROLE:
- INSERT: Allowed (backend logs every AI call)
```

## Indexing Strategy

- Index: `(tenant_id, created_at desc)`
- Index: `(tenant_id, feature_tag, created_at desc)`
- Index: `(tenant_id, request_id)` (trace lookup)
- Optional: `(tenant_id, status, created_at desc)`

## Risk Notes

- Never store raw prompts/responses here if they may contain sensitive data; store hashes or redacted snippets if needed.
- Ensure every AI call writes a record (including blocked/denied) for audit completeness.

## Spec Link

- Link to: `SPEC-AIB-001 AI Budgeting & Token Metering`
- Link to: `SPEC-AIO-001 AI Orchestration Control Plane`