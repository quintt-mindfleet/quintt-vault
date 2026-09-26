---
title: Dispatch Planning Engine Build Plan (Enhanced Scope)
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-26
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[Distributor-OS-Programme-Charter-v1.0]]"
  - "[[Distributor-OS-Component-P1-DPE-001-Dispatch-Planning-Engine-v1.0]]"
  - "[[Distributor-OS-Spec-SPEC-DPE-001-Dispatch-Planning-Engine-v1.0]]"
  - "[[Distributor-OS-Spec-SPEC-RGW-001-Routing-Gateway-and-Worker-Pool-v1.0]]"
  - "[[Distributor-OS-Table-vehicles-v1.0]]"
  - "[[Distributor-OS-Table-warehouses-v1.0]]"
vault_path: 07_Operations/Vertical-Operations/Distributor-OS/Distributor-OS-Dispatch-Planning-Engine-Build-Plan-v1.0.md
tags: [distributor-os, pmo, dispatch-planning-engine, build-plan, engineering, living]
---

# Dispatch Planning Engine Build Plan (Enhanced Scope)

> **Strategic framing (Founder-confirmed 2026-09-25):** this component is
> being built as its full enhanced version from the start, not a basic/MVP
> pass with enhancements deferred indefinitely. There is no demo deadline
> driving urgency — the explicit priority is demonstrating engineering
> capability and product differentiation, not fastest-time-to-basic-
> working-version. This is a deliberate trade: longer time to a first
> working demo, in exchange for a materially stronger product when it
> arrives. See D100 in [[Distributor-OS-Programme-Charter-v1.0]].
>
> **Scale honesty:** this is a genuinely multi-session, partly
> infrastructure-heavy build (a real routing service, an async worker
> pool, a demand-forecasting model) — not a short list of code packets.
> Treat each phase below as its own multi-packet effort with its own
> deployment- and behavior-testing discipline, matching every RPC built
> in this vertical so far.

## Status summary (update this line each session that touches this plan)

**Current phase: 1, COMPLETE.** All 9 functions built and tested: dpe_select_eligible_shops, dpe_build_demand_dr, dpe_cluster_shops_grid, dpe_order_stops_nn, dpe_assign_clusters_to_staff, dpe_allocate_inventory_fifo (corrected D114), dpe_compute_inputs_hash, dpe_score_plan_quality, dpe_score_sla_risk. Staff assignment (D115/D116) was not itemized separately in this table's original 8-item Phase 1 list -- added mid-phase when its absence was discovered. Everything is preview-only; nothing persists a dispatch_run yet. Next: the persist/orchestration RPC (component step 11) or Phase 2 routing infrastructure -- a strategic choice, not yet made. Prerequisites — see [[Distributor-OS-Table-vehicles-v1.0]]
and [[Distributor-OS-Table-warehouses-v1.0]], live in core-api as of
commits `69b68e4` and `70cc851`.

## Scope: 11 items across 6 phases

### Phase 0 — Schema foundation
Pure schema additions, no algorithmic code. Same shape/discipline as the
vehicles/warehouses additions already done.

| Item | What | Status |
|---|---|---|
| Warehouse↔inventory link | `inventory_batches.warehouse_id` (nullable FK to `warehouses.id`) — enables warehouse-as-route-origin later | Implemented (D104, commits `46d3f93`/`7129cef`) |
| Shop priority tiers | `shops.priority_tier` (smallint, not null, default 1, 1=highest — built as a numeric ordinal, not the enum originally proposed here) | Implemented (D101, commits `7fd7e71`/`e47c8ba`) — see §Open Decisions for how the final mechanism diverged from this table's original default |
| Staff capacity ceiling | `staff_profiles.max_shops_per_route` (nullable int), independent of `vehicles.max_shops_per_route` | Implemented (D103, commits `e79d8c6`/`6128f21`) |

### Phase 1 — Skeleton engine v1
Proves the full pipeline end-to-end against already-tested schema
(`dispatch_runs`, `dispatch_assignments`, `dispatch_stops`,
`dispatch_line_items`, `inventory_batches`/`inventory_ledger`). Uses
placeholder algorithms deliberately — grid clustering and nearest-
neighbor ordering are stand-ins, replaced in Phase 3.

| Item | What |
|---|---|
| Eligibility + cadence filter | Which shops are serviced this cycle |
| Demand: DR | Explicit SKU quantities, no forecasting |
| Geographic clustering (placeholder) | Grid partitioning — deterministic, no library dependency |
| Route ordering (placeholder) | Nearest-neighbor heuristic |
| FIFO inventory allocation | Using existing `inventory_batches`/`inventory_ledger` |
| `inputs_hash` + plan caching | Skip recompute when inputs are unchanged since the last run — free performance, required for determinism anyway |
| Confidence + data-quality scoring | `dispatch_confidence_score`, data-quality flag (e.g. % of shops with imprecise geo) — named explicitly in `P1-DPE-001`'s governance checklist, not previously built |
| `sla_risk_score` population | `dispatch_assignments.sla_risk_score` already exists in the live schema (added 2C5) and has never been populated by anything — cheap win, gives the future Dispatch Monitor UX a real value instead of permanent null |
| Sync execution | No async queue yet — matches canon's own "sync for small loads" allowance |

