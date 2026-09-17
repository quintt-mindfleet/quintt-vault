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
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-RGW-001-Routing-Gateway-and-Worker-Pool-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Routing Gateway & Worker Pool

AI summary: The Routing Gateway and Worker Pool architecture enables asynchronous, horizontally-scalable routing computations for the Dispatch Planning Engine, isolating these processes from core APIs. Key responsibilities include processing routing jobs, generating distance matrices, and optimizing routes, while integrating with the OSRM routing engine. The system focuses on dispatch-time routing computations, ensuring operational stability and predictable latency. Performance targets include low job enqueue latency and efficient handling of concurrent routing jobs, with security measures in place to protect tenant data and restrict access to internal services.
Changelog: Version 1.0
Initial specification for the Routing Gateway and Worker Pool infrastructure.
Component: Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md), OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md), Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md)
Created time: March 5, 2026 5:36 AM
Doc ID: SPEC-RGW-001
Last edited time: March 6, 2026 1:18 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🧭

**Purpose:** Asynchronous, horizontally-scalable routing computation for the Dispatch Planning Engine (DPE), isolated from core APIs.

**Core integrations:** Routing Gateway → Job Queue → Worker Pool → OSRM.

</aside>

# 1. Intent 🎯

Define the **Routing Gateway and Worker Pool architecture** responsible for executing routing computations required by the Dispatch Planning Engine.

The routing system must:

- handle routing workloads asynchronously
- isolate routing computation from core API services
- scale horizontally under routing demand
- integrate with the OSRM routing engine

This architecture ensures that **heavy routing computation does not block backend services**, allowing the platform to maintain predictable latency and operational stability.

---

# 2. Scope ✅

This specification covers the routing infrastructure responsible for processing routing jobs.

Included responsibilities:

### Routing Job Processing

Accept routing computation requests and enqueue them for worker execution.

---

### Distance Matrix Generation

Compute travel distance and duration between multiple geographic locations.

---

### Route Optimization

Determine efficient ordering of shop visits using routing algorithms.

---

### Worker Pool Execution

Execute routing jobs concurrently using worker processes.

---

### OSRM Integration

Delegate road network calculations to the OSRM routing service.

---

# 3. Non Goals 🚫

This specification does not include:

- route navigation
- GPS tracking
- live traffic optimization
- vehicle telematics

The routing gateway focuses strictly on **dispatch-time routing computation**.

---

# 4. Architecture 🏗️

### Routing Infrastructure Overview

Routing services operate independently from core backend services.

Architecture:

```mermaid
flowchart TB
	DPE["Dispatch Planning Engine"] --> RG["Routing Gateway\n(stateless)"]
	RG --> Q["Routing Job Queue\n(durable + retry)"]
	Q --> WP["Worker Pool\n(horizontal scale)"]
	WP --> OSRM["OSRM Routing Engine\n(table/route)"]

	WP --> RS["Result Store\n(optional: cache/db)"]
	RS --> DPE
```

---

### Routing Gateway

The Routing Gateway acts as the **entry point for routing requests**.

Responsibilities:

- receive routing requests
- validate input data
- enqueue routing jobs
- return job status

The gateway must remain lightweight and stateless.

---

### Job Queue

Routing jobs are stored in a queue for asynchronous processing.

Queue responsibilities:

- store routing tasks
- distribute jobs to workers
- support retry logic
- guarantee job durability

Example job payload:

```
{
  "job_id":"uuid",
  "tenant_id":"uuid",
  "locations": [
    {"lat":12.97, "lon":77.59},
    {"lat":12.98, "lon":77.61}
  ],
  "depot": {"lat":12.96, "lon":77.58}
}
```

---

### Worker Pool

Worker processes execute routing jobs.

Responsibilities:

- retrieve jobs from queue
- compute distance matrices
- perform route optimization
- return routing results

Workers must operate independently and support horizontal scaling.

---

### OSRM Integration

Workers communicate with OSRM to obtain road network distances.

Example OSRM request:

```
/table/v1/driving/{coordinates}
```

The OSRM service returns travel distances and durations.

---

### Job Lifecycle

Routing job lifecycle:

