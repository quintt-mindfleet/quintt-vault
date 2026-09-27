---
title: Distributor OS Programme Charter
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
  - "[[Distributor-OS-Master-KB-v1.0]]"
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-ADR-DISPATCH-001-Dispatch-Lifecycle-Governance-Versioning-Lock-Gate-Optimistic-Concurrency-v1.0]]"
  - "[[Distributor-OS-ADR-EXEC-001-Staff-Execution-Correctness-Version-Pinned-Writes-Self-Access-Artifact-Integrity-v1.0]]"
  - "[[Distributor-OS-ADR-IDENTITY-RLS-001-Tenant-Isolation-and-Application-Identity-Mapping-v1.0]]"
  - "[[Distributor-OS-Programme-State-March-2026-v1.0]]"
  - "[[Distributor-OS-Release-Roadmap-Registry-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
vault_path: 07_Operations/Vertical-Operations/Distributor-OS/Distributor-OS-Programme-Charter-v1.0.md
tags: [distributor-os, pmo, programme-charter, execution-tracker, engineering, living]
---

# Distributor OS Programme Charter

> **This is the first PMO/execution tracker Distributor OS has had.** Two
> prior documents exist and are both explicitly non-authoritative for
> current state: [[Distributor-OS-Programme-State-March-2026-v1.0]] is
> archived (a pre-vault-era, 15-March-2026 snapshot referencing a repo
> structure — `mindfleet-frontend`/`mindfleet-api`/`mindfleet-platform`/
> `mindfleet-staff`/`mindfleet-qa`/`mindfleet-ai` — that no longer matches
> reality), and [[Distributor-OS-Release-Roadmap-Registry-v1.0]] is
> self-labeled "not a current build-state assertion" (Q1/Q2 2026 dated
> targets, migrated for completeness only). This Charter is the actual
> operating log going forward — update it, not those two.

## 1. Repository reality (corrected from the archived snapshot)

The archived March-2026 doc lists a repo structure that doesn't match what
exists. The actual 5 repos, all under `origin github.com/quintt-mindfleet/*`,
branch `build/local`:

| Repo | Role |
|---|---|
| `mindfleet-console` | Admin/manager web console (frontend) |
| `mindfleet-core-api` | Backend API + Supabase schema/migrations/RPCs |
| `mindfleet-routing` | Routing/OSRM integration service |
| `mindfleet-infra` | Infra config, Docker, CI (has an unmerged `feature/infra-base-setup` branch with docker-compose + Grafana dashboards, not yet ported) |
| `mindfleet-staff-app` | Staff mobile execution app |

`mindfleet-dairy` (referenced nowhere current) was for a different, disengaged customer (MYLK Factory) and is irrelevant to Distributor OS.

Development is local-only until demo-ready (no cloud deployment yet); no active tenant as of this Charter's creation (MYLK Factory disengaged; Aavin pilot conversation in progress, unconfirmed).

## 2. Current build state (as of 2026-09-25)

### 2.1 Schema — D82, complete

All 20 canonical tables from [[Distributor-OS-Data-Model-and-RLS-v1.0]] are live, RLS-enabled, and replay-verified against an isolated local Supabase stack (`mindfleet-core-api`, `HEAD` at time of writing: `7c27eca`, 20 migration files). 57 RLS policies, 6 RLS helper functions (`my_tenants`, `my_role`, `is_admin`, `is_admin_or_manager`, `is_staff`, `current_staff_id`). The prior drifted 34-migration set (7/20 tables matching canon, 9 missing, 4 renamed, 11+ non-canonical) was archived under `mindfleet-core-api/supabase/migrations_archive/`, not deleted.

### 2.2 RPC / write-path tier — 8 functions, all deployment- and behavior-tested

| Domain | Function | Status |
|---|---|---|
| Dispatch lifecycle | `approve_dispatch_run` | ✅ Tested (9/9 assertions) |
| Dispatch lifecycle | `override_dispatch_run` | ✅ Tested (9/9 assertions) |
| Dispatch lifecycle | `update_dispatch_stop_status` | ✅ Tested (14/14 assertions; one real bug found and fixed — SET-clause column ambiguity from `RETURNS TABLE` OUT-param collision) |
| Dispatch lifecycle | `start_dispatch_run` | ✅ Tested (16/16 assertions, shared suite with `complete`) |
| Dispatch lifecycle | `complete_dispatch_run` | ✅ Tested (16/16 assertions, shared suite with `start`) |
| Payments | `record_payment` | ✅ Tested (12/12 assertions) |
| Payments | `correct_payment` | ✅ Tested (10/10 assertions) |
| Invoicing | `issue_invoice` | ✅ Tested (14/14 assertions + a live smoke test as a hard deployment gate, given its complexity) |

Every function follows a consistent pattern: `SECURITY DEFINER`, tenant-safe-404 collapse (not-found / wrong-tenant / wrong-role all produce one identical error, never distinguishable), optimistic concurrency via `expected_version` where applicable, idempotency where meaningful, guaranteed `event_journal` emission on every state change, `EXECUTE` granted to `authenticated` only.

### 2.3 What is NOT built yet

- **Dispatch Planning Engine** (plan generation itself). Scoped in full as of 2026-09-25 — see [[Distributor-OS-Dispatch-Planning-Engine-Build-Plan-v1.0]] (D100). Still 0% built; nothing generates a dispatch run from scratch yet. Schema prerequisites (vehicles, warehouses) are resolved.
- **Inventory allocation (FIFO)** — schema only (`inventory_batches`, `inventory_ledger`), no allocator RPC, no `SELECT...FOR UPDATE` locking logic. Notably, `issue_invoice()` does not touch inventory at all — line items are priced but not reconciled against stock.
- **Routing worker** (OSRM integration, `dispatch_route_cache` writes) — schema only.
- **Invoice cancellation** — `status` supports `CANCELLED` in the schema but no RPC transitions there.
- **Console ↔ API wiring** — no API base URL configured in the console at all.
- **Async dispatch compute queue** (pg-boss, per D41) — not started.
- **Onboarding state machine** — exists only on an unmerged tip branch, 4 known defects, never ported.
- **Financial invoice DRAFT-immutability enforcement** — `FIN-SPEC-001`'s "DRAFT may be edited, ISSUED becomes immutable" rule is not enforced anywhere; `issue_invoice()` creates directly at `ISSUED`, collapsing canon's two-endpoint create/issue model.
- **Tax calculation** — canon has no tax-rate/rule logic anywhere in the registry; `issue_invoice()` accepts `tax_amount` as a caller-supplied parameter rather than computing it.
- **Phase 2 (Intelligence Layer)** — AI control plane, demand forecasting, dispatch auto-rebalancing. Built in a prior cycle, never exercised against a real model, untouched in this build cycle. Out of scope for this Charter's current tracking until a dedicated audit reconciles it.

