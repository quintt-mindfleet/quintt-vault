---
title: Routing Worker Pool & Queue Architecture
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
  - "[[Distributor-OS-ADR-Governance-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-ROUTE-WORKER-001-Routing-Worker-Pool-and-Queue-Architecture-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Routing Worker Pool & Queue Architecture

ADR ID: ADR-ROUTE-WORKER-001
AI summary: Standardize routing on a queue-backed worker pool: API enqueues routing jobs; scalable workers compute via OSRM and persist version-bound artifacts + cache outputs; queue depth enables explicit backpressure and worker-scoped retries.
Components: Routing Gateway & Worker Pool, OSRM Service
Consequences: Positive: isolates routing failures from core APIs; enables independent worker autoscaling; improves observability of backlog/throughput; cleaner cost/performance tuning; reduces API timeout risk.

Negative: more operational moving parts; queue management becomes critical; retry storms/stuck jobs require explicit controls; worker health telemetry becomes mandatory.
Context: Routing is compute-heavy and has different scaling and failure characteristics than the core API. Approved architecture already separates routing via Dispatch Engine → Routing Gateway → Job Queue → Worker Pool → OSRM to prevent routing computations from blocking core services.

The Phase II scaling addendum reinforces background workers, async dispatch compute, OSRM clustering strategy, and worker pool scaling as tenant count grows.

Without an ADR, risks include routing compute falling back into API paths, no backpressure control, no separate retry policy, noisy-neighbor contention, and weak operational isolation between business APIs and map/routing workloads.
Created time: March 7, 2026 3:37 PM
Date: March 7, 2026
Decision Detail: Adopt a queue-backed routing worker pool as the mandatory execution architecture for routing-intensive workloads. Routing tasks (distance computation, route geometry generation, route cache generation, routing refresh on override/version changes) must execute off the API thread. A queue mediates execution with observable depth/backlog and explicit backpressure. Workers scale independently from API replicas, and retries are handled within worker/queue semantics, producing visible terminal states. Routing results are persisted, version-bound artifacts and cache outputs for downstream consumption.
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 5:27 PM
Related Specs: Routing Gateway & Worker Pool, OSRM Routing Infrastructure, Routing Optimization Strategy
Status: Accepted

<aside>
🚦

**ADR-ROUTE-WORKER-001 — Routing Worker Pool & Queue Architecture**

- Goal: keep core APIs stable by isolating **routing compute + failures**
- Principle: **queue-backed workers** with explicit backpressure + retries
</aside>

<aside>
🏷️

**Metadata**

- **Status:** Proposed
- **Date:** March 7, 2026 → March 7, 2026
</aside>

<aside>
🧭

**Decision (1-liner)**

Routing runs only in a **queue-backed worker pool** (never inline on API threads).

</aside>

### End-to-end execution topology

```mermaid
graph LR
	DE["Dispatch Engine"] --> RG["Routing Gateway\n(job creation + validation)"]
	RG --> Q["Job Queue"]
	Q --> WP["Routing Worker Pool\n(scale independently)"]
	WP --> OSRM["OSRM Cluster"]
	WP --> DB["Artifacts + Cache Storage"]
	API["Core Business APIs"] -. "isolated from routing" .- WP
```

### Backpressure + retry semantics

```mermaid
graph TD
	Q["Queue depth"] --> Ops["Ops dashboards + alerts"]
	Q --> Throttle["Throttle / defer / prioritize"]
	Fail["OSRM/provider failures"] --> Retry["Worker-scoped retries\n(backoff + limits)"]
	Retry --> Term["Terminal states:\nready | failed | dead-letter"]
```

### Worker lifecycle (high level)

```mermaid
sequenceDiagram
	participant G as Routing Gateway
	participant Q as Queue
	participant W as Worker
	participant O as OSRM
	participant S as Storage
	G->>Q: Enqueue routing_job
	W->>Q: Dequeue job
	W->>O: Distance/time + geometry (as needed)
	W->>S: Persist artifacts + route cache
	W-->>S: Mark job terminal state
```

## Context

Routing is a compute-heavy domain with different scaling and failure characteristics from the core API. The approved routing architecture already uses a pattern of Dispatch Engine → Routing Gateway → Job Queue → Worker Pool → OSRM. This separation exists to prevent routing computations from blocking core services. 
MindFleet Distributor OS

The Phase II scaling addendum further strengthens this by explicitly calling for background workers, async dispatch compute, OSRM clustering strategy, and worker pool scaling as tenant count grows. 
MindFleet Distributor OS - Phas…

Without an ADR, the system risks:

- routing compute falling back into API paths
- no backpressure control
- no separate retry policy for routing failures
- noisy-neighbor compute contention
- weak operational isolation between core business APIs and map/routing workloads

## Decision

MindFleet will adopt a **queue-backed routing worker pool** as the mandatory execution architecture for routing-intensive workloads.

### Decision Details

1. **Routing workloads execute off the API thread**
    - distance computation
    - route geometry generation
    - route cache generation
    - routing refresh after valid override/version change
2. **A queue mediates routing execution**
    - accepted work becomes queued jobs
    - workers consume jobs asynchronously
    - queue depth becomes a first-class operational metric
3. **Routing workers are independently scalable**
    - worker count may scale without scaling API replicas
    - routing compute remains isolated from core request handling
4. **Routing retry policy is worker-scoped**
    - transient OSRM/provider failures retry through queue semantics
    - permanent failures become visible terminal job states
5. **Routing results are persisted artifacts**
    - not ephemeral in-memory calculations
    - route outputs bind to dispatch version and staff assignment
    - workers write route cache outputs for downstream consumption
6. **Backpressure must be explicit**
    - queue backlog is observable
    - system may defer, throttle, or prioritize work under load
    - no hidden unbounded routing fan-out

## Alternatives Considered

### 1. Inline routing calls inside API endpoints

Rejected.

This increases latency variance and couples user requests to routing instability.

### 2. Shared generic worker pool for all background tasks with no routing isolation

Rejected.

Routing has distinct scaling and failure patterns. Co-mingling it with other workloads increases noisy-neighbor risk.

### 3. Client-side route generation

Rejected.

This weakens governance, reproducibility, and artifact integrity.

## Consequences

### Positive

- Stronger isolation of routing failures
- Independent worker autoscaling
- Better observability of routing backlog and throughput
- Cleaner cost/performance tuning
- Reduced API timeout risk

### Negative

- More moving parts operationally
- Queue management becomes critical
- Retry storms and stuck jobs require explicit controls
- Worker health telemetry becomes mandatory

### Follow-on Requirements

- routing queue schema or provider choice
- worker heartbeat model
- job retry/backoff policy
- priority strategy
- runbooks for queue backlog and worker failure