```mermaid
sequenceDiagram
	autonumber
	participant DPE as Dispatch Planning Engine
	participant RG as Routing Gateway
	participant Q as Job Queue
	participant W as Worker
	participant OSRM as OSRM

	DPE->>RG: POST /routing/jobs
	RG->>Q: enqueue(job)
	RG-->>DPE: 202 {job_id, status: queued}
	W->>Q: poll/claim(job)
	W->>OSRM: /table (distance + duration)
	OSRM-->>W: matrix
	W-->>Q: update status=completed + result pointer
	DPE->>RG: GET /routing/jobs/{job_id}
	RG-->>DPE: result (sequence, distance, duration)
```

---

# 5. Interfaces

### Submit Routing Job

Endpoint:

```
POST /routing/jobs
```

Request example:

```
{
  "tenant_id":"uuid",
  "locations": [
    {"lat":12.9716, "lon":77.5946},
    {"lat":12.9721, "lon":77.6012}
  ],
  "depot": {"lat":12.9600, "lon":77.5800}
}
```

Response:

```
{
  "job_id":"uuid",
  "status":"queued"
}
```

---

### Retrieve Routing Result

Endpoint:

```
GET /routing/jobs/{job_id}
```

Response example:

```
{
  "route_sequence": ["shop1","shop2","shop3"],
  "distance_total":18.5,
  "duration_total":52
}
```

---

### Worker Internal Interface

Workers poll routing jobs from the queue and update job status.

Statuses:

| Status | Description |
| --- | --- |
| queued | waiting for worker |
| processing | worker executing job |
| completed | result ready |
| failed | job execution failed |

---

# 6. Failure Modes

### Worker Crash

Condition:

Worker process terminates unexpectedly.

Mitigation:

Job returned to queue for retry.

---

### OSRM Service Unavailable

Condition:

OSRM instance unavailable.

Mitigation:

Retry request with exponential backoff.

Maximum retries:

```
3
```

---

### Routing Job Timeout

Condition:

Routing computation exceeds allowed time.

Mitigation:

Terminate job and mark as failed.

---

### Queue Backlog

Condition:

Too many pending routing jobs.

Mitigation:

Scale worker pool horizontally.

---

# 7. Performance Budget ⚡

<aside>
📈

**SLO snapshot (target):** keep enqueue + scheduling overhead negligible vs OSRM/optimization compute.

</aside>

Routing infrastructure must handle large routing workloads.

| Metric | Target |
| --- | --- |
| Job enqueue latency | < 20 ms |
| Worker job retrieval | < 50 ms |
| Routing computation | < 5 seconds |
| Total job completion | < 7 seconds |

Worker pool must scale to handle:

```
100+ concurrent routing jobs
```

---

# 8. Security / RLS

Routing jobs must include tenant context.

Required field:

```
tenant_id
```

Routing workers must process jobs in isolation per tenant.

Routing endpoints are **internal-only APIs**.

External clients cannot access routing infrastructure.

---

### Access Control

Only the Dispatch Planning Engine and internal services may submit routing jobs.

Gateway authentication required for routing endpoints.

---

# 9. Observability 🔭

<aside>
📊

**Dashboards (suggested):**

- Queue depth vs worker count
- p50/p95 routing compute time
- OSRM error/timeout rates
- Retry rate & dead-letter volume
</aside>

<aside>
🚨

**Paging triggers (suggested):**

- sustained queue growth
- elevated failure rate
- OSRM timeouts above threshold
- worker crash loop
</aside>

### Metrics

Expose routing infrastructure metrics:

```
routing_jobs_created
routing_jobs_completed
routing_jobs_failed
routing_queue_depth
worker_utilization
```

Metrics labels:

```
tenant_id
job_status
worker_id
```

---

### Logs

Routing logs must capture:

```
job_id
tenant_id
worker_id
duration_ms
status
```

These logs support routing diagnostics.

---

### Alerts

Alert triggers:

```
worker_crash_rate
queue_backlog_growth
routing_failure_rate
OSRM_timeout_rate
```

Alerts integrate with the observability stack.

---

# 10. Changelog

Version 1.0

Initial specification for the Routing Gateway and Worker Pool infrastructure.