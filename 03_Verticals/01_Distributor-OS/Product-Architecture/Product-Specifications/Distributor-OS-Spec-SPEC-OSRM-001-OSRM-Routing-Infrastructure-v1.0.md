---
title: OSRM Routing Infrastructure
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-OSRM-001-OSRM-Routing-Infrastructure-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# OSRM Routing Infrastructure

AI summary: The OSRM routing infrastructure provides road distance calculations, travel duration estimations, and routing paths for the MindFleet system, utilizing OpenStreetMap data. It operates with high availability and predictable latency, supporting multiple routing requests per second. Key components include the OSRM engine, routing profiles, and a dedicated service deployment model. The infrastructure excludes live traffic updates and real-time congestion analysis, focusing instead on dispatch planning needs. Performance targets are set for latency and request handling, with observability metrics and alerting mechanisms in place to ensure reliability.
Changelog: Version 1.0
Initial specification for OSRM routing infrastructure.
Component: OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md), Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md)
Created time: March 5, 2026 5:49 AM
Doc ID: SPEC-OSRM-001
Last edited time: March 6, 2026 1:18 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🗺️

**Role:** Road-network routing layer for MindFleet — provides distance, duration, and route geometry used by the Dispatch Planning Engine via the Routing Gateway.

**Key OSRM APIs:** `table` (matrix), `route` (path).

</aside>

# 1. Intent 🎯

Define the **OSRM routing infrastructure** responsible for providing road-network-based distance and travel time calculations used by the MindFleet routing system.

The OSRM service must provide:

- road distance calculations
- travel duration estimation
- routing paths between geographic locations

The OSRM infrastructure supports the Dispatch Planning Engine by supplying accurate routing data required for delivery route optimization.

The service must operate with:

- high availability
- predictable latency
- scalable infrastructure

---

# 2. Scope ✅

This specification governs the deployment and operation of the **OSRM routing engine** used by the platform.

Included capabilities:

### Distance Matrix Computation

Compute pairwise travel distances between multiple locations.

Used during route planning.

---

### Route Path Calculation

Compute the actual road path between two locations.

Useful for generating navigation routes.

---

### Road Network Data

OSRM must use **OpenStreetMap (OSM)** data for routing.

Map data must be periodically updated to reflect road network changes.

---

### Integration with Routing Gateway

The OSRM service operates behind the Routing Gateway.

All requests must flow through the gateway.

---

# 3. Non Goals 🚫

The OSRM infrastructure does not include:

- live traffic updates
- real-time congestion analysis
- vehicle tracking
- driver navigation UI

These capabilities are outside the scope of dispatch planning.

---

# 4. Architecture 🏗️

### Routing Service Stack

OSRM operates as the lowest layer in the routing infrastructure.

Architecture:

```mermaid
flowchart TB
	DPE["Dispatch Planning Engine"] --> RG["Routing Gateway"]
	RG --> WP["Worker Pool"]
	WP --> OSRM["OSRM Cluster\n(multiple instances)"]
	OSRM --> OSM["OpenStreetMap Data"]

	subgraph OSRM["OSRM Cluster"]
		DIR["osrm-routed\nHTTP API"]
		DATA["Preprocessed graph\n.osrm files"]
	end
```

---

### OSRM Components

The OSRM service consists of:

| Component | Purpose |
| --- | --- |
| OSRM Engine | routing calculations |
| Routing Profiles | vehicle travel configuration |
| Map Data | road network data |

---

### OSRM Profiles

Routing profiles define vehicle behavior.

Example profile:

```
driving
```

Profile parameters include:

- road accessibility
- travel speed
- vehicle restrictions

The platform initially supports **driving profile only**.

---

### Map Data Processing

OSRM requires preprocessing of OpenStreetMap data.

Processing pipeline:

```mermaid
flowchart LR
	A["Download OSM extract"] --> B["osrm-extract\n(profile: driving)"]
	B --> C["osrm-partition"]
	C --> D["osrm-customize"]
	D --> E["osrm-routed\nserve traffic"]
```

This process generates routing indexes required for fast queries.

---

### Service Deployment

OSRM must run as a dedicated service.

Deployment model:

```
OSRM Instance
      ↓
HTTP Routing API
```

The service must support horizontal scaling by running multiple instances.

---

# 5. Interfaces

### Route Calculation

Endpoint:

```
/route
```

Example request:

```
GET /route/v1/driving/{lon1},{lat1};{lon2},{lat2}
```

Response includes:

- route geometry
- distance
- duration

---

### Distance Matrix

Endpoint:

```
/table
```

Example request:

```
GET /table/v1/driving/{coordinates}
```

Response:

- distance matrix
- duration matrix

This endpoint is used during dispatch planning.

---

### Health Check

Endpoint:

```
/health
```

Returns service availability status.

---

# 6. Failure Modes

### OSRM Service Down

Condition:

Routing service unavailable.

Mitigation:

Retry requests from routing workers.

If failure persists, routing gateway may fallback to approximate distance calculations.

---

### Map Data Outdated

Condition:

Road network changes not reflected in routing results.

Mitigation:

Periodic map data refresh.

---

### Routing Request Timeout

Condition:

OSRM request exceeds timeout threshold.

Mitigation:

Retry request.

Maximum retries:

```
3
```

---

### Memory Exhaustion

Condition:

OSRM instance exceeds memory limits.

Mitigation:

Restart service instance and rebalance traffic across instances.

---

# 7. Performance Budget ⚡

<aside>
📊

**Latency goals:** optimize for predictable p95 under peak route-planning load (matrix calls dominate).

</aside>

OSRM must meet the following performance targets.

| Operation | Target |
| --- | --- |
| Single route calculation | < 50 ms |
| Distance matrix (100 nodes) | < 500 ms |
| Service response latency | < 100 ms |

OSRM instances must support:

```
100+ routing requests per second
```

without degradation.

---

# 8. Security / RLS

OSRM does not store tenant data.

However, routing requests must include:

```
tenant_id
```

when submitted through the Routing Gateway to ensure traceability.

OSRM must only be accessible through internal services.

Direct external access to OSRM endpoints must be blocked.

---

# 9. Observability 🔭

<aside>
📈

**Dashboards (suggested):**

- Requests/sec by endpoint (`/table`, `/route`)
- p50/p95/p99 latency + timeouts
- Memory/RSS per instance
- Cache hit ratio (if used)
</aside>

<aside>
🚨

**Alerting (suggested):**

- Elevated `/table` latency or timeouts
- Instance OOM/restarts
- Error rate spike (5xx)
- Stale map data beyond refresh SLA
</aside>

### Metrics

Expose OSRM metrics:

```
osrm_requests_total
osrm_request_latency
osrm_errors
osrm_memory_usage
```

Metrics labels:

```
endpoint
status_code
```

---

### Logs

OSRM logs must capture:

```
request_path
response_time
error_code
timestamp
```

Logs help diagnose routing performance issues.

---

### Alerts

Alert triggers:

```
high routing latency
OSRM service downtime
memory usage spike
```

Alerts integrate with the platform observability stack.

---

# 10. Changelog

Version 1.0

Initial specification for OSRM routing infrastructure.