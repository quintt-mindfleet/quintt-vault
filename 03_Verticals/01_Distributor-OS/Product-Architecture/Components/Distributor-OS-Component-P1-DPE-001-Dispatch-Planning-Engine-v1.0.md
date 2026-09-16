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
  - "[[Distributor-OS-System-Architecture-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-DPE-001-Dispatch-Planning-Engine-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# Dispatch Planning Engine

AI summary: The dispatch planning engine generates a deterministic dispatch plan from tenant operational data, ensuring reproducible outputs and workload-balanced staff assignments. It selects eligible shops, computes dispatch drafts, enforces capacity constraints, and produces auditable outputs. The architecture includes a single orchestrated job pipeline, with defined responsibilities and out-of-scope items. Key metrics and observability features are outlined, along with failure modes, security measures, and scalability considerations.
Component ID: P1-DPE-001
Created time: March 5, 2026 2:08 AM
Criticality: Tier 1 — Core Engine
Last edited time: March 7, 2026 5:58 PM
Layer: Backend
Owner: Quintuple Technology
Risk Category: Availability, Data Integrity, Performance
Runbooks: Dispatch Version Drift, Dispatch Worker Pool Backlog, Dispatch Engine Failure Recovery, Inventory Allocation Conflict
SLO: Dispatch generation p95 < 10s for 1,000 shops; 99.9% successful dispatch jobs
Spec Registry: Dispatch Planning Engine`, Routing Optimization Strategy, Inventory Allocation & FIFO Ledger, Routing Gateway & Worker Pool, OSRM Routing Infrastructure, Event Journal Architecture, Dispatch Versioning & Artifact Integrity, Routing Cache Strategy, Financial Documents & Payment Recording Model, Override Governance System, MindFleet First Dispatch Experience, Dispatch Planner UX Specification, Job Queue & Worker Orchestration Architecture

<aside>
🧠

**Role:** Deterministic engine that converts **tenant operational state** into an auditable, versioned **dispatch plan** (assignments, stops, line items) with reproducible outputs.

</aside>

## 🎯 Intent

This component generates a **deterministic dispatch plan** from tenant operational data.

It replaces memory-driven dispatch decisions with:

- 🧾 Policy-gated, reproducible allocation
- ⚖️ Workload-balanced staff assignments
- 🧭 Predictable routing inputs
- 🧪 Auditable outputs (journaled + diffable)

**This is the core execution engine** that converts “registry state” into “work to be done.”

---

## 📦 Scope

### ✅ Responsibilities

- 🏪 Select eligible shops for a dispatch window (cadence + readiness filters)
- 👥 Compute dispatch draft (staff assignments + stop ordering inputs)
- 🚚 Enforce capacity constraints (staff + vehicle + max load)
- 🧾 Produce deterministic outputs (same inputs → same outputs)
- 💾 Persist dispatch artifacts atomically (run, stops, line items, hashes)
- 📣 Emit governance events (planned, approved, overridden)
- 🧷 Support override workflow by producing new versions (no silent mutation)
- 📈 Provide confidence + data quality scoring for the run

### 🚫 Out of Scope

- 🗺️ Route geometry generation (OSRM polyline)
- 🔁 Navigation loop or real-time rerouting
- 📲 Staff execution status updates
- 🧾 Invoice generation and payment recording
- 🤖 AI intent parsing (handled by AI Layer)

---

## 🏗️ Architecture

Deterministic pipeline executed as a single orchestrated job (sync for small loads, async at scale).

### 🔁 End-to-end Pipeline (Diagram)

```mermaid
flowchart TD
	A["Load registry state<br>(shops, cadence, geo, staff, vehicles, inventory)"] --> B["Eligibility + Readiness Filters"]
	B --> C["Build Demand<br>DR + IR"]
	C --> D["Apply Capacity Constraints<br>vehicle load + stops/staff"]
	D --> E["Geo Clustering<br>H3 / k-means"]
	E --> F["Assignment Optimizer<br>balance objective"]
	F --> G["Stop Ordering Heuristic<br>deterministic + optional 2-opt"]
	G --> H["Inventory Allocation<br>FIFO"]
	H --> I["Compute hashes + scores<br>inputs_hash, confidence, data_quality"]
	I --> J["Persist Versioned Artifacts<br>run + assignments + stops + line items"]
	J --> K["Emit Governance Events<br>planned/approved/overridden"]