### 2.4 Directional completion estimate (Phase 1 backend only)

A weighted estimate across 10 subsystems (schema, planning engine, dispatch lifecycle RPCs, staff execution, inventory allocation, invoicing, payments, routing, direct-CRUD admin tables, console/queue wiring) puts Phase 1's backend at **~46%** complete as of this Charter's creation. This explicitly excludes all frontend/console work and Phase 2. The estimate is directional, not measured — the single largest lever on it is the Dispatch Planning Engine (weighted heaviest, currently 0%), which nothing else in Phase 1 can be meaningfully exercised end-to-end without.

## 3. Decision register

Decisions D1–D36 remain untracked in the vault — no source material for them
was available in the session that performed this backfill. D37–D81 are
backfilled below, sourced verbatim from this session's original continuity
recap (the only place these decisions were persisted before this Charter
existed). That source list was explicitly labeled "all **active**
decisions" as of the recap's writing — numbering gaps below (D42, D43, D45,
D49, D51, D52, D53, D58, D59, D63, D67, D68, D77) reflect decisions retired
or superseded before that point, not omissions in this backfill.

D82 onward are captured in full in the table below, as they were made in a
session with direct vault access.

| ID | Decision | Status |
|---|---|---|
| D37 | Isolation follows ADR-IDENTITY-RLS-001; request-scoped client with anon key + JWT; service-role only through audited import | Foundational, superseded in mechanism by D82's full rebuild — the isolation *principle* still holds |
| D38 | Base schema is critical path #1 | Historical priority call, resolved by D82 |
| D39 | Pattern A RLS rewrite — one migration drops all existing policies and recreates from `my_tenants()` | Historical; D82's rebuild superseded the specific migration mechanics, the pattern intent carried forward |
| D40 | Isolated local stack: ports 55320–55329 (Supabase), 3100 (API), 3101 (console), 3102 (staff), 4100 (routing), 5101 (OSRM) | Implemented — confirmed live in 2C1 discovery this session |
| D41 | pg-boss for async queue (no Redis in Phase 1) | **Not yet implemented** — async queue remains unbuilt per Charter §2.3 |
| D44 | Underscore canonical for route paths; remove hyphen duplicates after checking callers | Historical, API-layer convention |
| D46 | Green baseline (install+build+typecheck+test) gates all feature work | Standing build-discipline rule |
| D47 | Pin Node 22 in `.nvmrc` + engines | Implemented |
| D48 | Local Supabase stack minimal: Postgres + PostgREST + Kong only where CLI supports disabling GoTrue/Realtime/Storage/Studio/Analytics | Implemented — confirmed in `config.toml` (2B1/2C1) |
| D50 | core-api baseline = main + reviewed tip port as separate commits | Historical, superseded by D82's full rebuild |
| D54 | Canonical tables: `skus` and `tenant_usage_counters`; retire `sku_catalog`/`usage_counters` | **Superseded by D82's reconciliation** — `skus` is canonical per the 20-table registry; `tenant_usage_counters` does not appear in that registry at all and was not carried forward (flagged here, not silently dropped — worth a follow-up check on whether it was meant to exist) |
| D55 | Onboarding state in `tenants.onboarding_state` column | **Not present in the live canonical schema** — no such column exists on `tenants` per the 20-table registry. Flagged as a discrepancy, not resolved here. |
| D56 | Never delete a lockfile to regenerate; add missing entries only | Standing build-discipline rule |
| D57 | Routing: build uses src-only tsconfig; typecheck uses full tsconfig | Implemented (`mindfleet-routing`) |
| D60 | Console: remove `postcss.config.cjs` (done, committed) | Implemented |
| D61 | Staff-app test typing debt in separate `tsconfig.test.json` | Implemented |
| D62 | core-api port by area, reviewed commits | Historical process rule |
| D64 | Auth bypass (`@demo.com`) never ships | Standing security rule |
| D65 | No fallback secrets; required env vars validated at startup | Implemented in `ede1026` |
| D66 | `OnboardingService` interim adoption, 4 defects registered | Onboarding state machine remains on an unmerged branch, unported — status unchanged |
| D69 | Tests are a ratchet: no ported test file may have fewer `expect(` than main | Standing test-discipline rule |
| D70 | Production code not bent to fit mocks | Standing engineering principle |
| D71 | Staff-app/routing test typing debt tracked, not blocking | Implemented |
| D72 | Console: remove `postcss.config.cjs`, keep `tailwind.config.cjs` | Implemented |
| D73 | Public routes: explicit allowlist by matched pattern, not substring | Implemented in `ede1026` |
| D74 | Roles are `OWNER, ADMIN, MANAGER, STAFF` — kept as-is, matching main's `TenantContext.role` type and 39 existing `OWNER` refs at the time | **Superseded by D83** — canon has no `OWNER` role; confirmed by Founder 2026-09-25 that `OWNER = ADMIN` with no distinct capability. D74 was made without vault/canon visibility; D83 is the standing decision. |
| D75 | System tenant seeded in base schema for pre-auth journal events | **Not present in D82's rebuild** — no system-tenant seeding exists in the current canonical migrations. Flagged as a discrepancy, not resolved here. |
| D76 | `/health` = liveness (no DB); `/ready` = DB check | Implemented (API layer, unaffected by D82) |
| D78 | Console failing-set ratchet: `test:ratchet` fails on any new failing file or higher per-file failure count; baseline may only shrink | Implemented |
| D79 | Routing: `typecheck` = src only; `typecheck:tests` = registered debt | Implemented |
| D80 | Staff-app fixes in two waves: mechanical (11 edits) then context-dependent (13 remain) | Wave 1 implemented; wave 2 (13 remaining) still outstanding per Charter §2.3-adjacent staff-app status |
| D81 | Baseline exit bar: install + typecheck + build + test (or ratchet) green in every repo; debt only ratchets down | Standing build-discipline rule |
| D82 | core-api's 34 drifted migrations superseded by a fresh canonical set targeting the vault's 20-table registry. Old set archived (`migrations_archive/`), not deleted. | Implemented, complete |
| D83 | Role set resolved: DB matches canon exactly (`ADMIN\|MANAGER\|STAFF`, no `OWNER`). Prior session's D74 had kept an app-level `OWNER` role without canon visibility at decision time; confirmed by Founder 2026-09-25 that `OWNER = ADMIN` with no distinct capability — this is no longer an open assumption. | Confirmed, closed |
| D84 | `current_staff_id()` resolves via `staff_profiles.user_id = auth.uid()`, not the ADR's literal (nonexistent) `tenant_memberships.staff_profile_id` column. Corrected in both code and the ADR itself (vault commit `817d671`). | Implemented, vault-synced |
| D85 | `dispatch_line_items` and `inventory_batches` RLS write-policy conflicts (frontmatter vs. body contradiction in their vault pages) both resolved conservatively to RPC-only writes. Vault pages corrected to match (commit `817d671`). | Implemented, vault-synced |
| D86 | Versioned/RPC-only tables get SELECT-only RLS policies for `authenticated`; no direct INSERT/UPDATE/DELETE grant. Applies to `dispatch_runs`, `dispatch_assignments`, `dispatch_stops`, `dispatch_line_items`, `inventory_batches`. | Implemented |
| D87 | `payments` and `invoice_lines`/`invoices` keep canon's direct ADMIN/MANAGER CRUD RLS grants (no RPC-only conflict existed for these) — RPCs built on top are additive, not exclusive. Verified in `record_payment()`'s test suite (direct INSERT still succeeds). | Implemented |
| D88 | Dispatch lifecycle RPCs use error-message-prefix convention (`NOT_FOUND_OR_FORBIDDEN`, `VERSION_MISMATCH`, `INVALID_TRANSITION`) at default `P0001` errcode, not custom SQLSTATEs — avoids colliding with plpgsql's own reserved condition names (`P0002`–`P0004`). | Implemented |
| D89 | Stop-status RPC (`update_dispatch_stop_status`) uses `VERSION_CONFLICT` specifically (not `VERSION_MISMATCH`), matching its own governing ADR/runbook's terminology rather than forcing uniformity across docs that already use different terms. | Implemented |
| D90 | `start_dispatch_run` authorization: ADMIN/MANAGER-only. Canon is silent on this specific assignment; matches the pattern of `approve`/`override`. **Confirmed by Founder 2026-09-25.** | Confirmed, closed |
| D91 | `complete_dispatch_run` blocks completion while any stop is `PENDING`/`ARRIVED` (`INCOMPLETE_STOPS` guard) — **not a documented canon requirement**, an engineering addition to prevent marking a dispatch "done" with outstanding deliveries. Not yet explicitly confirmed by Founder; flagged as easy to remove if a different behavior is wanted. | Implemented, **open for confirmation** |
| D92 | `payments.corrects_payment_id` (uuid, nullable, FK to `payments.id`) added to schema — not in canon's documented `payments` columns. Added because canon's `POST /payments/correct` interface implies a link to the original should exist, but no column was ever specified. **A follow-up vault-doc packet to formally document this column in `Distributor-OS-Table-payments-v1.0.md` is still owed.** | Implemented, **vault doc pending** |
| D93 | `correct_payment()` disallows correction chains (cannot correct an already-correcting payment) — keeps the audit trail one level deep. Engineering addition, not canon-stated. | Implemented |
| D94 | `issue_invoice()` accepts `tax_amount` as a caller-supplied parameter; does not compute tax. Canon has no tax-calculation logic anywhere in the registry. **Flagged as a real gap, not a resolved design** — revisit when/if tax requirements are defined. | Implemented as a stopgap, **gap remains open** |
| D95 | `issue_invoice()` generates `invoice_no` server-side from `tenant_settings.invoice_prefix`/`invoice_sequence_start` (both already existed in canon since D-era schema work, not invented) via a retry-on-unique-violation loop rather than an explicit lock — the `(tenant_id, invoice_no)` UNIQUE constraint is the actual concurrency safety net. | Implemented |
| D96 | `issue_invoice()` collapses canon's two-endpoint create/issue model into one call, creating directly at `status=ISSUED`. `DRAFT` remains a valid schema value but no flow exercises it. FIN-SPEC-001's DRAFT-immutability rule is consequently unenforced. | Implemented as a stopgap, **enforcement gap remains open** |
| D98 | `vehicles` added as the 21st canonical table, resolving the SPEC-DPE-001 capacity-constraint data gap. Vault + schema both live (`7da5cfa`, `69b68e4`). | Implemented |
| D99 | `warehouses` added as the 22nd canonical table, resolving the SPEC-DPE-001 route-origin data gap. No consumer wired yet by design. Vault + schema both live (`760dce8`, `70cc851`). | Implemented |
| D100 | Dispatch Planning Engine will be built as its full enhanced scope from v1, not MVP-first with enhancements deferred. Founder-confirmed 2026-09-25: no demo deadline exists; priority is demonstrating engineering capability and product differentiation over fastest-time-to-basic-version. See [[Distributor-OS-Dispatch-Planning-Engine-Build-Plan-v1.0]] for the full 6-phase plan. | Confirmed, closed |
| D101 | `shops.priority_tier` (smallint, not null, default 1, 1=highest) implements all three prioritization mechanisms simultaneously: assignment ordering, drop-order under overcapacity, and `sla_risk_score` input. No DB-enforced tier ceiling. Founder-confirmed 2026-09-26. Vault + schema both live (`7fd7e71`, `e47c8ba`). | Implemented |
| D102 | `vehicles.capacity_units IS NULL` is treated as "exclude vehicle from planning" — never as unconstrained/unlimited capacity. Founder-confirmed 2026-09-26. Governs Phase 1 eligibility-filter null-handling. | Confirmed, closed |
| D103 | `staff_profiles.max_shops_per_route` (int, null, no default) added — DPE Phase 0. Independent of `vehicles.max_shops_per_route`; combined via `MIN()` at Phase 1's eligibility-filter stage, not merged in schema. `NULL` = no staff-specific override, vehicle cap alone binds. Founder-confirmed 2026-09-26. Vault + schema both live (`e79d8c6`, `6128f21`). | Implemented |
| D104 | `inventory_batches.warehouse_id` (uuid, null, FK → `warehouses.id`) uses `ON DELETE RESTRICT`, not `SET NULL` — a warehouse with allocated inventory cannot be deleted until batches are relocated or zeroed. RESTRICT behavior live-tested (insert + delete-attempt inside rolled-back transaction) before commit. Vault + schema both live (`46d3f93`, `7129cef`). | Implemented |
| D105 | Dispatch Planning Engine build sequencing (all 6 phases, per D100) is independent of commercial pipeline status. The 18+ pipeline clients referenced in prior GTM discussion do not reorder Phase 1 vs Phase 2 or accelerate any phase. Founder-confirmed 2026-09-26: build completes first, pipeline approach follows. | Confirmed, closed |
| D106 | `shops.cadence` (jsonb, pre-existing column, first-ever specified shape) is `{"days": ["MON", "THU", ...]}` — a day-of-week array of ISO 3-letter codes. Drives DPE Phase 1 Stage 1 (Shop Selection): a shop is due when the run's `dispatch_date` day-of-week is in `cadence.days`. `NULL` = permanently excluded from automated selection (manual-only shop), not "due every day". Founder-confirmed 2026-09-26. | Confirmed, closed |

