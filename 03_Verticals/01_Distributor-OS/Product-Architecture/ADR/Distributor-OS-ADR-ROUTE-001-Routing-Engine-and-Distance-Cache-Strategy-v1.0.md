---
title: Routing Engine & Distance Cache Strategy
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-ROUTE-001-Routing-Engine-and-Distance-Cache-Strategy-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Routing Engine & Distance Cache Strategy

ADR ID: ADR-ROUTE-001
AI summary: Adopt cache-first routing: OSRM for baseline + final geometry, pairwise distance cache for optimization, deterministic heuristics (cluster → NN → 2-opt), and prohibit quadratic live matrix calls to control cost and latency.
Components: Routing Gateway & Worker Pool, OSRM Service
Consequences: Positive: predictable routing infra cost; CPU-bound economics; faster repeat dispatch compute via cache hits; deterministic routes; reduced provider dependency and fewer regressions.

Negative: requires cache table/indexing + invalidation discipline; additional storage/maintenance; careful handling of geo changes; heuristic routing may be suboptimal vs full VRP solvers.
Context: Routing cost and compute behavior are a structural risk in MindFleet. Naive distance-matrix strategies can explode to O(n²) cost and make per-dispatch economics non-viable. The architecture explicitly flags Google Distance Matrix–style usage as catastrophic at scale and approves clustering heuristics, OSRM as the primary distance engine, and aggressive distance caching.

The routing remediation spec further requires deterministic route ordering, nearest-neighbor baseline improved with 2-opt, and use of a distance cache rather than repeated OSRM pairwise requests during optimization.
Created time: March 7, 2026 3:26 PM
Date: March 7, 2026
Decision Detail: Use OSRM as the primary routing engine for distance/time and final geometry. Enforce cache-first pairwise distance lookups during optimization. Keep route ordering deterministic: clustering → nearest-neighbor → mandatory 2-opt refinement. Prohibit O(n²) live OSRM calls inside optimization loops; allow limited OSRM calls only for final route geometry.
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 5:22 PM
Related Specs: Routing Optimization Strategy, Routing Cache Strategy, OSRM Routing Infrastructure, Routing Gateway & Worker Pool
Status: Accepted

<aside>
🗺️

**ADR-ROUTE-001 — Routing Engine & Distance Cache Strategy**

- Goal: protect unit economics by avoiding **O(n²)** routing-call explosions
- Principle: **cache-first distances**, deterministic routing heuristics
</aside>

<aside>
🏷️

**Metadata**

- **Status:** Proposed
- **Date:** March 7, 2026 → March 7, 2026
</aside>

<aside>
✅

**Decision (1-liner)**

Use **OSRM** + a **pairwise distance cache**; optimization must be **deterministic** (NN + 2-opt).

</aside>

### Why we need caching (cost shape)

```mermaid
graph TD
	N["Stops = n"] --> P["Pairwise distances = n*(n-1)/2"]
	P -->|"Live provider calls"| Cost["Cost scales ~ O(n²)\n(unbounded vendor cost + latency)"]
	P -->|"Cached distances"| Stable["CPU-bound + predictable\n(reuse across runs)"]
```

### Routing compute flow (deterministic)

```mermaid
graph LR
	A["Inputs (shops, staff, geos)"] --> C["Cluster stops"]
	C --> NN["Nearest-neighbor ordering"]
	NN --> Opt["2-opt refinement (required)"]
	Opt --> Cache["Distance cache lookups (pairwise)"]
	Cache -->|"miss"| OSRM["OSRM (limited calls)"]
	OSRM --> Cache
	Opt --> Geo["Final route geometry (OSRM)"]
	Geo --> Out["Version-bound route artifact"]
```

## Context

Routing cost and compute behavior are a structural risk in MindFleet. Naive distance-matrix strategies can explode to O(n²) cost and make per-dispatch economics non-viable. The architecture documents explicitly identify Google Distance Matrix–style usage as catastrophic at scale and approve an architecture using clustering heuristics, OSRM as the primary distance engine, and aggressive distance caching. 
MindFleet Distributor OS - Phas…

The routing remediation spec also establishes that route ordering must be deterministic, improved with 2-opt over nearest-neighbor, and must use a distance cache rather than repeated OSRM pairwise requests during optimization. 
MindFleet Routing

Without freezing this decision, the system risks:

- unpredictable map/routing infra cost
- degraded dispatch compute time at tenant scale
- routing regressions from ad hoc provider changes
- repeated pairwise distance recomputation
- loss of determinism across route generation

## Decision

MindFleet will adopt a **cache-first routing strategy** with **OSRM as the primary distance engine** and **pairwise distance caching as a required optimization layer**.

### Decision Details

1. **OSRM is the primary routing engine**
    - used for route geometry generation
    - used for travel distance/time computation
    - used as the baseline internal routing service
2. **Distance caching is mandatory**
    - pairwise shop distances must be cached
    - cache entries are refreshed when geo inputs materially change
    - routing optimization must prefer cached distances over live external calls
3. **Route optimization uses deterministic heuristics**
    - clustering first
    - nearest-neighbor baseline ordering
    - 2-opt refinement required for stop-sequence improvement
    - no probabilistic routing inside compute loop
4. **Full live pairwise OSRM calls during optimization are prohibited**
    - worker compute may call OSRM for final route geometry generation
    - optimization loops must not depend on repeated live provider calls
5. **Caching is part of cost defense, not an optional performance enhancement**
    - routing economics must remain CPU-bound and predictable
    - external API cost must not scale quadratically with stop count
6. **Route outputs are version-bound artifacts**
    - generated route geometry belongs to a specific dispatch version and staff assignment
    - route cache invalidation occurs when dispatch version changes

## Alternatives Considered

### 1. Live provider calls for all pairwise routing decisions

Rejected.

This creates cost explosion, provider dependency, and unstable compute times.

### 2. Google-first routing architecture

Rejected.

This weakens gross-margin protection and makes routing economics vendor-cost bound.

### 3. Pure straight-line / haversine routing without route engine

Rejected.

This may be cheap, but it reduces practical route quality and weakens last-mile utility.

### 4. Complex VRP solver with live road-network matrices for every dispatch

Rejected for Phase 1.

It increases computational complexity and cost before operational density is proven.

## Consequences

### Positive

- Predictable routing cost structure
- Better gross-margin protection
- Faster repeat dispatch computation
- Deterministic route generation
- Cleaner separation between optimization logic and map provider dependency

### Negative

- Cache invalidation discipline is required
- Extra storage and maintenance for pairwise distance cache
- Geo changes must be tracked carefully
- Route quality is bounded by heuristic strategy rather than full exact optimization

### Follow-on Requirements

- Distance cache table and indexing strategy
- Cache TTL and invalidation policy
- Routing worker observability
- Route quality metrics
- Runbook for cache corruption / stale-distance anomalies