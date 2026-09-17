---
title: Dispatch Planning Engine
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-DPE-001-Dispatch-Planning-Engine-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Dispatch Planning Engine

AI summary: The Dispatch Planning Engine (DPE) is a deterministic compute layer designed to generate optimized dispatch plans, including delivery routes, staff assignments, and inventory allocations for distributor operations. Key features include deterministic execution, predictable outcomes, and auditability. The engine handles daily dispatch planning, shop selection, route optimization, staff assignment, and inventory allocation while excluding predictive demand modeling and AI-based decision making. It ensures strict tenant isolation and provides observability through metrics and logs.
Changelog: Version 1.0
• Initial specification for the Dispatch Planning Engine.
Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md)
Created time: March 5, 2026 4:41 AM
Doc ID: SPEC-DPE-001
Last edited time: March 6, 2026 1:27 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🚚

**Purpose**

This spec defines the **Dispatch Planning Engine (DPE)**: a deterministic compute layer that generates **dispatch-ready plans** (routes, staff, inventory) for distributor operations.

</aside>

---

# 🧠 1. Intent

Define the **deterministic dispatch planning engine** responsible for generating optimized delivery plans for distributor operations.

The engine must:

- 🗺️ generate delivery routes
- 📦 allocate inventory
- 👷 assign delivery staff
- ✅ produce dispatch-ready plans

The dispatch engine is the **core operational compute layer** of the MindFleet platform.

Design principles:

- 🧱 deterministic execution
- 🎯 predictable outcomes
- 🧾 auditability
- 🛡️ operational reliability

<aside>
🤖

**AI boundary**

AI systems may assist with insight generation, but dispatch computation must remain **deterministic and reproducible**.

</aside>

---

# 🎯 2. Scope

This specification covers the generation of **daily dispatch plans** for distributors.

Included responsibilities:

### 🏪 Shop Selection

Determine which shops must be serviced in the current dispatch cycle.

Inputs:

- delivery cadence
- order demand
- manual inclusion

### 🧭 Route Optimization

Determine optimal sequence of shop visits.

Constraints:

- delivery geography
- travel distance
- staff capacity

### 👥 Staff Assignment

Assign delivery routes to available delivery personnel.

Inputs:

- staff availability
- route capacity
- workload balancing

### 📦 Inventory Allocation

Allocate product quantities to each shop based on:

- current inventory
- FIFO policy
- shop demand

### 🧾 Dispatch Plan Output

Final dispatch plan includes:

| Field | Description |
| --- | --- |
| dispatch_run_id | Unique identifier for the planning run |
| staff_id | Assigned delivery staff |
| route_sequence | Ordered shop visits |
| allocated_products | Inventory allocation by SKU / batch |
| planned_departure_time | Dispatch time |

---

# 🚫 3. Non Goals

The dispatch engine does not include:

- predictive demand modeling
- AI-based decision making
- customer order management
- payment processing
- route navigation

These functions belong to other platform components.

The engine strictly produces **deterministic operational plans**.

---

# 🏗️ 4. Architecture

### 🧬 Dispatch Planning Pipeline (Deterministic)

```mermaid
graph TD
	A["Input Data"] --> B["Shop Selection"]
	B --> C["Geographic Clustering"]
	C --> D["Route Optimization"]
	D --> E["Staff Assignment"]
	E --> F["Inventory Allocation (FIFO)"]
	F --> G["Dispatch Plan Generation"]
```

<aside>
🔍

**Auditability expectation**

Each stage should emit an **intermediate artifact** (inputs, constraints, outputs, decisions) so the final plan can be reproduced and explained.

</aside>

---

### 🧾 Input Data Sources

The engine consumes the following data:

| Source | Purpose |
| --- | --- |
| shops | Shop locations and service constraints |
| inventory_batches | Available inventory by batch, expiry, and quantity |
| staff | Available delivery personnel and capacities |
| delivery_rules | Cadence, cutoffs, and manual overrides |
| routing_engine | Distance + duration estimates (via Routing Gateway / OSRM) |

---

### 🧩 Geographic Clustering

Shop locations are grouped geographically to reduce routing complexity.

Example methods:

- 🟦 grid partitioning (strong determinism)
- 🎯 clustering with seeded initialization (deterministic when seeded)

