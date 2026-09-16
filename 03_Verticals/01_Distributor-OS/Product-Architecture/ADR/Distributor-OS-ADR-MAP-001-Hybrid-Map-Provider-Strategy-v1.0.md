---
title: Hybrid Map Provider Strategy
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-MAP-001-Hybrid-Map-Provider-Strategy-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Hybrid Map Provider Strategy

ADR ID: ADR-MAP-001
AI summary: Hybrid mapping: OSRM/OSM for all core routing + distance compute; premium maps only for bounded UX (tiles, “Open in Google Maps” handoff, rare geocode fallback) with strict governance and telemetry to prevent cost creep.
Components: Frontend API Integration Layer, OSRM Service, Staff Execution Mobile
Consequences: Positive: margin protection by avoiding distance-matrix cost blowups; clear provider responsibility boundaries; reduced provider sprawl; flexibility for best-in-class navigation UX via handoff.

Negative: increased integration/abstraction complexity; requires telemetry + thresholds for premium usage/fallback; occasional translation between provider formats; runbooks needed for OSRM degradation and premium-cost spikes.
Context: MindFleet’s economics cannot support indiscriminate use of premium map APIs for routing computation. Architecture explicitly flags Google Distance Matrix–style usage as a cost-explosion risk and approves OSRM/OpenStreetMap as the primary distance/routing engine.

Premium providers (e.g., Google Maps) may be used only for bounded, user-facing needs such as map tiles, “Open in Google Maps” navigation handoff, and rare fallback geocoding.

Routing remediation guidance recommends reducing staff turn-by-turn complexity by handing off current-stop navigation to Google Maps rather than implementing a full server-driven navigation loop.
Created time: March 7, 2026 3:39 PM
Date: March 7, 2026
Decision Detail: Adopt a hybrid map provider strategy: OSRM/OpenStreetMap for core routing, distance/time computation, route ordering support, and route geometry generation for dispatch compute. Use Google Maps (or equivalent premium providers) only for constrained UX roles (navigation handoff, selected tiles, selective geocode fallback) under centralized governance.

Enforce strict separation between routing engine provider and navigation/visualization provider. Prohibit premium API usage inside dispatch optimization loops. Make any premium-provider fallback intentional, measurable, and observable; abnormal fallback rates are treated as incidents/cost risks.
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 5:42 PM
Related Specs: OSRM Routing Infrastructure, Staff Execution Mobile UX, Routing Optimization Strategy
Status: Accepted

<aside>
🗺️

**ADR-MAP-001 — Hybrid Map Provider Strategy**

- Goal: prevent **map-cost creep** while keeping **good navigation UX**
- Principle: OSRM/OSM for compute; premium maps only for bounded UX
</aside>

<aside>
🏷️

**Metadata**

- **Status:** Proposed
- **Date:** March 7, 2026 → March 7, 2026
</aside>

<aside>
🎯

**Decision (1-liner)**

Use **OSRM/OpenStreetMap** for routing + distances; allow **Google Maps** only for **navigation handoff/tiles/rare geocode fallback**.

</aside>

### Provider separation (compute vs UX)

```mermaid
graph LR
	Compute["Core compute\n(routing + distances)"] --> OSRM["OSRM / OpenStreetMap"]
	UX["User-facing map UX\n(tiles + navigation)"] --> GMaps["Google Maps (premium)\n(or equivalent)"]
	Compute -. "must stay off premium APIs" .- GMaps
```

### Approved usage boundaries

```mermaid
graph TD
	Allowed["Allowed premium usage (bounded)"] --> Handoff["Open in Google Maps\n(current-stop navigation)"]
	Allowed --> Tiles["Selected map tiles\n(if required)"]
	Allowed --> GeoFallback["Rare geocode fallback\n(policy-gated)"]
	Forbidden["Forbidden premium usage"] --> Matrix["Distance-matrix / pairwise distances\ninside optimization loops"]
	Forbidden --> Bulk["Unbounded per-stop provider calls\n(O(n²) risk)"]
```

### Observability + cost defense

```mermaid
graph LR
	Telemetry["Map usage telemetry"] --> Metrics["Metrics: premium calls, fallback rate, cost/dispatch"]
	Metrics --> Alerts["Alerts: spike / anomaly"]
	Alerts --> Actions["Actions: throttle, disable fallback, investigate geodata/OSRM"]
```

## Context

MindFleet’s economics cannot support indiscriminate use of premium map APIs for routing computation. The architecture documents explicitly identify Google distance-matrix style usage as a cost-explosion risk and approve OSRM/OpenStreetMap as the primary distance engine, with Google used only for map tiles, navigation handoff, or rare fallback geocode paths. 
MindFleet Distributor OS - Phas…

The routing remediation spec also recommends that staff turn-by-turn complexity be reduced by using “Open in Google Maps” handoff for current-stop navigation rather than attempting to run a full server-driven navigation loop. 
MindFleet Routing

Without freezing this architecture, the system risks:

- hidden map-cost creep
- provider sprawl by feature teams
- confusion between routing engine and navigation UX provider
- erosion of gross margin from convenience-driven API choices

## Decision

MindFleet will adopt a **hybrid map provider strategy**:

- **OSRM/OpenStreetMap** for core routing and distance computation
- **Google Maps or equivalent premium provider** only for constrained user-facing functions such as navigation handoff, selected tiles, or rare fallback geocoding

### Decision Details

1. **Routing compute and dispatch optimization must not depend on premium map APIs**
    - route ordering
    - pairwise distances
    - route geometry generation
        
        remain on OSRM/OpenStreetMap-based infrastructure
        
2. **Premium map providers are permitted only for bounded UX roles**
    - turn-by-turn handoff
    - map tile rendering if required
    - selective geocode fallback
    - other explicitly approved narrow use-cases
3. **Map provider role separation is mandatory**
    - routing engine provider
    - map visualization/navigation provider
        
        are distinct concerns and must not be collapsed into one cost model by default
        
4. **Fallback usage must be intentional and observable**
    - premium-provider fallback must be measurable
    - abnormal fallback rates indicate routing or geodata issues
5. **No uncontrolled direct provider adoption by module owners**
    - map provider usage must follow centralized architectural policy
    - cost-sensitive choices are governance decisions, not UI convenience decisions

## Alternatives Considered

### 1. Google-first unified mapping and routing stack

Rejected.

Operationally simple, but economically dangerous at scale.

### 2. OSRM-only for all use cases including navigation UX

Rejected.

Too restrictive for user experience and geocoding edge cases.

### 3. Feature-team autonomy on map provider choice

Rejected.

This would create uncontrolled cost drift and inconsistent behavior.

## Consequences

### Positive

- Better margin protection
- Clearer provider responsibility boundaries
- Reduced risk of API-cost explosion
- Flexibility for user-facing navigation where it matters

### Negative

- More integration complexity than a single-provider stack
- Need for monitoring fallback and premium-provider usage
- Some UX features may require translation across provider formats

### Follow-on Requirements

- map usage telemetry
- fallback thresholds
- geocoding policy
- provider abstraction boundaries
- runbook for OSRM degradation and premium-provider cost spike