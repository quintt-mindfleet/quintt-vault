---
title: Routing Cache Strategy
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-RCACHE-001-Routing-Cache-Strategy-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Routing Cache Strategy

AI summary: The routing cache strategy aims to reuse routing computations to reduce OSRM load and maintain predictable dispatch planning latency. It specifies caching routing results linked to dispatch versions, covering artifacts like route sequence, distance, duration, and geometry. The cache is stored in Postgres for persistence and includes measures for cache hits, misses, and corruption. Key performance indicators focus on improving planning performance with specific latency targets for cache operations. Security measures ensure tenant isolation, and observability features include metrics and alerts for monitoring cache performance.
Changelog: Version 1.0
Initial specification for Routing Cache Strategy.
Component: OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md), Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md), Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md)
Created time: March 5, 2026 6:21 AM
Doc ID: SPEC-RCACHE-001
Last edited time: March 6, 2026 1:18 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🗄️

**Purpose:** Reuse routing computations across planning runs to keep OSRM load low and dispatch planning latency predictable.

**Key constraint:** cache entries are *pinned* to `(dispatch_run_id, dispatch_version)` so approved dispatch artifacts stay deterministic.

</aside>

# 1. Intent 🎯

Define the **routing cache strategy** used to store computed routes for dispatch operations.

The cache ensures:

- routing computations are reused
- OSRM load is reduced
- dispatch planning latency remains predictable

Routing results must be cached in association with **dispatch versions**.

---

# 2. Scope ✅

This specification governs caching of routing results generated during dispatch planning.

Covered artifacts:

| Artifact | Description |
| --- | --- |
| route_sequence | ordered stop list |
| route_distance | total route distance |
| route_duration | estimated travel time |
| route_geometry | route path |

---

### Cache Storage

Cached routing results are stored in:

```
dispatch_route_cache
```

Each cache entry references a dispatch version.

---

# 3. Non Goals 🚫

This specification does not define:

- route optimization algorithms
- OSRM infrastructure deployment
- navigation rendering

Those belong to other routing specifications.

---

# 4. Architecture 🏗️

### Routing Cache Flow

```mermaid
flowchart TB
	DPE["Dispatch Planning Engine"] --> RG["Routing Gateway"]
	RG --> LOOKUP["Cache Lookup\n(dispatch_route_cache)"]
	LOOKUP -->|hit| RETURN["Return cached result"]
	LOOKUP -->|miss| Q["Routing Job Queue"]
	Q --> WP["Worker Pool"]
	WP --> OSRM["OSRM Service"]
	OSRM --> WP
	WP --> WRITE["Cache Write\n(persist + version-pinned)"]
	WRITE --> RETURN
```

---

### Cache Lookup Rule 🔎

```mermaid
sequenceDiagram
	autonumber
	participant RG as Routing Gateway
	participant C as Cache (Postgres)
	participant W as Worker Pool
	participant OSRM as OSRM

	RG->>C: SELECT by (tenant, run, version, route_hash)
	alt cache hit
		C-->>RG: cached route
		RG-->>RG: respond immediately
	else cache miss
		RG->>W: enqueue compute job
		W->>OSRM: /table or /route
		OSRM-->>W: distance/duration/geometry
		W->>C: UPSERT cache entry
		W-->>RG: result pointer
	end
```

Before computing routes:

```
lookup dispatch_route_cache
```

If route exists:

```
return cached route
```

Else:

```
compute route
store result
```

---

### Cache Key Structure 🔑

<aside>
📌

**Invariant:** `dispatch_version` is always part of the key. A new version implies a new cache namespace.

</aside>

Cache entries must use the following key fields.

```
tenant_id
dispatch_run_id
dispatch_version
route_hash
osrm_profile
routing_params_hash
```

---

### Route Hash 🧾

<aside>
🧮

**Goal:** same inputs → same hash → safe reuse.

Prefer canonicalization (sorted stops, rounded coords, stable JSON) before hashing.

</aside>

Route hash derived from:

```
(depot_location)
(ordered list of stop coordinates)
(vehicle / profile)
(routing options: avoid tolls, etc.)
```

This ensures cache validity.

---

### Cache Persistence 🧊

<aside>
🛠️

**Persistence:** store in Postgres so cache survives worker restarts and supports audit/replay.

</aside>

Routing cache must persist beyond worker restarts.

Cache stored in Postgres table.

```mermaid
erDiagram
	DISPATCH_ROUTE_CACHE {
		uuid tenant_id
		uuid dispatch_run_id
		int dispatch_version
		string route_hash
		string osrm_profile
		string routing_params_hash
		jsonb route_sequence
		numeric distance_km
		numeric duration_min
		jsonb route_geometry
		timestamp created_at
		timestamp last_accessed_at
	}
```

---

# 5. Interfaces

### Retrieve Cached Route

```
GET /routing/cache
```

Query parameters:

```
dispatch_run_id
dispatch_version
```

---

### Store Routing Cache

Internal service operation.

Example payload:

```
{
  "dispatch_run_id":"uuid",
  "dispatch_version":1,
  "route_sequence": ["shop1","shop2","shop3"],
  "distance":18.5,
  "duration":52
}
```

---

### Cache Invalidation

Cache invalidation occurs when:

```
dispatch_version changes
```

Old cache entries remain stored for historical audit.

---

# 6. Failure Modes 🧯

### Cache Miss

Condition:

Cache entry not found.

Mitigation:

Compute route using OSRM.

---

### Cache Corruption

Condition:

Cached route invalid.

Mitigation:

Invalidate cache entry and recompute.

---

### Cache Bloat

Condition:

Cache grows excessively.

Mitigation:

Archive older dispatch cache entries.

---

# 7. Performance Budget ⚡

<aside>
📊

**Primary KPI:** cache hit ratio (by tenant / route type).

</aside>

<aside>
🎯

**Target behavior:** higher hit ratio ⇒ fewer OSRM calls ⇒ lower p95 planning latency.

</aside>

Routing cache must improve dispatch planning performance.

| Operation | Target |
| --- | --- |
| Cache lookup | < 10 ms |
| Cache write | < 20 ms |
| Cache retrieval | < 30 ms |

Cache must support:

```
100k+ cached routes
```

without degradation.

---

# 8. Security / RLS 🔐

<aside>
🧿

**Tenant isolation:** enforce RLS on `tenant_id`; route geometry is operational data and must not leak across tenants.

</aside>

Routing cache entries must include tenant context.

Required fields:

```
tenant_id
dispatch_run_id
dispatch_version
```

Row Level Security ensures tenants only access their own routing data.

---

# 9. Observability 🔭

<aside>
📈

**Dashboards (suggested):**

- Hit ratio over time
- Cache lookup p95
- OSRM requests avoided (proxy)
- Top cache keys by volume
</aside>

<aside>
🚨

**Alerts (suggested):**

- hit ratio drop
- cache table bloat growth spike
- write failures / DB errors
- latency regression
</aside>

### Metrics

Expose routing cache metrics:

```
routing_cache_hits
routing_cache_misses
routing_cache_latency
```

---

### Logs

Cache logs must include:

```
dispatch_run_id
dispatch_version
tenant_id
cache_status
timestamp
```

---

### Alerts

Alert triggers:

```
cache_miss_rate_spike
cache_write_failure
```

---

# 10. Changelog

Version 1.0

Initial specification for Routing Cache Strategy.