Clustering ensures routes remain geographically compact.

---

### 🧭 Route Optimization

Route ordering determines visit sequence.

Primary algorithm:

```
Nearest Neighbor Heuristic
```

Optional refinement:

```
2-opt improvement
```

Routing computations may leverage the **Routing Gateway & OSRM**.

---

### 👥 Staff Assignment

Routes are assigned to delivery personnel.

Assignment criteria:

- workload balance
- geographic proximity
- vehicle capacity

Example hard constraint:

```
max_shops_per_route
```

---

### 📦 Inventory Allocation (FIFO)

Products are allocated using FIFO policy.

Inputs:

- shop demand
- available inventory batches
- batch expiry dates

Rules:

- allocations must never exceed available inventory
- partial fills are allowed when inventory is insufficient

---

### 🧾 Dispatch Output Model

The engine produces a **dispatch_run** record.

Associated entities:

| Entity | Purpose |
| --- | --- |
| dispatch_runs | Top-level dispatch plan run |
| dispatch_routes | Route-level details (per staff/vehicle) |
| dispatch_stops | Ordered shop visits (with ETAs where applicable) |
| dispatch_items | Allocated products per stop |

---

# 🔄 5. Interfaces

### 📤 Generate Dispatch Plan

Endpoint:

```
POST /dispatch_runs
```

Request:

```
{
  "dispatch_date":"YYYY-MM-DD"
}
```

Response:

```
{
  "dispatch_run_id":"uuid",
  "status":"draft"
}
```

---

### 📥 Retrieve Dispatch Plan

Endpoint:

```
GET /dispatch_runs/{dispatch_run_id}
```

Response includes:

- routes
- stops
- product allocations

---

### ✅ Approve Dispatch

Endpoint:

```
POST /dispatch_runs/{dispatch_run_id}/approve
```

Approved dispatch plans become executable by delivery staff.

---

# ⚠️ 6. Failure Modes

### 🧭 Routing Failure

Condition:

Routing engine unavailable.

Mitigation:

Fallback to simplified routing algorithm.

---

### 📉 Inventory Shortage

Condition:

Insufficient inventory for shop demand.

Mitigation:

Allocate partial quantities.

System behavior:

Log inventory shortage event.

---

### 👷 Staff Shortage

Condition:

Not enough delivery personnel.

Mitigation:

Routes redistributed among available staff.

---

### 💥 Dispatch Generation Failure

Condition:

Unexpected engine error.

Response:

```
500 DISPATCH_GENERATION_FAILED
```

System behavior:

Log failure event.

---

# 📊 7. Performance Budget

Dispatch generation must meet the following targets.

| Metric | Target | Notes |
| --- | --- | --- |
| Total dispatch generation time | &lt; 10 seconds | End-to-end, typical daily run |
| Route optimization | &lt; 5 seconds | Dominated by distance matrix + refinement |
| Inventory allocation | &lt; 2 seconds | FIFO allocation across batches |

Scale target:

```
1000+ shops
```

---

# 🔐 8. Security / RLS

Dispatch records must enforce strict tenant isolation.

Every dispatch-related entity must include:

```
tenant_id
```

All queries must operate under **Row Level Security (RLS)**.

Only authorized tenant users may:

- generate dispatch plans
- approve dispatch plans
- modify dispatch routes

Role permissions:

| Role | Permissions |
| --- | --- |
| Admin | Full control |
| Manager | Generate and approve dispatch |
| Staff | View assigned routes only |

---

# 🔭 9. Observability

### 📈 Metrics

Expose dispatch engine metrics:

```
dispatch_runs_generated
dispatch_generation_time
routing_engine_calls
inventory_allocation_conflicts
```

Metric dimensions must include:

```
tenant_id
dispatch_date
```

---

### 🪵 Logs

Log dispatch lifecycle events:

```
dispatch_created
dispatch_generated
dispatch_approved
dispatch_failed
```

Each log must include:

```
dispatch_run_id
tenant_id
timestamp
status
```

---

### 🚨 Alerts

Alert conditions:

```
dispatch_generation_failure
routing_engine_timeout
inventory_allocation_error
```

Alerts integrate with the observability stack.

---

# 🧾 10. Changelog

**Version 1.0**

- Initial specification for the Dispatch Planning Engine.