---
title: Routing Optimization Strategy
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-ROUTE-001-Routing-Optimization-Strategy-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Routing Optimization Strategy

AI summary: The specification outlines a deterministic, scalable routing strategy for dispatch planning, focusing on minimizing travel distance, reducing delivery time, and maintaining operational reliability. It includes shop sequencing, geographic clustering, distance calculation, and route refinement, while avoiding complex optimizations like the Traveling Salesman Problem. The architecture features a routing pipeline integrating the Routing Gateway and OSRM for efficient distance calculations, with performance targets set for various routing tasks. Security measures ensure tenant-scoped routing computations, and observability metrics and logs are established for monitoring performance.
Changelog: Version 1.0
• Initial specification for routing optimization strategy within the Dispatch Planning Engine.
Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md), Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md)
Created time: March 5, 2026 4:45 AM
Doc ID: SPEC-ROUTE-001
Last edited time: March 6, 2026 1:18 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🧭

**Purpose**

This spec defines a **deterministic, scalable routing strategy** for dispatch planning that is fast, reliable, and operationally predictable.

</aside>

---

# 🧠 1. Intent

Define the routing optimization strategy used by the **Dispatch Planning Engine** to determine the most efficient order of shop visits for delivery routes.

The routing system must:

- ✅ minimize travel distance
- ⏱️ reduce delivery time
- 🛡️ maintain operational reliability
- 📈 scale to large dispatch sets (hundreds to thousands of stops)

The strategy prioritizes **predictable deterministic routing performance** rather than computationally expensive optimal solutions.

The routing architecture must balance:

- ⚙️ algorithmic efficiency
- 💸 infrastructure cost
- 🎯 operational accuracy

---

# 🎯 2. Scope

This specification defines the routing strategy used during dispatch planning.

**Included**

### 🗺️ Shop Sequencing

Determine an efficient visit order for shops within a route.

### 🧩 Geographic Clustering

Group shops geographically before routing to reduce computational complexity.

### 🛣️ Distance Calculation

Compute realistic travel distances using road-network data.

### 🔁 Route Refinement

Improve an initial route ordering using lightweight local optimization.

### 🔌 Routing Service Integration

Utilize the **Routing Gateway** and **OSRM** for distance matrix and route calculations.

---

# 🚫 3. Non Goals

This routing strategy does not attempt to solve the **global Traveling Salesman Problem** optimally.

Out of scope:

- exhaustive route optimization
- heavy VRP solvers
- stochastic AI-based routing
- real-time dynamic traffic optimization

The system prioritizes **fast, deterministic heuristics** suitable for operational dispatch planning.

---

# 🏗️ 4. Architecture

### 🧬 Routing Pipeline (High level)

```mermaid
graph TD
	A["Shop Selection"] --> B["Geographic Clustering"]
	B --> C["Distance Matrix Generation (OSRM Table API)"]
	C --> D["Initial Route Construction (Nearest Neighbor)"]
	D --> E["Route Refinement (2-opt)"]
	E --> F["Final Route Sequence"]
```

<aside>
📌

**Why this pipeline?**

- Clustering reduces problem size.
- Nearest Neighbor gives a fast baseline.
- 2-opt improves quality with bounded compute.
</aside>

---

### 🧩 Geographic Clustering

Clustering reduces the size of routing problems.

Example approaches:

- 🟦 Spatial grid partitioning (deterministic, cheap)
- 🎯 k-means (good compactness, but can vary unless seeded)

Example sizing:

| Input Shops | Clusters | Avg shops/cluster |
| --- | --- | --- |
| 500 | 8 | ~62 |

Each cluster becomes a candidate route region.

---

### 🛣️ Distance Matrix Generation

Distances between shops must be computed using the road network.

Distance data is retrieved via:

- **OSRM Table API** (`/table`)

Output schema (conceptual):

| Field | Description |  |  |
| --- | --- | --- | --- |
| distance_km[i][j] | Road distance from i → j |  |  |
| duration_min[i][j] | Estimated drive time from i → j |  |  |

Distance matrix generation occurs through the **Routing Gateway**.

---

### 🧱 Initial Route Construction (Nearest Neighbor)

The route is initially constructed using the **Nearest Neighbor heuristic**.

Procedure:

1. Select starting location (depot).
2. Visit nearest unvisited shop.
3. Repeat until all shops are visited.

