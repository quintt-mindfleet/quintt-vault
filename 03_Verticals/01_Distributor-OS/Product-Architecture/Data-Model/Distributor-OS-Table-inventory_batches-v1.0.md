---
title: inventory_batches
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-26
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
  - "[[Distributor-OS-Table-warehouses-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-inventory_batches-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion, engineering-added]
---
# inventory_batches

> **`warehouse_id` added 2026-09-26** — not part of the original Notion migration. Added for Dispatch Planning Engine Phase 0 (SPEC-DPE-001), linking batches to `warehouses`. Nullable FK, `ON DELETE RESTRICT` — a warehouse with allocated inventory cannot be deleted until its batches are relocated or zeroed. Column existing does not mean multi-warehouse allocation logic exists yet; no allocator/read path consumes this column until the Planning Engine's inventory-allocation step is built. See CHANGELOG.

Columns: id (uuid, PK)
tenant_id (uuid, not null, FK → http://tenants.id)
sku_id (uuid, not null, FK → http://skus.id)
batch_code (text, not null)
expiry_date (date, null) — required for perishable SKUs
qty_available (numeric, default 0)
qty_reserved (numeric, default 0) — optional allocation lock
received_at (timestamptz, null)
status (enum: ACTIVE | DEPLETED | EXPIRED, default ACTIVE)
warehouse_id (uuid, null, FK → `warehouses.id`, ON DELETE RESTRICT)
created_at (timestamptz, default now())
updated_at (timestamptz, default now())
Creation Date: March 6, 2026
Indexes: INDEX: (tenant_id, sku_id, status)
INDEX: (tenant_id, expiry_date) for expiry scans
UNIQUE (recommended): (tenant_id, sku_id, batch_code)
Optional: partial index WHERE status='ACTIVE'
Last edited time: March 7, 2026 3:26 AM
Policies: ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied (prefer service role / allocator RPC)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

IMMUTABILITY:
- Canonical truth is inventory_ledger (append-only); batches are derived snapshot

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed (allocator + reconciliation jobs)
RLS Enabled: Yes
Risk Notes: Allocator must use transactional locking (SELECT ... FOR UPDATE) to prevent negative stock.
If using qty_reserved, mutate it only within the same allocator transaction.
Treat this as derived state; reconcile from inventory_ledger to correct drift.
Spec Link: Inventory Allocation & FIFO Ledger (../../Product%20Specifications/Specifications/Inventory%20Allocation%20&%20FIFO%20Ledger%2031976485bdd6800f89d2e30d46f2f83a.md)
Tenant Scoped: Yes
Write Model: Service-role only
tenant_id NOT NULL: Yes

## 🎯 Purpose

<aside>
📦

Represents **batch-level inventory** available for FIFO allocation with expiry awareness. This is the *current stock snapshot* used by the allocator; canonical truth remains `inventory_ledger` (**append-only**).

</aside>

## Columns

- `id` (uuid, PK)
- `tenant_id` (uuid, not null, FK → `tenants.id`)
- `sku_id` (uuid, not null, FK → `skus.id`)
- `batch_code` (text, not null)
- `expiry_date` (date, null) — required for perishable SKUs
- `qty_available` (numeric, not null, default 0)
- `qty_reserved` (numeric, not null, default 0) — optional but recommended for allocation locks
- `received_at` (timestamptz, null)
- `status` (text/enum: `ACTIVE | DEPLETED | EXPIRED`, not null, default `ACTIVE`)
- `warehouse_id` (uuid, null, FK → `warehouses.id`, `ON DELETE RESTRICT`) — DPE Phase 0. Nullable: existing/legacy batches carry no warehouse assignment. Not yet consumed by allocator logic — see Risk Notes.
- `created_at` (timestamptz, not null, default now())
- `updated_at` (timestamptz, not null, default now())

## Tenant Isolation

- **Tenant Scoped:** ✅
- **tenant_id NOT NULL:** ✅
- **RLS Enabled:** ✅

## 🛡️ RLS Policy

```mermaid
flowchart TD
	A["inventory_ledger (append-only)"] --> B["Reconcile / rollup job"]
	B --> C["inventory_batches (snapshot)"]
	D["Allocator transaction"] --> E["SELECT ... FOR UPDATE\n(lock batch rows)"]
	F["Writes"] --> G["Service role only\n(allocator + reconciliation)"]
	H["Admin/Manager"] --> I["Read within tenant"]
```

<aside>
🔒

Because this table affects allocations, keep writes **service-role only** (or via allocator RPC) and enforce row locks during allocation.

</aside>

### Notion “Policies” field (paste this)

```
ADMIN/MANAGER:
- SELECT: is_admin_or_manager(tenant_id)
- INSERT/UPDATE/DELETE: Denied (prefer service role / allocator RPC)

STAFF:
- SELECT/INSERT/UPDATE/DELETE: Denied

SERVICE ROLE:
- INSERT/UPDATE/DELETE: Allowed
```

## Indexing Strategy

- Index: `(tenant_id, sku_id, status)`
- Index: `(tenant_id, expiry_date)` (expiry scans)
- Unique (recommended): `(tenant_id, sku_id, batch_code)`
- Optional: partial index on `status='ACTIVE'`

## Risk Notes

- Allocation must use transactional locking (`SELECT ... FOR UPDATE`) to prevent negative stock.
- If you implement `qty_reserved`, ensure it’s only mutated inside the same allocator transaction.
- `warehouse_id` existing as a column does not mean multi-warehouse allocation is implemented. Nothing populates it on insert and nothing reads it in the allocator yet. Treat as schema-ready, not feature-complete.

## Spec Link

- Link to: `SPEC-INV-001 Inventory Allocation & FIFO Ledger`
- Link to: `SPEC-DPE-001 Dispatch Planning Engine` (warehouse-linked capacity/routing)

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-09-26 | Added `warehouse_id` (uuid, null, FK → `warehouses.id`, `ON DELETE RESTRICT`) — Dispatch Planning Engine Phase 0, SPEC-DPE-001. Schema link only; no allocator/read logic consumes it yet. | ctopod (Engineering) |