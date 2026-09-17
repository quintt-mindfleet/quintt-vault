---
title: inventory_ledger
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-inventory_ledger-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# inventory_ledger

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
sku_id (uuid, not null, FK → http://skus.id)
batch_id (uuid, null, FK → inventory_http://batches.id)
delta_qty (numeric, not null) — +in, -out
reason (enum: RECEIPT | ALLOCATE | RETURN | ADJUST | EXPIRE)
ref_type (text, not null)
ref_id (uuid, not null)
actor_user_id (uuid, null, FK → http://users.id)
created_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: INDEX: (tenant_id, sku_id, created_at desc)
INDEX: (tenant_id, ref_type, ref_id)
Optional: (tenant_id, batch_id, created_at desc)
Partition by tenant_id only at very large scale (later)
Last edited time: March 7, 2026 3:27 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT: is_admin_or_manager(tenant_id) OR RPC-only

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)
- Corrections via compensating entries

SERVICE ROLE:
- INSERT: Allowed
RLS Enabled: Yes
Risk Notes: Never allow UPDATE/DELETE; corrections via compensating entries.
Write ledger entries in the same transaction that reserves/decrements batches.
Validate ref_type/ref_id consistency to keep auditability strong.
Spec Link: Inventory Allocation & FIFO Ledger (../../Product%20Specifications/Specifications/Inventory%20Allocation%20&%20FIFO%20Ledger%2031976485bdd6800f89d2e30d46f2f83a.md), Event Journal Architecture (../../Product%20Specifications/Specifications/Event%20Journal%20Architecture%2031a76485bdd6801988aee360ff540fa9.md)
Tenant Scoped: Yes
Write Model: Append-only ledger
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
📒

**Append-only inventory movement ledger.** Financial-grade operational truth for stock (receipts, allocations, returns, adjustments). FIFO allocation must be reproducible from ledger history.

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `sku_id` (uuid, not null, FK → `skus.id`)
- `batch_id` (uuid, null, FK → `inventory_batches.id`) — nullable for non-batch adjustments
- `delta_qty` (numeric, not null) — positive in, negative out
- `reason` (text/enum: `RECEIPT | ALLOCATE | RETURN | ADJUST | EXPIRE`, not null)
- `ref_type` (text, not null) — e.g., `dispatch_run`, `invoice`, `manual_adjustment`
- `ref_id` (uuid, not null)
- `actor_user_id` (uuid, null, FK → `users.id`) — who initiated
- `created_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅
- **Write Model:** Append-only (no update/delete policies)

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["Receipt / Return / Adjust"] --> B["INSERT ledger entry"]
	C["Allocate"] --> D["INSERT negative delta entry"]
	B --> E["Ledger is immutable"]
	D --> E
	E --> F["FIFO reproducibility\nreplay by sku_id + created_at"]
	G["UPDATE/DELETE"] --> H["No policies => denied"]
```

<aside>
🚫

Immutability is enforced by **absence of UPDATE/DELETE policies**. Fixes happen only via compensating entries.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT: is_admin_or_manager(tenant_id)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- UPDATE/DELETE: Denied (no policies)

SERVICE ROLE:
- INSERT: Allowed
```

## Indexing Strategy

- Index: `(tenant_id, sku_id, created_at desc)`
- Index: `(tenant_id, ref_type, ref_id)`
- Optional: `(tenant_id, batch_id, created_at desc)`
- Consider partitioning by `tenant_id` only at very large scale (later)

## Risk Notes

- Never allow UPDATE/DELETE. Corrections happen via compensating entries.
- Ensure allocator writes ledger entries inside the same transaction that reserves/decrements batches.

## Spec Link

- Link to: `SPEC-INV-001 Inventory Allocation & FIFO Ledger`
- Link to: `SPEC-EJ-001 Event Journal Architecture` (if journal references ledger events)