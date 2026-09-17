---
title: Inventory Allocation & FIFO Ledger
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
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-INV-001-Inventory-Allocation-and-FIFO-Ledger-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Inventory Allocation & FIFO Ledger

AI summary: This specification outlines a ledger-driven inventory allocation system for the Dispatch Planning Engine, emphasizing strict FIFO (First-In-First-Out) principles to prevent double allocation and ensure full auditability. It details the architecture, including inventory tracking, allocation algorithms, and failure modes, while also defining security measures and performance metrics to maintain efficiency and tenant isolation.
Changelog: Version 1.0
• Initial specification for inventory allocation and FIFO ledger architecture.
Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), Event Journal (Append-only) (../../Architecture/System%20Components/Event%20Journal%20(Append-only)%2031976485bdd68079b989fab1605464aa.md)
Created time: March 5, 2026 5:14 AM
Doc ID: SPEC-INV-001
Last edited time: March 6, 2026 1:18 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
📦

**Purpose**

This spec defines a **ledger-driven inventory allocation system** for the Dispatch Planning Engine (DPE) that enforces **strict FIFO**, prevents double allocation, and ensures full auditability.

</aside>

---

# 🧠 1. Intent

Define the inventory allocation system and **FIFO ledger model** used by the Dispatch Planning Engine to allocate product inventory to shops during dispatch planning.

The system must:

- 📦 allocate products from available inventory
- 🥇 follow strict FIFO (First-In-First-Out)
- ✅ ensure inventory consistency
- 🚫 prevent double allocation
- 🧾 maintain full auditability

Inventory management must operate as a **ledger-driven system**, where inventory state is derived from recorded events rather than destructive updates.

This approach guarantees:

- 🔎 traceability
- 🧮 deterministic reconciliation
- 💰 financial and operational accountability

---

# 🎯 2. Scope

This specification governs the process of allocating inventory to dispatch plans.

Included responsibilities:

### 🧺 Inventory Tracking (Batches)

Track product quantities across inventory batches.

Each batch contains:

- SKU identifier
- batch identifier
- received quantity
- remaining quantity
- expiry date

### 🥇 FIFO Allocation

Inventory must be allocated using FIFO ordering.

Priority order:

```
oldest_batch_first
```

This ensures:

- ✅ product freshness
- ⏳ minimized expiry risk

### 🚚 Dispatch Allocation

During dispatch planning, the engine allocates product quantities to shops.

Allocation inputs:

- shop demand
- available inventory
- product batch order

### 🧾 Ledger-Based Inventory Model

Inventory changes must be recorded as **append-only events**.

---

# 🚫 3. Non Goals

This specification does not include:

- procurement workflows
- supplier management
- warehouse management
- real-time stock tracking in vehicles
- accounting integration

The system focuses strictly on **dispatch-time inventory allocation**.

---

# 🏗️ 4. Architecture

### 🧬 Inventory Allocation Flow

Inventory allocation occurs during dispatch planning.

```mermaid
graph TD
	A["Dispatch Planning"] --> B["Shop Demand Determination"]
	B --> C["Inventory Availability (Ledger-derived)"]
	C --> D["FIFO Batch Selection"]
	D --> E["Create Allocation + Ledger Events"]
	E --> F["Dispatch Item Creation"]
```

<aside>
🧾

**Ledger-first invariant**

All inventory state must be derivable by replaying ledger events in order.

</aside>

---

### 🧺 Inventory Batch Structure

Inventory is stored in batches.

| Field | Description |
| --- | --- |
| batch_id | Unique batch identifier |
| sku_id | Product identifier (SKU) |
| received_qty | Quantity received into stock |
| remaining_qty | Quantity currently available for allocation |
| received_date | Batch arrival date |
| expiry_date | Product expiry date |

FIFO ordering uses:

```
received_date ASC
```

---

### 🧮 Allocation Algorithm (FIFO)

For each shop demand:

```
required_qty
```

Algorithm:

1. Identify eligible batches for the SKU (not expired, remaining_qty 0).
2. Sort batches by FIFO (oldest received_date first).
3. Allocate from the oldest batch first.
4. Continue until demand is satisfied or inventory is exhausted.

Example:

| Batch | Available | Allocation | Remaining after allocation |
| --- | --- | --- | --- |
| Batch A (oldest) | 20 | 20 | 0 |
| Batch B | 15 | 10 | 5 |

Total allocated: **30**

---

### 🧾 Inventory Ledger Model (Append-only)

Inventory state must be derived from an **append-only ledger**.

| Field | Description |
| --- | --- |
| event_id | Unique event identifier |
| tenant_id | Tenant context |
| sku_id | Product identifier |
| batch_id | Batch reference |
| event_type | Inventory event type |
| quantity_delta | Change in quantity (+ received, - allocated, etc.) |
| reference_id | Dispatch run, GRN, or adjustment reference |
| timestamp | Event time |