### Phase 2 — Routing infrastructure
Standalone infra deliverable. Nothing in Phase 3 can start meaningfully
before this exists.

| Item | What |
|---|---|
| OSRM service | Stand up the actual routing engine — currently not running anywhere in this stack |
| Routing Gateway & Worker Pool | Per `SPEC-RGW-001` — async, horizontally-scalable, isolated from core API. `mindfleet-routing` repo exists but is unwired. |
| Async job queue | pg-boss, per D41 (flagged unbuilt since the very first tracked session) |

### Phase 3 — Algorithmic upgrade
Depends on Phase 2 — optimizing against real distances, not straight-line
estimates.

| Item | What |
|---|---|
| Geographic clustering (real) | k-means or H3, replacing Phase 1's grid placeholder |
| Route ordering refinement | 2-opt improvement on top of nearest-neighbor |
| Warehouse-as-route-origin (usage) | Actual routing calls originate from a tenant's warehouse location, using the Phase 0 schema link |

### Phase 4 — Demand forecasting (IR)
**Not blocked by Phase 2/3** — can start any time after Phase 1's skeleton
exists. Scoping correction from the original assessment: IR does NOT
need a new data model. `invoices`/`invoice_lines` already record
historical qty per shop per SKU (built and tested this session) — a
rolling average over realized invoiced quantity is a legitimate demand
proxy, not a perfect one (stockouts suppress it, a known and accepted
v1 limitation).

| Item | What |
|---|---|
| Rolling-average query | Over `invoice_lines` history, windowed by shop + SKU |
| Cold-start fallback | New tenants with no invoice history yet — per canon, fall back to cluster average or DR-only |

## Open decisions (blocking parts of Phase 0/1 until answered)

Both have a proposed default below — proceed with the default if not
overridden, but these are genuine design calls, not silently assumed.

1. **RESOLVED 2026-09-26, as D101 — diverges from this section's original
   proposed default.** This section proposed *soft preference only*
   (priority affects inclusion under capacity pressure but never overrides
   a hard capacity constraint). What was actually Founder-confirmed and
   built is broader: `priority_tier` drives **all three** of assignment
   ordering, drop-order under overcapacity, AND `sla_risk_score` scoring
   input — not merged into a single "soft preference" mechanism. Drop-order
   specifically means a higher-tier shop is preferentially *retained* over
   a lower-tier one when a route is overcapacity, which is a stronger
   guarantee than this section's original "soft preference" framing
   implied. Recorded here rather than silently overwritten, since the
   built behavior is not identical to what was proposed. See D101 in
   [[Distributor-OS-Programme-Charter-v1.0]].
2. **RESOLVED 2026-09-26, as D103 — matches this section's proposed
   default exactly.** `MIN(staff_profiles.max_shops_per_route,
   vehicles.max_shops_per_route)`, applied at the Stage 4 (Staff
   Assignment) step, both nullable fields treated as non-overriding when
   null. See D103 in [[Distributor-OS-Programme-Charter-v1.0]].

## What this plan deliberately does NOT cover

- AI-based demand modeling or dispatch decision-making — explicitly a
  non-goal per `SPEC-DPE-001` §3.
- Real-time rerouting / navigation loop — staff execution's job
  (`update_dispatch_stop_status()`, already built), not the Planning
  Engine's.
- Multi-warehouse inventory *sourcing logic* (which warehouse fulfills
  which allocation when more than one exists) — Phase 0 only adds the
  schema *link*; sourcing logic is a further decision if/when a tenant
  actually has more than one warehouse.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-09-26 | Phase 0 fully implemented (D101, D103, D104). Corrected status line and Phase 0 table from stale "not started"/"blocked" to Implemented. Resolved both Open Decisions -- decision 1 (priority tiers) noted as diverging from this doc's own proposed "soft preference" default; decision 2 (capacity MIN()) matches as proposed. Phase 1 started: `dpe_select_eligible_shops()` (Eligibility + cadence filter, D106) live as of commit `271be75`. | ctopod (Engineering) |
| v1.0.2 | 2026-09-26 | PHASE 1 COMPLETE. All 9 functions built: Shop Selection (D106), Build Demand DR (D108), Grid Clustering (D109), Route Ordering NN (D110), FIFO/FEFO Allocation (D111, corrected D114), Staff Assignment + Capacity Constraints (D115, corrected D116 -- an item added mid-phase, not in this table's original 8-item list), inputs_hash (D112), Confidence/Data-Quality Scoring (D113), sla_risk_score (D118). All preview-only per canon's persist-atomically step; no mutation until the future orchestration RPC exists. | ctopod (Engineering) |
| v1.0 | 2026-09-25 | Initial creation. Consolidates the 6 enhanced-scope items the Founder confirmed (IR demand, real clustering, 2-opt, async queue, real OSRM, warehouse-as-route-origin) plus 5 engineering-proposed strengthening items (sla_risk_score, inputs_hash caching, confidence/data-quality scoring, shop priority tiers, staff capacity ceiling) into 6 phases. Records the strategic decision to build enhanced-not-MVP from the start, and the scoping correction that IR demand forecasting has a real existing data source (invoice_lines history), not a hard blocker as originally assessed. | ctopod (Engineering) |