```

### 🧠 Core Logic (Dispatch Draft Generation v1)

1. Fetch candidate shops (tenant-scoped)
2. Apply cadence filter (today’s eligible shops)
3. Validate geo readiness (geo present, precision threshold)
4. Build demand quantities
    - **DR**: from explicit SKU quantities
    - **IR**: from rolling averages or cluster fallback (if enabled)
5. Apply capacity constraints
    - per-vehicle max load
    - per-staff stop count target
6. Cluster shops geographically (H3 or k-means)
7. Assign clusters to staff (balance objective)
8. Generate stop order per staff (deterministic heuristic + optional 2-opt)
9. Allocate inventory (FIFO rules)
10. Compute `inputs_hash` + `confidence_score` + `data_quality_score`
11. Persist atomically (versioned)
    - `dispatch_run` (version = 1)
    - assignments + stops + line items (versioned)
    - event journal entries

<aside>
🧷

**Hard rules (Phase 1)**

- After **APPROVED**, the dispatch is locked.
- No background recompute after approval.
- Any change requires **override → version increment**.
</aside>

---

## 🗃️ Data Dependencies

- `tenant_shops` (shops registry)
- `shop_cadence`
- `shop_geo` (or embedded geo fields)
- `sku_catalog`
- `shop_sku_profiles` (optional v1)
- `staff`
- `vehicles`
- `warehouses`
- `inventory_batches` (FIFO)
- `dispatch_runs`
- `dispatch_assignments`
- `dispatch_stops`
- `dispatch_line_items`
- `event_journal`

---

## 🔌 Interfaces

### 🧩 Internal APIs

- `POST /dispatch/generate`
- `GET /dispatch/:id`
- `POST /dispatch/:id/approve`
- `POST /dispatch/:id/override`

### 📣 Events Emitted

- `DispatchPlanned`
- `DispatchApproved`
- `DispatchOverridden`
- `DispatchLocked`
- `DispatchComputeFailed`
- `InventoryShortageDetected`

### 🧭 Governance Lifecycle (Diagram)

```mermaid
stateDiagram-v2
	[*] --> PLANNED
	PLANNED --> APPROVED
	PLANNED --> OVERRIDDEN
	OVERRIDDEN --> PLANNED: NewVersion
	APPROVED --> LOCKED
```

---

## 🚨 Failure Modes

- 📦 Insufficient inventory for DR quantities
- 🧭 Invalid or missing shop geo data
- 👥 Staff or vehicle capacity exceeded
- 🗄️ DB contention during FIFO allocation
- ⏳ Dispatch compute timeout (large shop count)
- 🔁 Version conflict during override

<aside>
🧯

For each failure mode, capture: **Detection → Impact → Mitigation → Runbook**.

</aside>

---

## 📈 Observability

### 📊 Metrics

- `dispatch_compute_time_ms`
- `dispatch_candidate_shops_count`
- `dispatch_stops_total`
- `dispatch_inventory_shortage_count`
- `dispatch_confidence_score`
- `dispatch_version_conflict_count`

### 🧾 Logs

- `DispatchPlanned`
- `DispatchApproved`
- `DispatchOverridden`
- `DispatchComputeFailed`

All logs include:

- `tenant_id`
- `dispatch_run_id`
- `dispatch_version`
- `request_id`

### 📉 Performance Snapshot (Template)

| Workload Size | Target p95 | Observed p95 | Notes |
| --- | --- | --- | --- |
| 100 shops | <fill> | <fill> | <fill> |
| 1,000 shops | < 10s | <fill> | <fill> |
| 10,000 shops | <fill> | <fill> | <fill> |

---

## 🔐 Security & Governance

- 🧷 Tenant isolation via `tenant_id` on all reads and writes
- 🧱 RLS enforced at table level
- 🔒 Dispatch immutability enforced after approval or start
- 🧾 Overrides require reason tags + diff logging
- 🧬 Versioned rows prevent silent mutations

### ✅ Governance Checklist

- [ ]  Determinism is defined (ordering, tie-breakers, random seeds)
- [ ]  `inputs_hash` captures all inputs that affect outputs
- [ ]  Approval locks the run and prevents mutation
- [ ]  Override always creates a new version
- [ ]  All transitions emit events and are journaled

---

## ⚙️ Scalability Considerations

- 🧵 Async compute for large dispatch sets
- 🧩 Geographic clustering reduces complexity
- 🗺️ Distance caching prevents OSRM O(n²) calls
- 🧾 Deterministic `inputs_hash` enables reproducibility and caching
- 🧰 Worker pool scales routing geometry separately from planning

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial implementation
- v1.1 Added clustering + capacity constraints
- v1.2 Added versioned overrides + `inputs_hash` reproducibility