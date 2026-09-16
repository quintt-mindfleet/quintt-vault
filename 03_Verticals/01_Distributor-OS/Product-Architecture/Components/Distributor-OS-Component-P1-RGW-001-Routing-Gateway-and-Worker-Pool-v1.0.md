---
title: Routing Gateway & Worker Pool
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-RGW-001-Routing-Gateway-and-Worker-Pool-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# Routing Gateway & Worker Pool

AI summary: The Routing Gateway offloads CPU-bound route generation from API threads, ensuring responsive dispatch generation while controlling costs through OSRM-first caching. It handles route requests, enqueues jobs, and generates deterministic route artifacts, with strict observability and governance measures in place to ensure performance and security. Key responsibilities include managing job lifecycles, enforcing idempotency, and providing telemetry metrics for monitoring system health.
Component ID: P1-RGW-001
Created time: March 5, 2026 2:08 AM
Criticality: Tier 1 — Core Engine
Last edited time: March 7, 2026 5:59 PM
Layer: Routing Engine
Owner: Quintuple Technology
Risk Category: Availability, Cost Control, Performance
Runbooks: Routing Engine Failure, Dispatch Worker Pool Backlog, Routing Worker Failure Recovery
SLO: 99.9% job acceptance; route cache generation p95 < 5s per assignment; queue lag p95 < 30s
Spec Registry: Routing Optimization Strategy, Routing Gateway & Worker Pool, OSRM Routing Infrastructure, Routing Cache Strategy, Dispatch Versioning & Artifact Integrity, Job Queue & Worker Orchestration Architecture

<aside>
🗺️

**Role:** Offload routing compute from API threads by running **predictable, CPU-bound route generation** asynchronously, with **OSRM-first caching** and version-pinned artifacts for staff apps.

</aside>

## 🎯 Intent

This component offloads routing-related compute from the API request path and provides **predictable routing execution at scale**.

It exists to:

- ⚡ Keep dispatch generation and UI responsive
- 🧵 Prevent blocking API threads with routing calls
- 💸 Control routing cost via **OSRM-first + caching**
- 🧾 Produce deterministic, version-pinned route artifacts for staff apps
- 🧰 Isolate routing workloads via worker concurrency controls

**This is the compute boundary between planning and execution.**

---

## 📦 Scope

### ✅ Responsibilities

- 📥 Receive route generation requests from Dispatch Planning Engine
- 🧾 Enqueue routing jobs for each staff assignment
- 🧬 Generate route geometry once per `(dispatch_run_id, dispatch_version, staff_id)`
- 🗃️ Cache final route polyline and metrics (distance, duration)
- 🧷 Enforce idempotency for repeated jobs
- ⏱️ Apply timeouts and retries with deterministic failure handling
- 📣 Emit routing telemetry events and metrics
- 🧵 Support controlled concurrency (worker pool sizing)

### 🚫 Out of Scope

- 🧠 Stop ordering optimization logic (owned by Dispatch Planning Engine)
- 📲 Navigation loop updates (client-side only)
- 🚦 Real-time rerouting or traffic-aware ETA
- 🤖 Any AI reasoning or LLM calls
- 🧾 Billing or plan enforcement (owned by API Gateway)

---

## 🏗️ Architecture

Routing is executed asynchronously via a job queue and worker pool. Outputs are **version-pinned** so staff apps never see “route jumping” when planning changes.

### 🔁 High-level Flow (Diagram)

```mermaid
flowchart LR
	DPE["Dispatch Planning Engine"] --> RGW["Routing Gateway"]
	RGW --> C{Cache exists?<br>(tenant_id, run_id, version, staff_id)}
	C -- "Yes" --> HIT["Cache Hit: return polyline + metrics"]
	C -- "No" --> Q["Enqueue Routing Job"]
	Q --> W["Worker Pool"]
	W --> OSRM["OSRM (single call per assignment)"]
	OSRM --> DB["dispatch_route_cache"]
	DB --> EVT["Emit RouteCacheGenerated"]
```

### 🧠 Core Logic (Job Lifecycle)

1. Dispatch Planning Engine creates or approves a `dispatch_run` and assignments
2. Routing Gateway receives a request to generate route cache for each assignment
3. For each `(tenant_id, dispatch_run_id, dispatch_version, staff_id)`:
    - check if route cache exists → return (idempotent)
    - else enqueue job
4. Worker consumes job:
    - fetch ordered stops for that assignment and version
    - call OSRM **once** for full polyline for the ordered coordinate list
    - compute `route_distance_km` + `route_duration_min`
    - persist into `dispatch_route_cache`
5. Emit `RouteCacheGenerated`

<aside>
🧷

**Hard rules**

- Always version-pin output: `(dispatch_run_id, dispatch_version)`
- Never silently regenerate after approval or start; only overrides create a new version
- OSRM is primary; fallbacks must be explicit and rare
</aside>

---

## 🗃️ Data Dependencies