Example:

```
Depot → Shop A → Shop C → Shop B → Shop D
```

This method produces a fast initial route suitable for large N.

---

### 🔁 Route Refinement (2-opt)

The initial route may be improved using **2-opt optimization**.

2-opt improves route quality by reversing route segments to reduce total travel distance.

Example improvement:

```
Before:
Depot → A → C → B → D

After:
Depot → A → B → C → D
```

---

### 🔌 Routing Gateway Integration

Routing calculations are delegated to the **Routing Gateway**.

```mermaid
sequenceDiagram
	autonumber
	participant DPE as Dispatch Planning Engine
	participant RGW as Routing Gateway
	participant WP as Worker Pool
	participant OSRM as OSRM Service

	DPE->>RGW: RoutePlanRequest(tenant_id, depot, shops)
	RGW->>WP: Enqueue routing job
	WP->>OSRM: /table (distance matrix)
	OSRM-->>WP: distances + durations
	WP-->>RGW: route_sequence + totals
	RGW-->>DPE: RoutePlanResponse
```

The gateway manages routing workloads and isolates the dispatch engine from heavy computation.

---

# 🔄 5. Interfaces

### 📤 Routing Request

Internal service request from Dispatch Engine to Routing Gateway.

```
{
  "tenant_id":"uuid",
  "shops": [
    { "id":"shop1", "lat":12.9716, "lon":77.5946 },
    { "id":"shop2", "lat":12.9721, "lon":77.6012 }
  ],
  "depot": { "lat":12.9600, "lon":77.5800 }
}
```

---

### 📥 Routing Response

```
{
  "route_sequence": [
    "shop1",
    "shop2"
  ],
  "distance_total":12.5,
  "duration_total":38
}
```

Units:

- distance: kilometers
- duration: minutes

---

### 🧾 Distance Matrix Request (OSRM)

The Routing Gateway queries OSRM using:

```
/table
```

Example:

```
GET /table/v1/driving/{coordinates}
```

---

# ⚠️ 6. Failure Modes

### 🚨 OSRM Service Unavailable

Condition:

OSRM instance unavailable.

Mitigation:

Fallback to straight-line distance approximation.

Impact:

Routing accuracy reduced but dispatch generation continues.

---

### ⏳ Distance Matrix Timeout

Condition:

Distance matrix request exceeds timeout.

Mitigation:

Retry request.

Maximum retries:

```
3
```

---

### 💥 Routing Worker Failure

Condition:

Worker crashes during computation.

Mitigation:

Job retried by worker queue.

---

### ⚖️ Cluster Imbalance

Condition:

Clustering produces uneven route sizes.

Mitigation:

Dispatch engine redistributes shops between clusters.

---

# 📊 7. Performance Budget

Routing must remain efficient under large workloads.

| Metric | Target | Notes |
| --- | --- | --- |
| Distance matrix generation | &lt; 2 seconds | Dominated by OSRM table latency |
| Initial route construction | &lt; 1 second | Nearest Neighbor baseline |
| 2-opt refinement | &lt; 2 seconds | Bound iterations for deterministic runtime |
| Total routing time | &lt; 5 seconds | Per large dispatch batch/cluster group |

Routing must support:

```
1000+ shops
```

within acceptable dispatch generation time.

---

# 🔐 8. Security / RLS

Routing requests must include:

```
tenant_id
```

This ensures routing computations remain tenant-scoped.

Rules:

- Routing services must never mix data across tenants.
- Access to routing endpoints is restricted to internal services.
- External clients cannot access routing APIs directly.

---

# 🔭 9. Observability

### 📈 Metrics

Expose routing metrics:

```
routing_requests_total
routing_duration
distance_matrix_latency
route_refinement_iterations
```

Recommended labels:

```
tenant_id
cluster_size
routing_status
```

---

### 🪵 Logs

Routing logs must capture:

```
tenant_id
routing_job_id
cluster_size
duration_ms
status
```

---

### 🚨 Alerts

Alert triggers:

```
routing_failure_rate
distance_matrix_timeout
routing_worker_crash
```

Alerts integrate with the platform observability stack.

---

# 🧾 10. Changelog

**Version 1.0**

- Initial specification for routing optimization strategy within the Dispatch Planning Engine.