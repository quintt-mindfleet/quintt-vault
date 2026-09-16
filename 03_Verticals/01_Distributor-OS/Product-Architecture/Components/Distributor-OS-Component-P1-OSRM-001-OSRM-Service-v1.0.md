---
title: OSRM Service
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-OSRM-001-OSRM-Service-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# OSRM Service

AI summary: The OSRM service is a self-hosted routing backend that provides route geometry, distance, and duration for ordered stops, focusing on stable road-network routing. It maintains routing profiles for bikes and cars, supports controlled capacity, and exposes health endpoints. Key responsibilities include serving route APIs and managing performance metrics, while it is out of scope for dispatch planning and real-time traffic updates. The architecture is stateless, relying on prebuilt routing graphs, and it includes strict failure mode mitigations and scalability considerations.
Component ID: P1-OSRM-001
Created time: March 5, 2026 2:08 AM
Criticality: Tier 1 — Core Engine
Last edited time: March 7, 2026 6:00 PM
Layer: Routing Engine
Owner: Quintuple Technology
Risk Category: Availability, Cost Control, Performance
Runbooks: Routing Engine Failure, Routing Cache Miss Storm, Routing Worker Failure Recovery
SLO: 99.5% routing request success; p95 < 800ms for route calls within Chennai-scale graphs
Spec Registry: Routing Optimization Strategy, Routing Gateway & Worker Pool, OSRM Routing Infrastructure, Routing Cache Strategy, Job Queue & Worker Orchestration Architecture

<aside>
🧭

**Role:** Self-hosted **OSRM routing backend** that returns **route geometry + distance + duration** for ordered stops. Treated as **infrastructure**, not an intelligence layer.

</aside>

## 🎯 Intent

This component provides the **road-network routing backend** used to generate realistic driving paths (polylines), distances, and durations for ordered stop lists.

It exists to:

- 🛣️ Replace straight-line distance with road-network distance
- 🧷 Produce stable route geometry for staff navigation views
- 💸 Keep routing costs predictable (self-hosted and fixed infra)
- 🧱 Serve as a deterministic routing primitive for the Routing Gateway & Worker Pool

**OSRM is an infrastructure dependency, not an intelligence layer.**

---

## 📦 Scope

### ✅ Responsibilities

- 🧩 Serve OSRM `route` (and optionally `table`) APIs for road-distance calculations
- 🧷 Provide polyline geometry, distance, and duration for ordered stop sequences
- 🚲 Maintain routing profiles (bike and car) aligned with delivery vehicle types
- ❤️ Expose health endpoints and performance telemetry
- 🧰 Support controlled capacity (concurrency, timeouts) to protect upstream services

### 🚫 Out of Scope

- 🧠 Stop ordering optimization (owned by Dispatch Planning Engine)
- 🧾 Dispatch planning and assignment decisions
- 🚦 Real-time traffic-aware ETA or rerouting
- 🗄️ Storage of operational data (OSRM is stateless)
- 🧷 Any tenant-aware logic (OSRM is global infra)

---

## 🏗️ Architecture

OSRM runs as a stateless service with prebuilt routing graphs (OpenStreetMap extracts). MindFleet calls OSRM via the Routing Gateway workers.

### 🔁 Request Flow (Diagram)

```mermaid
flowchart LR
	A["Routing Worker"] --> B["OSRM /route"]
	B --> C["Geometry + Distance + Duration"]
	C --> D["Persist to dispatch_route_cache"]
	D --> E["Staff App / Dispatch UI reads cache"]
```

### 🧠 Core Logic

**Routing Gateway workflow:**

1. Worker sends ordered coordinates to OSRM `/route`
2. OSRM returns:
    - route geometry (polyline or GeoJSON)
    - distance (meters)
    - duration (seconds)
3. Worker persists outputs into `dispatch_route_cache`

**Constraints:**

- OSRM must be called **once per assignment** (not per pairwise distance)
- strict timeouts are enforced at the caller (Routing Gateway)
- if OSRM degrades, upstream fails fast and marks jobs failed deterministically

### 🚲 Profiles

- `bike` (default for 2-wheeler distribution)
- `car` (fallback profile if needed)
- optional `auto` (3-wheeler) later if tuned

### 🗃️ Data Dependencies

OSRM does not read MindFleet DB tables.

It depends on:

- 🗺️ OSM extract files
- 🧱 OSRM preprocessed graph files
- 🧩 profile configuration files

Operational metadata (outside OSRM):

- vehicle_type → osrm_profile mapping stored in MindFleet DB

---

## 🔌 Interfaces

### 🧩 Endpoints (Internal Network)

- `GET /route/v1/<profile>/<lng,lat;...>?overview=full&geometries=polyline`
- `GET /table/v1/<profile>/<lng,lat;...>` *(optional Phase 1; avoid for large N)*

### ❤️ Health

- `GET /health` (reverse-proxy health)
- `GET /status` (optional wrapper endpoint)

### 📣 Events Emitted

OSRM itself emits no MindFleet events.

MindFleet emits:

- `OSRMRequestSucceeded`
- `OSRMRequestFailed`
- `OSRMTimeout`
- `OSRMDegraded`

---

## 🚨 Failure Modes

- ⏳ Route request timeout (large stop list or overloaded CPU)
- 🧭 Malformed coordinate list
- 🧩 Profile mismatch (vehicle type unmapped)
- 🧱 Degraded graph build (bad extract or corrupted files)
- 🧠 Memory pressure or OOM
- 🔁 Node crash or container restart loops

### 🧯 Mitigations

- strict stop count caps per request (enforced upstream)
- concurrency limits at reverse proxy
- retry with backoff only for transient 5xx
- circuit breaker in Routing Gateway (fail fast if degraded)
- staged graph builds + checksum validation before deploy

---

## 📈 Observability

### 📊 Metrics

- `osrm_request_count`
- `osrm_request_latency_ms`
- `osrm_timeout_count`
- `osrm_5xx_count`
- `osrm_cpu_utilization`
- `osrm_memory_utilization`

### 🧾 Logs

- `route_request_received`
- `route_request_failed`
- `graph_load_event`
- `service_restart_event`

Upstream logs should include:

- `request_id`
- `dispatch_run_id`
- `dispatch_version`
- `staff_id`

### 📉 SLO / Capacity Snapshot (Template)

| Signal | Target | Observed | Notes |
| --- | --- | --- | --- |
| Route success rate | 99.5% | <fill> | <fill> |
| Route latency p95 | < 800ms | <fill> | <fill> |
| Timeout rate | < 0.5% | <fill> | <fill> |

---

## 🔐 Security & Governance

- OSRM is isolated on an internal network (not public)
- access only from Routing Gateway and Workers
- no tenant context passed to OSRM
- request payload contains only coordinates (no PII)
- strict request size limits to prevent abuse

### ✅ Governance Rules

- OSRM is never used inside iterative compute loops that cause cost explosion
- avoid O(n²) matrix calls at scale (use OSRM route once per assignment)

---

## ⚙️ Scalability Considerations

- horizontal scaling behind an internal load balancer
- pre-warmed graph files (avoid cold start)
- partition by region if multi-city expansion occurs
- enforce upstream stop caps; large route calls must be chunked or rejected
- caching at MindFleet layer prevents repeated routing calls

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial OSRM deployment (bike + car profiles)
- v1.1 Added reverse proxy timeouts + concurrency limits
- v1.2 Added multi-instance load balancing