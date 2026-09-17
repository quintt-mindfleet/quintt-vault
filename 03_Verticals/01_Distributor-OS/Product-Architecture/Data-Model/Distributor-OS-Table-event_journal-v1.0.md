---
title: event_journal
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-event_journal-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# event_journal

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
event_type (enum/text, not null)
actor_user_id (uuid, null, FK → http://users.id)
actor_role (enum: ADMIN | MANAGER | STAFF | SYSTEM)
ref_type (text, not null)
ref_id (uuid, not null)
dispatch_run_id (uuid, null, FK → dispatch_http://runs.id)
dispatch_version (int, null)
payload (jsonb, not null)
created_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: INDEX: (tenant_id, created_at desc)
INDEX: (tenant_id, ref_type, ref_id)
INDEX (recommended): (tenant_id, dispatch_run_id, created_at desc)
Optional: (tenant_id, event_type, created_at desc)
Last edited time: March 7, 2026 3:30 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: Denied (recommended) OR expose via RPC/API projection limited to own dispatch events
- INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)
- Corrections via compensating events

SERVICE ROLE:
- INSERT: Allowed (system events)
RLS Enabled: Yes
Risk Notes: Never allow UPDATE/DELETE; corrections are compensating events.
Keep payload bounded; store heavy artifacts elsewhere and reference ids.
Treat as audit backbone; ensure event_type/ref_type/ref_id are stable and queryable.
Spec Link: Event Journal Architecture (../../Product%20Specifications/Specifications/Event%20Journal%20Architecture%2031a76485bdd6801988aee360ff540fa9.md)
Tenant Scoped: Yes
Write Model: Append-only ledger
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
🎫

**Immutable, append-only audit backbone** for governed operations: dispatch planned/approved/overridden, delivery updates, invoice issuance, payment recording, AI actions (optional). Enables reproducibility, rollback reasoning, and incident forensics.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `event_type` (text/enum, not null) — e.g., `DispatchPlanned`, `DispatchApproved`, `DispatchOverridden`, `DeliveryUpdated`, `InvoiceIssued`, `PaymentRecorded`
- `actor_user_id` (uuid, null, FK → `users.id`) — null allowed for system events
- `actor_role` (text/enum: `ADMIN | MANAGER | STAFF | SYSTEM`, not null)
- `ref_type` (text, not null) — e.g., `dispatch_run`, `dispatch_stop`, `invoice`, `payment`
- `ref_id` (uuid, not null)
- `dispatch_run_id` (uuid, null, FK → `dispatch_runs.id`) — optional but recommended for fast filters
- `dispatch_version` (int, null) — optional but recommended when event is tied to dispatch state
- `payload` (jsonb, not null) — before/after diffs, reason tags, metadata
- `created_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Append-only (no update/delete)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["Dispatch / Finance / AI actions"] --> B["event_journal INSERT"]
	B --> C["Immutable log"]
	C --> D["Incident forensics + replay"]
	E["UPDATE/DELETE"] --> F["No policies => denied"]
	G["Corrections"] --> H["Compensating events only"]
	I["Service role"] --> J["Writes system events"]
```

<aside>
🚫

Immutability is enforced by **absence of UPDATE/DELETE policies**. Do not “fix” events—append compensating events.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)

STAFF:
- SELECT: Recommended Denied (simplest) OR limited to own dispatch events via RPC/API projection
- INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)

SERVICE ROLE:
- INSERT: Allowed (system events)
```

## Indexing Strategy

- Index: `(tenant_id, created_at desc)`
- Index: `(tenant_id, ref_type, ref_id)`
- Index (recommended): `(tenant_id, dispatch_run_id, created_at desc)`
- Optional: `(tenant_id, event_type, created_at desc)`

## Risk Notes

- Never allow UPDATE/DELETE. Corrections are compensating events.
- Keep `payload` bounded (avoid unbounded blobs); store heavy artifacts elsewhere and reference ids.

## Spec Link

- Link to: `SPEC-EJ-001 Event Journal Architecture`
- Link to: `SPEC-OVR-001 Override Governance System`
- Link to: `SPEC-DV-001 Dispatch Versioning & Artifact Integrity`