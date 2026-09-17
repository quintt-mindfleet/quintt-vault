---
title: Routing Cache Miss Storm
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-ROUTE-CACHE-MISS-001-Routing-Cache-Miss-Storm-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Routing Cache Miss Storm

Component: OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md), Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md), Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md)
Created time: March 6, 2026 1:05 AM
Detection: Signals: dispatch_route_cache_hit_rate < threshold; OSRM request spike; routing worker queue depth rising; increased route recomputation latency; sudden change in cache key inputs (dispatch_version/staff_id/osrm_profile); elevated cache invalidation events.
Escalation: L1 Backend On-Call
L2 Platform Architect
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-ROUTE-CACHE-MISS-001
Severity: SEV2
Steps: 1) Confirm impact scope: which tenants/dispatch_runs, routing gateway vs OSRM.
2) Check cache hit rate (dispatch_route_cache_hit_rate) and OSRM request volume.
3) Inspect cache key logic and recent code/config changes (inputs included in hash).
4) Identify invalidation cause: dispatch_version churn, staff_id mapping changes, osrm_profile changes, geometry format changes, hash salt change.
5) Verify dispatch_route_cache uniqueness key: (tenant_id, dispatch_run_id, dispatch_version, staff_id).
6) Regenerate cache entries for active dispatch_runs (service role job inserts new cache rows).
7) Temporarily throttle recomputation: rate limit route jobs, add backpressure, prioritize active in-progress routes.
8) Stabilize OSRM load: reduce concurrency, apply circuit breaker, validate OSRM health.
9) Verify staff clients pin to latest dispatch_version and stop “jump back”.
10) Verify hit rate recovers and OSRM volume returns to baseline.
11) Record root cause + corrective action; add alerts for early key mismatch and worker backlog.
Trigger: Metric alert

## 🚨 Trigger

High rate of route recomputation due to cache misses.

## 🔍 Detection

Indicators:

```
dispatch_route_cache_hit_rate < threshold
```

OSRM request spike.

## 🛠️ Resolution Steps

```mermaid
flowchart TD
	A["Route request"] --> B{"Cache hit?"}
	B -->|Yes| C["Return cached geometry"]
	B -->|No| D["Compute via OSRM"]
	D --> E["Insert dispatch_route_cache"]
	E --> F["Future hits"]
	G["Miss storm"] --> H["OSRM spike + queue backlog"]
	H --> I["Fix key / invalidation"]
	H --> J["Regenerate cache"]
	H --> K["Throttle recomputation"]
	K --> L["OSRM volume stabilizes"]
	L --> M["Hit rate recovers"]
```

<aside>
📌

Fastest verification: after mitigation, confirm new inserts into `dispatch_route_cache` and hit rate trend upward while OSRM volume trends down.

</aside>

1. Inspect route cache key logic.
2. Identify cause of invalidation.
3. Regenerate cache entries.
4. Temporarily throttle route recomputation.

## 📣 Escalation

Level 1 — Backend On-Call

Level 2 — Platform Architect

## ✅ Recovery Verification

<aside>
✅

Success criteria: cache hit rate stabilizes above threshold and OSRM request volume returns to baseline.

</aside>

1. Cache hit rate stabilizes.
2. OSRM request volume returns to baseline.

**Component:** Routing Cache Strategy

**Severity:** SEV2