| D107 | `dispatch_assignments.vehicle_id` (uuid, null, FK → `vehicles.id`, `ON DELETE RESTRICT`) added — DPE Phase 1, SPEC-DPE-001 Stage 4 (Staff Assignment). Closes the link `vehicles` (D98) explicitly deferred. Vault pages for `dispatch_assignments` and `vehicles` both reconciled. Founder-confirmed 2026-09-26. | Implemented |

| D108 | `shop_sku_profiles` table added — realizes DR (explicit SKU demand) for DPE Phase 1 Stage 2. Founder decision: persistent per-shop standing profile (`tenant_id, shop_id, sku_id, standing_qty, status`), not a per-run input parameter. FK CASCADE on shop_id/sku_id (row is the join itself). STAFF denied entirely. Founder-confirmed 2026-09-26. | Implemented |

| D109 | DPE Stage 3 (Geographic Clustering placeholder) uses grid partitioning per SPEC-DPE-001's own deterministic guidance, not P1-DPE-001's 'H3 or k-means' (that is the real Phase 3 algorithm). Fixed-degree grid, 0.018deg (~2km) cells — Founder-confirmed typical 1-5km route spacing. Excludes geo_precision=UNKNOWN shops from clustering entirely. Known v1 approximation: fixed-degree, not geodesic, distorts further from equator. Founder-confirmed 2026-09-26. | Implemented |