Common event types:

| Event | Description | Typical quantity_delta |
| --- | --- | --- |
| InventoryReceived | Product added to stock | +N |
| InventoryAllocated | Product reserved for a dispatch plan | -N |
| InventoryDispatched | Product physically dispatched / delivered | 0 (optional) or -N (if not already allocated) |
| InventoryAdjustment | Manual correction | ±N |

Example event:

```
InventoryAllocated
quantity_delta = -10
reference_id = dispatch_run_id
```

---

### 🔒 Consistency Model (Prevent double allocation)

Inventory allocation must occur inside a **transactional boundary**.

```mermaid
sequenceDiagram
	autonumber
	participant DPE as Dispatch Planning Engine
	participant INV as Inventory Service
	participant DB as Inventory DB
	participant LED as Ledger

	DPE->>INV: Allocate(sku_id, required_qty, dispatch_run_id)
	INV->>DB: BEGIN TRANSACTION
	INV->>DB: Lock eligible FIFO batches (row locks)
	INV->>LED: Append InventoryAllocated events
	INV->>DB: Update remaining_qty for impacted batches
	INV->>DB: COMMIT
	INV-->>DPE: Allocated batches + quantities
```

Rules:

- Row-level locks prevent concurrent allocation conflicts.
- If ledger append fails, the transaction must rollback.
- Allocation must not succeed without a ledger record.

---

# 🔄 5. Interfaces

### 🔎 Inventory Query

Endpoint:

```
GET /inventory
```

Returns current inventory state (ledger-derived).

Response example:

```
{
  "sku_id":"milk_500ml",
  "available_batches": [
    {
      "batch_id":"batch1",
      "remaining_qty":120,
      "expiry_date":"2026-04-02"
    }
  ]
}
```

---

### 📦 Inventory Allocation

Internal interface used by the dispatch engine.

Request:

```
{
  "sku_id":"milk_500ml",
  "required_qty":50,
  "dispatch_run_id":"uuid"
}
```

Response:

```
{
  "allocated_batches": [
    { "batch_id":"batch1", "qty":30 },
    { "batch_id":"batch2", "qty":20 }
  ]
}
```

---

### 🧾 Inventory Event Recording

All inventory changes must produce ledger entries.

Example event payload:

```
{
  "event_type":"InventoryAllocated",
  "sku_id":"milk_500ml",
  "batch_id":"batch1",
  "quantity_delta":-30,
  "reference_id":"dispatch_run_id"
}
```

---

# ⚠️ 6. Failure Modes

### 📉 Insufficient Inventory

Condition:

Inventory insufficient to satisfy shop demand.

Mitigation:

Allocate partial quantity.

Log event:

```
InventoryShortage
```

---

### 🔁 Concurrent Allocation Conflict

Condition:

Multiple dispatch processes attempt allocation simultaneously.

Mitigation:

Row-level locking on inventory batches.

Behavior:

Conflicting transaction must retry.

---

### 🧾 Ledger Write Failure

Condition:

Ledger event cannot be recorded.

Mitigation:

Transaction rolled back.

Invariant:

Inventory allocation must not proceed without ledger record.

---

### ⛔ Batch Expiry

Condition:

Batch expired before dispatch date.

Mitigation:

Expired batches excluded from allocation.

---

# 📊 7. Performance Budget

Inventory allocation must remain efficient under large dispatch workloads.

| Metric | Target | Notes |
| --- | --- | --- |
| Batch lookup | &lt; 10 ms | Indexed by tenant_id + sku_id + received_date |
| Allocation per SKU | &lt; 50 ms | Bounded number of FIFO batches touched |
| Total allocation per dispatch run | &lt; 2 seconds | Across all SKUs and shops |

System must support:

```
1000+ allocation operations
```

within dispatch generation.

---

# 🔐 8. Security / RLS

All inventory tables must enforce tenant isolation.

Required field:

```
tenant_id
```

Row Level Security policies must restrict inventory visibility to tenant scope.

Inventory modification operations are restricted to:

| Role | Permission |
| --- | --- |
| Admin | Full control |
| Manager | Dispatch allocation |
| Staff | Read-only |

Ledger events must never be modified once recorded.

---

# 🔭 9. Observability

### 📈 Metrics

Expose inventory allocation metrics:

```
inventory_allocations_total
inventory_shortages
allocation_latency
ledger_events_written
```

Metric labels:

```
tenant_id
sku_id
dispatch_run_id
```

---

### 🪵 Logs

Inventory allocation logs must capture:

```
tenant_id
dispatch_run_id
sku_id
batch_id
allocated_qty
timestamp
```

---

### 🚨 Alerts

Alert triggers:

```
inventory_shortage_spike
ledger_write_failure
allocation_conflict_rate
```

Alerts integrate with the observability stack.

---

# 🧾 10. Changelog

**Version 1.0**

- Initial specification for inventory allocation and FIFO ledger architecture.