Core:

- `dispatch_runs`
- `dispatch_assignments`
- `dispatch_stops`
- `dispatch_route_cache`
- `event_journal`

Job state (choose one path):

- **Option A (preferred Phase 1):** Postgres-backed jobs table
    - `routing_jobs (id, tenant_id, status, attempts, payload, created_at)`
- **Option B:** Redis queue + Postgres job state
    - Redis stream/list for queue
    - `routing_jobs` for idempotency and audit

---

## ⬆️ Upstream Inputs

- Dispatch Planning Engine (assignment + stop order per staff)
- API Gateway (indirectly via plan limits and dispatch/day caps)

## ⬇️ Downstream Outputs

- Staff Execution Module (route polyline + stops pinned to version)
- Dispatch UI (manager preview geometry)
- Observability stack (latency, error rates, queue depth)

---

## 🔌 Interfaces

### 🧩 Internal APIs

- `POST /routing/jobs/dispatch/:dispatch_run_id/generate`
- `GET /routing/cache/dispatch/:dispatch_run_id/staff/:staff_id?version=<int>`
- `GET /routing/jobs/:id/status`

*(Staff app should still fetch via main API; these are internal.)*

### 📣 Events Emitted

- `RouteJobEnqueued`
- `RouteJobStarted`
- `RouteCacheGenerated`
- `RouteJobFailed`
- `RouteCacheHit`

### 📨 Request Lifecycle (Diagram)

```mermaid
sequenceDiagram
	autonumber
	participant P as Dispatch Planning Engine
	participant G as Routing Gateway
	participant Q as Queue
	participant W as Worker
	participant O as OSRM
	participant DB as Route Cache DB
	participant E as Event Bus

	P->>G: Generate routes for run_id/version
	G->>DB: Check cache keys
	alt Cache hit
		DB-->>G: Found
		G-->>P: OK (cache hit)
		G->>E: Emit RouteCacheHit
	else Cache miss
		G->>Q: Enqueue jobs (per staff assignment)
		Q-->>W: Job
		W->>O: OSRM route call (once)
		O-->>W: Polyline + metrics
		W->>DB: Upsert dispatch_route_cache
		W->>E: Emit RouteCacheGenerated
	end
```

---

## 🚨 Failure Modes

- ⏳ OSRM timeout or non-200 response
- 🧵 Job queue backlog (workers saturated)
- 🧷 Duplicate jobs causing wasted compute (idempotency failure)
- 🗄️ Route cache write failure (DB contention)
- 🔁 Version drift (cache generated for wrong version)
- 🧭 Malformed stop list (missing geo coordinates)

### 🧯 Mitigations

- strict payload validation at enqueue
- unique constraint on `dispatch_route_cache`:
    - `(tenant_id, dispatch_run_id, dispatch_version, staff_id)` UNIQUE
- retries with bounded attempts
- dead-letter state after N failures
- include `dispatch_version` in every job payload and DB query

---

## 📈 Observability

### 📊 Metrics

- `routing_queue_depth`
- `routing_job_lag_ms`
- `route_cache_generate_time_ms`
- `route_cache_hit_rate`
- `osrm_request_count`
- `osrm_timeout_count`
- `routing_job_failure_count`

### 🧾 Logs

- `RouteJobEnqueued`
- `RouteJobStarted`
- `RouteCacheGenerated`
- `RouteJobFailed`

All logs include:

- `tenant_id`
- `dispatch_run_id`
- `dispatch_version`
- `staff_id`
- `request_id`

### 📉 Capacity Snapshot (Template)

| Signal | Target | Observed | Notes |
| --- | --- | --- | --- |
| Route gen p95 per assignment | < 5s | <fill> | <fill> |
| Queue lag p95 | < 30s | <fill> | <fill> |
| Cache hit rate | > 70% | <fill> | <fill> |

---

## 🔐 Security & Governance

- 🧷 Tenant isolation: all route cache rows include `tenant_id`
- 🔒 Staff can only read their own route cache via API-layer authorization or RLS
- 🚫 Routing jobs are server-only (no client enqueue)
- 🧾 Deterministic version pinning prevents “route jumping back” bugs
- 🚫 No AI usage inside routing compute loop

### ✅ Governance Checklist

- [ ]  Cache key includes `dispatch_version` everywhere
- [ ]  Unique constraint prevents duplicate cache rows
- [ ]  Worker retries are bounded and observable
- [ ]  Dead-letter behavior is documented and has a runbook

---

## ⚙️ Scalability Considerations

- worker pool scales horizontally based on queue depth
- routing compute is CPU-bound (predictable cost)
- caching makes repeat fetches read-only (cheap)
- OSRM called once per assignment polyline (avoid O(n²) calls)
- job prioritization: approved or in-progress runs > planned previews

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial implementation (enqueue + worker + route cache)
- v1.1 Added idempotency + dead-letter jobs
- v1.2 Added queue prioritization + expanded telemetry