| D110 | DPE Stage 4 (Route Ordering placeholder) uses nearest-neighbor per Stage 3 grid cell. Seed = lowest priority_tier (ties: shop_id asc); Euclidean distance on raw lat/lng (same v1 approximation as D109); NN-step ties broken by the same priority_tier-then-shop_id rule as the seed. Real 2-opt refinement is Phase 3. Founder-confirmed 2026-09-26. | Implemented |

| D111 | DPE Stage 5 (Inventory Allocation) is preview-only -- no mutation, no inventory_ledger writes. Real behavior is FEFO (expiry_date asc nulls last, then received_at asc), not literal FIFO as spec names it. allocatable_qty = qty_available - qty_reserved. Batches expiring before dispatch_date excluded despite stale ACTIVE status. Partial fulfillment surfaced, not hidden. Actual reservation deferred to a future persist RPC (component step 11, not yet built). Founder-confirmed 2026-09-26. | Implemented |

| D112 | DPE inputs_hash (determinism fingerprint) hashes Stage 1 (shop_id, priority_tier, geo_lat, geo_lng, geo_precision), Stage 2 (shop_id, sku_id, demand_qty), and Stage 5 (shop_id, sku_id, batch_id, qty_allocated). Stages 3/4 excluded as pure functions of Stage 1, WITH ONE EXCEPTION: Stage 3 also reads `shops.geo_precision` directly (absent from Stage 1's own output), so it is serialized alongside Stage 1 — otherwise a geo-readiness correction (UNKNOWN→ROOFTOP) would silently reuse a stale cached plan missing that shop from every route (caught by behavioral test, not assumed). priority_tier included despite not affecting eligibility, since it changes downstream ordering. md5, preview-only -- does not write dispatch_runs.inputs_hash (deferred to future persist RPC). **Hard constraint for that future RPC: any cache lookup MUST key on (tenant_id, dispatch_date, inputs_hash) together, never inputs_hash alone** -- tenant isolation currently holds only because shop/sku UUIDs differ between tenants, which is an emergent property of the serialization, not a structural guarantee. Founder-confirmed 2026-09-26. | Implemented |

| D113 | DPE confidence_score/data_quality_score (P1-DPE-001 names both, defines neither). data_quality_score = 0.5*geo_ready + 0.3*demand_coverage + 0.2*full_allocation, numeric(3,2), weights are a judgment call with no spec basis. confidence_score is a fixed 0.60 placeholder for Phase 1 -- no real formula possible until Phase 3's real algorithms give variance to measure against Phase 1's placeholders. Founder-confirmed 2026-09-26. | Implemented |

| D114 | Corrected a real over-allocation defect in Stage 5 (`dpe_allocate_inventory_fifo`), surfaced while building D113's scoring function. The original plpgsql tracked remaining demand per-line and re-queried batch availability inside each line's loop, never decrementing allocatable_qty across lines -- 3 shops x 10 demand against 10 units in stock allocated 30. Rewritten set-based as a cumulative-interval overlap per SKU: demand and batch quantities are each laid on a running axis, and allocation is the positive-length overlap of the two intervals, which makes no-over-allocation structural (interval partitioning) rather than a tracked invariant a future edit could break. Scarcity is resolved first-come-first-served by shop_id -- an explicit determinism choice, NOT a priority_tier-aware business policy, which remains undefined in canon. Commit `e1722b7`. | Implemented |

| D115 | P1-DPE-001 pipeline steps 5 (capacity constraints) and 7 (staff assignment) were silently skipped -- Stage 4 was built directly on Stage 3's clustering with no step actually assigning a cluster to a staff member. Built as `dpe_assign_clusters_to_staff`: deterministic round-robin (clusters by grid_cell asc, staff/vehicles by id asc), D102 vehicle exclusion (capacity_units IS NULL), D103 capacity via LEAST() with NULL-safe coalescing. SCOPE LIMITATION, explicit: only the stop-count constraint (max_shops_per_route) is implemented -- the load-based constraint (capacity_units) requires linking Stage 5 allocations to a cluster, not yet built. Founder-confirmed 2026-09-26. | Implemented |

| D116 | Corrected a false-confidence defect in `dpe_assign_clusters_to_staff` (D115) before it shipped: the first draft coalesced a MISSING staff/vehicle row to the same infinity sentinel used for "no cap configured", so absence and "unconstrained" were indistinguishable. `assigned` reported TRUE for a cluster with zero staff at all, and TRUE for a cluster whose only vehicle had been excluded by D102. Same false-confidence shape as D114. Fixed: `assigned` now requires an actual matched staff row AND vehicle row, in addition to the capacity comparison; `staff_capacity` is NULL (not a fabricated number) when either side is missing. Commit `b30193a`. | Implemented |
| D117 | Investigated apparent parallel DPE history surfaced by a `git log --all` search (three commits by a different author, dated 2026-03-13, describing staff assignment / geo clustering / confidence scoring). Resolved: NOT a parallel branch -- all three are merged ancestors of `main`/`build/local`, 183 commits back, across 52 merges. Their SQL lives in `supabase/migrations_archive/` (does not replay); their TypeScript service layer is still mounted live in `src/app/app.ts`. Investigation surfaced a real, independent silent-wrong-data defect: `DispatchAssignmentRepository.findByRunId` selected `staff_profiles.max_stops`/`.role`, neither of which exists (canonical column is `max_shops_per_route`, added by `6128f21`); the query error was swallowed (`if (error) return []`), and the confidence-scoring endpoint returned a plausible 0-100 score computed from zero assignments rather than erroring. Fixed in `7c2961a`: corrected the select, corrected `computeStaffCapacityScore`'s same `max_stops` read (which would otherwise have fallen through to a hardcoded default and still ignored the database even with a working query), and deferred score persistence (`dispatch_runs` has no `confidence_score`/`confidence_components` column -- writing there always threw). Verified against the live local PostgREST API, not just mocks; full test suite unchanged against its pre-existing 45-failure baseline. Founder-decided to document rather than remediate further: (a) the 0-100 vs 0.00-1.00 score-scale conflict between the legacy TS layer and `dpe_score_plan_quality` (D113) remains unresolved -- restoring the archived `INTEGER` column would round 0.60 to 1; (b) `staff_assignment_service.ts` still hardcodes a hop-count-20 cap, ignoring `max_shops_per_route` entirely; (c) `geo_cluster_service.ts` still recomputes H3-based clustering in application code, independent of `dpe_cluster_shops_grid`'s grid placeholder (D109); (d) all 23 `public` tables lack `service_role` SELECT locally (migrations run as `postgres`, default privileges registered for `supabase_admin`) -- hosted is unaffected and the DPE SQL layer is immune since its functions are `SECURITY DEFINER`; (e) three committed, self-executing scripts (`apply_migration.ts`, `seed_test_data.ts`, `check_test_data.ts`) at repo root import the service-role Supabase client with no environment guard -- `apply_migration.ts` in particular would re-add the exact `max_stops`/`role` columns this fix excludes, silently re-masking the defect if ever run. None deleted or altered; documented for future remediation. Correction to this session's own record: D113's migration contains no `GRANT`/`REVOKE` -- an earlier note claiming otherwise was wrong. Founder-confirmed 2026-09-26. | Documented, not remediated |

| D118 | `sla_risk_score` populated -- `dpe_score_sla_risk`, commit `461ec2f`. Final Phase 1 item, closing Phase 1. Per-assignment, numeric(3,2) [0.00,1.00], HIGHER = HIGHER RISK (opposite of D113's confidence/quality scores). Formula: 0.6*utilization_ratio + 0.4*shortfall_ratio. utilization_ratio = shop_count/staff_capacity, where staff_capacity (from D116) takes three distinct shapes requiring separate handling: NULL (a staff or vehicle row is absent) => 0.00; literal 0 (rows exist, capacity is zero) => 1.00, not 0.00, since a present-but-zero-capacity slot is maximally over capacity, and naive division would crash the whole call; D116's `2147483647` coalesce sentinel (max_shops_per_route genuinely NULL/unconstrained) falls through arithmetically to ~0.00 with no special case needed. shortfall_ratio is per-line and binary (Stage 5 under-allocation against Stage 2 demand), not a measure of units short; zero demand lines => 0.00. Weights are a judgment call, no spec basis. assigned=false (D115/D116) yields sla_risk_score NULL, not a fabricated score. Preview-only. First implementation draft had a real division-by-zero (reachable in production, no CHECK constraint prevents `max_shops_per_route = 0`), a vacuous tenant-isolation test, and a wrong assumption about how unconstrained capacity surfaces -- all three caught before commit. Founder-confirmed 2026-09-26. **PHASE 1 (Skeleton Engine v1) COMPLETE: 9 functions built and tested** (8 originally itemized + staff assignment/D115, not separately broken out in the original Build Plan table). | Implemented |

| D119 | `dpe_persist_plan` built -- P1-DPE-001 component step 11, commit `dfe6b4c`. First DPE function that writes: materializes the 9 preview-only functions into `dispatch_runs`/`dispatch_assignments`/`dispatch_stops`/`dispatch_line_items`. Persists `assigned=true` clusters only (schema's `staff_id NOT NULL` + unique-per-staff-per-version index make a NULL-staff row impossible); unassigned clusters are recorded in the `event_journal` payload, not silently dropped. New version on the same run via `p_base_version` optimistic lock (mirrors `override_dispatch_run`); only `PLANNED` runs may be re-planned. Refuses a stale preview via `dpe_compute_inputs_hash` comparison. `distance_est_km` left NULL -- no stage computes one. **CRITICAL FINDING, ESCALATED: all 5 pre-existing dispatch lifecycle RPCs (`approve_dispatch_run`, `override_dispatch_run`, `start_dispatch_run`, `complete_dispatch_run`, `update_dispatch_stop_status`) are silently non-functional against the running application.** They gate on `is_admin_or_manager(...)`, which filters `auth.uid()`. The app's only Supabase client uses `serviceRoleKey` (`src/lib/supabase.ts:12`), under which `auth.uid()` is always NULL (verified directly against the DB). `set_session_context`, the function meant to bridge this, exists only in `supabase/migrations_archive/20260312_rls_helpers.sql` -- zero active migrations -- and its call site (`tenantContextMiddleware.ts:109`) discards the RPC's returned error without checking it. Net effect: every call to those five RPCs from the running app is silently rejected. This predates this session; not caused by any work done here. `dpe_persist_plan` deliberately does NOT copy this pattern -- it takes `p_actor_user_id` explicitly and verifies ACTIVE ADMIN/MANAGER membership directly against `tenant_memberships` (works under `SECURITY DEFINER`), making it the only one of the six dispatch RPCs actually callable today. Because it trusts a caller-supplied actor id, it is `service_role`-only, never `authenticated` -- exposing it to end users would allow actor impersonation. **Consequence: a plan persisted via this RPC can reach PLANNED but cannot currently be moved to APPROVED, IN_PROGRESS, or COMPLETED by the app.** The five broken RPCs were left untouched pending Founder direction -- fixing them is a materially larger, riskier change than this packet's scope. Founder-confirmed 2026-09-26 to log now and decide fix scope separately. | Implemented (persist RPC); **ESCALATED** (5-RPC auth-chain break) |

| D120 | Fixed the auth-chain break escalated in D119: approve/override/start/complete_dispatch_run and update_dispatch_stop_status now take an explicit `p_actor_user_id`, verified against `tenant_memberships` via new helper `dpe_actor_role`, mirroring `dpe_persist_plan`'s pattern (D119). Commit `2cd3f07`, verified real (630-line migration). NULL actor raises `DPE_LIFECYCLE_NO_ACTOR` explicitly rather than a generic denial. Old signatures dropped (not `create or replace`, which would have left a still-`authenticated`-granted overload reachable -- a fresh function is `EXECUTE TO PUBLIC` by default, verified directly). `authenticated` grant revoked on all 6 dispatch RPCs; `service_role` only. `dispatch_assignments.staff_id` resolves through `staff_profiles.id`, not `users.id` -- the actor's staff profile is looked up before the ownership check. Restoring `set_session_context` was confirmed NOT viable: it sets transaction-scoped GUCs (`set_config(..., is_local => true)`) discarded at commit, and the active auth helpers read `auth.uid()` directly, never the `app.*` GUCs. 20/20 assertions plus a full end-to-end lifecycle run (persist -> approve -> override -> re-persist -> approve -> start -> driver stop updates -> complete, 9 journal rows, 0 unattributed) verified on a clean `db reset`. **New gap found by this fix's own integration test, left open, not remediated:** `override_dispatch_run` only accepts `APPROVED`; no path exists from `IN_PROGRESS` back to `PLANNED`, and no `cancel_dispatch_run` exists despite `CANCELLED` being a valid `dispatch_runs.status`. A run stuck mid-route cannot currently be re-planned or cancelled. At least 3 distinct designs would close this (extend override's accepted statuses; build a real cancel RPC; add a separate abort-and-re-plan transition) -- a product decision, deliberately not picked unilaterally. Founder-confirmed 2026-09-26 to log and decide separately. | Implemented (lifecycle fix); **OPEN** (IN_PROGRESS/cancel gap, needs decision) |
| D121 | **ESCALATED, NOT YET REMEDIATED:** a repo-wide scan run while fixing D119/D120 found 4 more RPCs sharing the identical `auth.uid()`-under-`serviceRoleKey` failure mode: `cancel_invoice`, `correct_payment`, `issue_invoice`, `record_payment`. Verified directly in `pg_proc`: all 4 are `SECURITY DEFINER` (`prosecdef = true`) with `search_path = public` correctly pinned (`proconfig`), so unlike the archived `set_session_context` they carry no search_path exposure. Each fails in the same TWO ways as D119's five: the authorization gate is `is_admin_or_manager(tenant_id)` -- itself `SECURITY DEFINER` and filtering on `auth.uid()` -- AND the function body calls `auth.uid()` directly to attribute its `event_journal` row, which resolves to NULL under the app's `serviceRoleKey` client. All 4 remain `authenticated`-granted and confirmed unable to succeed against the running app. This means the entire billing/financial-correction path has been silently non-functional in the same way the dispatch lifecycle was (D119) -- predates this session, not caused by it. Not fixed in this pass: a materially separate blast radius (financial writes, not dispatch state) warranting its own explicit scoping decision, not a drive-by fix riding on the dispatch packet. Founder-confirmed 2026-09-26 to log now, scope remediation separately. | **ESCALATED**, not remediated |
| D139 | **DESIGN DECISION (documented, implementation pending):** SKU pricing & invoice payment terms model, resolving the NaN-price gap in automated invoice generation (`20260927180500_invoice_creation_rpcs.sql` documents the missing price source; `InvoiceGenerationService`/`BatchInvoiceService` currently produce `NaN` unit prices → `INVOICE_INVALID_AMOUNT`). Decision: new `sku_prices` table (tenant_id, sku_id, shop_id nullable = tenant-wide default vs per-shop override, unit_price CHECK ≥ 0, effective_from, created_by_user_id, created_at) with index `(tenant_id, sku_id, shop_id, effective_from desc)`; explicitly NOT `dispatch_line_items` or `skus` — pricing stays invisible to staff; RLS posture matches `invoice_lines`/`shop_sku_profiles` (ADMIN/MANAGER only). Resolution rule at `issue_invoice`: prefer shop-specific then tenant-default row with `effective_from <= invoice_date`; refuse `INVOICE_PRICE_NOT_FOUND` if neither (never zero/guess); accept a caller-supplied divergent price but log `InvoicePriceOverridden` to event_journal. Payment terms: `shops.payment_terms_days` (null), `tenant_settings.default_payment_terms_days` (not null, default 30), `invoices.due_date` (null) snapshotted at issue time (`invoice_date + coalesce(...)`) — deterministic, per tenant_settings snapshot principle. No canon precedent existed for payment terms (invoices page has no due_date/payment_terms/overdue refs); the `overdue` filter + `outstanding_balance_service` `age_*` names (per D138) deferred for revisit. Also flags FIN-SPEC-001 internal status inconsistency (frontmatter `living`; body top metadata block "Status: Approved" vs §Version footer "Status: **Draft** (Pending Approval)") for Founder clarification — non-blocking. Recorded as ADR-FIN-002. Founder-approved 2026-09-27. | **Documented** — ADR-FIN-002; design approved, build pending |
| D140 | **ESCALATED, NOT REMEDIATED (D140-B):** two related findings recorded as `Distributor-OS-Escalation-D140-B-...-v1.0`. (1) `event_journal` schema mismatch, live-proven on a freshly-replayed 56-migration DB: real columns are `tenant_id/event_type/actor_user_id/actor_role(CHECK ADMIN,MNG,STAFF,SYSTEM)/ref_type/ref_id/dispatch_run_id/dispatch_version/payload` — the app writes `user_id/event_category/entity_type/entity_id/metadata`, none of which exist, and never supplies `actor_role`. Every `logEvent` fails on insert; 42 call sites total (~20+): dispatch_run_service logs after-commit → 500-after-success with no audit, same across 7+ other services; `payment_service.ts` is the sole try/catch exception (payments succeed with NO audit, worse — an audit system failing loudly everywhere except FIN-SPEC-001's reconstruction-guaranteed path). Read methods filter on the same ghost columns and `if (error) return []` — replay/export silently empty. (2) 17 of 34 tables referenced by `src/repositories/*.ts` do not exist; now CI-enforced by `scripts/table-conformance.mjs` (commit `a890f92`); canonical list + reasons in `table-conformance-allowlist.json`. 8 are the AI-usage tier (`ai_request_log` vs `ai_request_logs`, `ai_prompts` vs `ai_prompt_logs` — two spellings both wrong = uncoordinated parallel work); real table is `ai_requests`, unreferenced. `sku_catalog` = NaN gap already has ADR-FIN-002/D139b (no separate decision). `invoice_line_items`→`invoice_lines` (dead code pre-D121–D137), `shop_cadence`→`shops.cadence`, `tenant_configs`/`feature_flags`→`tenant_settings` (unconfirmed). `credit_limits`/`tenant_plan_state`/`usage_counters`/`tenant_usage_counters` may never have reached schema. Open decisions: (a) `actor_role` derivation per call site; (b) ref_type/ref_id vs entity_type/entity_id semantics; (c) AI-tier drift origin (re-point existing repos vs build new subsystem). event_journal repair must precede production-readiness per FIN-SPEC-001's audit-reconstruction guarantee. Recorded as D140-B; Founder-confirmed 2026-09-27 to log, scope remediation separately. | **ESCALATED**, not remediated |

## 4. Open items requiring Founder input

Distinct from the "not built yet" list in §2.3 — these are specifically decisions or confirmations needed, not just unstarted work:

1. **D91's `INCOMPLETE_STOPS` guard** — confirm this is the wanted behavior, or specify unconditional admin closeout instead.
2. **D94's tax gap** — no tax logic exists anywhere; needs a real design decision whenever invoicing needs to handle tax correctly, not just accept a caller-supplied number.
3. **D96's DRAFT/immutability gap** — decide whether the collapsed create-at-ISSUED flow is acceptable long-term, or whether a real DRAFT-staging + immutability-enforcement flow is needed before this ships to a real tenant.
4. **Dispatch Planning Engine scoping — resolved 2026-09-25.** See [[Distributor-OS-Dispatch-Planning-Engine-Build-Plan-v1.0]] for the full 6-phase, 11-item plan. The two sub-decisions flagged as open (shop priority tier semantics, staff-vs-vehicle capacity precedence) were resolved 2026-09-26 — see D101–D104 above and the Build Plan's own Open Decisions section for the corresponding update.
5. **ADR terminology drift** (two instances: `ADR-DISPATCH-001`'s `draft/locked/archived` vocabulary vs. the live `PLANNED/APPROVED/IN_PROGRESS/COMPLETED/CANCELLED` enum; `ADR-EXEC-001`'s `pending/in_progress/delivered/partial/failed` vs. the live `PENDING/ARRIVED/DELIVERED/FAILED/SKIPPED` enum). Low urgency, but both ADRs should eventually be corrected to match what's actually implemented, same treatment as the two RLS-conflict fixes already applied.
6. **Phase 1 vs. Phase 2 sequencing — resolved 2026-09-26 (D105).** Founder-confirmed: DPE build sequencing is independent of pipeline commercial status. The 18+ pipeline clients do not reorder or accelerate any phase; the full 6-phase build (per D100) completes before pipeline engagement begins.

## 5. RAID log

| Type | Item | Impact if unaddressed |
|---|---|---|
| Risk | No RPC/API layer exists to actually call any of the 8 built RPCs from the console or staff app — they are correct and tested but unreachable by any real user today. | Work sits unused until wiring exists |
| Risk | `INCOMPLETE_STOPS` and other engineering-added guards are load-bearing behavior that hasn't had explicit Founder sign-off (see §4.1) | A confirmed-wrong assumption becomes expensive to unwind once other code depends on it |
| Assumption | `OWNER = ADMIN`, no distinct capability (D83) | **Resolved** — no longer a live assumption |
| Assumption | Tax handling deferred to caller (D94) | Live, open |
| Dependency | Dispatch Planning Engine must exist before dispatch runs can be created from scratch — all 5 lifecycle RPCs operate only on pre-existing runs | Blocks true end-to-end exercise of Phase 1 |
| Issue | Decision register D37–D81 not yet migrated into this Charter (only known to exist via chat-session continuity) | Historical decisions could be lost if that continuity chain breaks |

## 6. Maintenance note for whoever next updates this Charter

This Charter should be updated at the end of any session that changes build state materially — new RPCs, schema changes, resolved open items, new flagged gaps. It is not a session-by-session log (that's `07_Operations/Session-Summaries/`); it's the current-state summary. When updating, prefer editing §2 (current state) and §4 (open items) in place over appending — this document should always answer "where are we right now," not read as a diary.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-09-25 | Backfilled decision register D37-D81 from this session's original continuity recap (the only prior persistence of those decisions). Flagged 2 discrepancies surfaced during backfill: D55's `tenants.onboarding_state` column and D75's system-tenant seeding are not present in D82's rebuilt schema — neither resolved here, both noted for follow-up. D74 explicitly marked superseded by D83. D1-D36 remain untracked (no source material available this session). | ctopod (Engineering) |
| v1.0.2 | 2026-09-25 | Added D98 (vehicles), D99 (warehouses), D100 (enhanced-not-MVP strategic decision for the Dispatch Planning Engine). Updated §2.3 and open-item §4.4 to point at the new Dispatch Planning Engine Build Plan document. | ctopod (Engineering) |
| v1.0.3 | 2026-09-26 | Added D101 (shops.priority_tier, all 3 mechanisms), D102 (capacity_units NULL-handling), D103 (staff_profiles.max_shops_per_route), D104 (inventory_batches.warehouse_id, ON DELETE RESTRICT), D105 (DPE sequencing independent of pipeline status). Reconciled §4 open items 4 and 6 against D101–D104 and D105 respectively — both now marked resolved rather than open. | ctopod (Engineering) |
| v1.0.4 | 2026-09-26 | Added D106 (shops.cadence jsonb shape: day-of-week array, NULL = manual-only exclusion). First-ever specification of this pre-existing column's contract, needed to unblock DPE Phase 1 Stage 1 (Shop Selection) design. | ctopod (Engineering) |
| v1.0.5 | 2026-09-26 | Added D107 (dispatch_assignments.vehicle_id, DPE Phase 1 Stage 4). Reconciled vehicles and dispatch_assignments vault pages against the new link. | ctopod (Engineering) |
| v1.0.6 | 2026-09-26 | Added D108 (shop_sku_profiles table, DPE Phase 1 Stage 2 DR demand). New vault table page created; registry row added after warehouses. | ctopod (Engineering) |
| v1.0.7 | 2026-09-26 | Added D109 (DPE Stage 3 grid clustering: 0.018deg/~2km cells, UNKNOWN-precision exclusion). | ctopod (Engineering) |
| v1.0.8 | 2026-09-26 | Added D110 (DPE Stage 4 nearest-neighbor route ordering: seed/tie-break rules). | ctopod (Engineering) |
| v1.0.9 | 2026-09-26 | Added D111 (DPE Stage 5 FEFO inventory allocation, preview-only, no mutation). | ctopod (Engineering) |
| v1.0.10 | 2026-09-26 | Added D112 (DPE inputs_hash: which stages are hashed and why, md5 choice). | ctopod (Engineering) |
| v1.0.11 | 2026-09-26 | Added D113 (DPE confidence/data-quality scoring: formula, weights, Phase 1 confidence placeholder). | ctopod (Engineering) |
| v1.0.12 | 2026-09-26 | Added D114 (Stage 5 over-allocation defect and structural fix, surfaced by D113's scoring function). | ctopod (Engineering) |
| v1.0.13 | 2026-09-26 | Added D115 (staff assignment + capacity constraints -- pipeline steps 5/7, previously silently missing). | ctopod (Engineering) |
| v1.0.14 | 2026-09-26 | Added D116 (missing decision row for the dpe_assign_clusters_to_staff false-confidence fix, already shipped in b30193a) and D117 (legacy TS/SQL duplication investigation, a real silent-wrong-score defect found and fixed in unrelated pre-existing code, several findings documented not remediated). | ctopod (Engineering) |
| v1.0.15 | 2026-09-26 | Added D118 (sla_risk_score formula, scale, 3-shape capacity handling). PHASE 1 COMPLETE -- 9 skeleton-engine functions built and tested. | ctopod (Engineering) |
| v1.0.16 | 2026-09-26 | Added D119 (dpe_persist_plan, step 11) -- ALSO records a critical escalated finding: all 5 pre-existing dispatch lifecycle RPCs are silently non-functional against the running app (broken auth.uid()/service_role chain, predates this session). | ctopod (Engineering) |
| v1.0.17 | 2026-09-26 | Added D120 (dispatch lifecycle RPCs fixed, explicit actor, closes D119's escalation) -- also surfaces a new open IN_PROGRESS/cancel state-machine gap. Added D121 (ESCALATED): 4 billing RPCs share D119's exact auth-chain failure, unremediated; each verified SECURITY DEFINER with search_path pinned, failing via both the is_admin_or_manager gate and a direct auth.uid() journal attribution. | ctopod (Engineering) |
| v1.0.18 | 2026-09-27 | Added D139 (SKU pricing & invoice payment terms model — ADR-FIN-002). Resolves the NaN-price gap in automated invoice generation: `sku_prices` catalog (tenant default + per-shop override + history) with resolution rule + `INVOICE_PRICE_NOT_FOUND`/`InvoicePriceOverridden` audit, and due-date snapshotting via new payment-terms columns. Also flags FIN-SPEC-001's internal status inconsistency (Approved vs Draft) for Founder clarification. | ctopod (Engineering) |
| v1.0.19 | 2026-09-27 | Added D140 (ESCALATED, D140-B): event_journal actor_role schema mismatch — every logEvent insert fails (42 call sites; after-commit 500-with-no-audit across dispatch + 7+ services; payment_service the silent-swallow exception); read path returns `[]` on ghost columns so replay/export are silently empty. Plus 17 fictional table references CI-caught by table-conformance.mjs (a890f92), 8 of them the never-built AI-usage tier. | ctopod (Engineering) |
| v1.0 | 2026-09-25 | Initial creation. First PMO/execution tracker for Distributor OS. Captures D82 schema completion, 8 tested RPCs across dispatch lifecycle and payments/financial domains, corrected repo structure, decision register D82–D96, open items requiring Founder input, RAID log. | ctopod (Engineering) |