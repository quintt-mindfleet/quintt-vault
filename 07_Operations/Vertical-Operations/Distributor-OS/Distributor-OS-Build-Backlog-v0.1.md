---
title: Distributor OS Build Backlog
type: vertical-kb
status: living
version: v0.1
canon_version: v1.0
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[Distributor-OS-Programme-Charter-v1.0]]"
  - "[[Distributor-OS-Dispatch-Planning-Engine-Build-Plan-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
vault_path: 07_Operations/Vertical-Operations/Distributor-OS/Distributor-OS-Build-Backlog-v0.1.md
tags: [distributor-os, backlog, engineering, living]
---

# Distributor OS Build Backlog

Single register of everything planned or discovered for Distributor OS. Packets cite item IDs. Status values: OPEN, DECIDED, CONFIRMED (reproduced live), BLOCKED-BY-SCHEMA, GATE, DONE. Priority: P1 defect or safety, P2 planned scope, P3 later.

## 0. Standing rules

1. **Gate before repair.** A broken route is unreachable by accident. Authorization lands before any repair that makes a route work.
2. **Default deny.** Every route has an explicit policy (roles, public, auth-only, or disabled). Startup fails otherwise.
3. **Reachability.** Every governed RPC has an API caller or an explicit internal-only tag. State changes go through governed RPCs with an explicit actor.
4. **Conformance.** Table, column, RPC-argument and CHECK-literal conformance are CI gates. Allowlists only shrink.
5. **No push to a new GitHub org** before F6 (full-history secret scan and key rotation).
6. **Local-green is not hosted-green.** Hosted verification is the true gate.
7. **Scoring is reachability-based**, not existence-based.

## 1. Evidence index

| Packet | Result |
|---|---|
| 03 / 03b | Console wiring partial; onboarding is status flips only; no GST scaffolding; fixtures tracked with BOM, credential and phone fields |
| 04A | None of 14 governed RPCs has an API caller; TS planner runs on phantom tables; staff-app endpoints have no backend counterpart |
| 04C | 44 of 116 routes without a role gate; 35 reachable by any member; 58 header fallbacks |
| 04D | 17 phantom tables; 32 missing-column refs on existing tables (~19 distinct); 9 of 24 CHECK literals rejected; 3 RPCs absent |
| 04B-v2 | 7 defects CONFIRMED (R1, R2, R3, R11, R13, R14, R10b); 5 BLOCKED-BY-SCHEMA (R4-R8); R12 secure by accident; R9 throttling untested |
| 05 / data check | Reference dataset: 3 partially overlapping sources; "ROOFTOP" coordinates in shops_data disagree with device GPS by over 1 km in 11 of 14 phone-matched pairs |

## A. Decisions and AG actions

| ID | Item | Status |
|---|---|---|
| A1 | Money data (prices, opening balances, tax settings) never auto-commits at onboarding | DECIDED |
| A2 | GraphQL out of v1 | DECIDED |
| A3 | Frontend deferred until backend, infra and routing are complete | DECIDED |
| A4 | Dual GST and non-GST invoicing (Tax Invoice, Bill of Supply). CA must validate | DECIDED; CA review AG |
| A5 | Delete the Render service; rotate service-role key and JWT secret if it held live ones | AG, P1, unconfirmed |
| A6 | Rename "MYLK" dataset to "Quintuple reference dataset"; real files stay out of git | OPEN |
| A7 | Re-decide RLS as a second defence layer before first real tenant data | GATE |
| A8 | Pricing story vs AI-native positioning: flag to Strategy | OPEN |
| A9 | Split score: Phase 1 core vs Platform Foundation; reachability-based | OPEN |
| A11 | Identity: Supabase Auth as single store (public.users.id FK to auth.users confirms canon design) | DECIDED |
| A12 | OWNER role removed; ADMIN is the top role (D83); last-admin guard | DECIDED |
| A13 | tenants.status stays ACTIVE, SUSPENDED, CLOSED; onboarding lives in tenant_onboarding | DECIDED |
| A14 | One planner: the SQL DPE; TypeScript planner retired | DECIDED |
| A15 | Lifecycle changes only through governed RPCs with explicit actor and version | DECIDED |
| A16 | AI routes disabled until W4; token ledger is ai_requests | DECIDED |
| A17 | Suspension and reactivation are platform-operator actions, not tenant self-service | DECIDED |

## B. Vault and documentation

| ID | Item | Route |
|---|---|---|
| B1 | Rewrite Distributor-OS-Technical-Status (says production-ready, Phase 1 complete) | Vault Agent |
| B2 | Charter fixes: grant pattern, stale bullets (base URL, FIFO allocator, onboarding branch), D55, D91, D92, D122-D138 gap, ADR terminology drift | Vault Agent |
| B3 | Canonical-Facts section 7.1 says "Live. Officially launched" | PROPOSAL to Strategy |
| B4 | ADR-IDENTITY-002: real architecture and Supabase Auth decision | Vault Agent |
| B5 | ADR-FIN-003: server-side tax, document type, place of supply | Vault Agent |
| B6 | Onboarding Spec v0.1 (agent-first, change-sets, autonomy classes, human-action budget) | Vault Agent |
| B7 | Frontend redesign brief (exceptions inbox, "what the system did" feed, conversation surface) | Vault Agent |
| B8 | Console findings for the brief: fake-admin /api/me fallback, status vocabulary drift, hard-coded base URLs, no .env, empty OpenAPI stub, dead DevRoleSwitcher, hard-coded RUN-001 | with B7 |
| B9 | Runbooks: dispatch version drift, journal gaps, payment duplication; mark governance ADRs Accepted | Vault Agent |
| B10 | Session summary at end; re-sync reminder after every push | Standing |
| B11 | Mark DPE score unverified until E13 closes | Vault Agent |
| B12 | Charter: replace 63% with reachability-based score; correct lifecycle and DPE claims | Vault Agent |
| B13 | Charter: record PATCH lifecycle routes bypass the tested RPCs | Vault Agent |
| B14 | ADRs: OWNER removal, onboarding state, inventory ledger RPCs | Vault Agent |

## C. W0 defects and cleanup

| ID | Item | Pri | Status |
|---|---|---|---|
| C1 | PATCH /invoices/:id/cancel bypasses cancel_invoice; paid invoice cancelled, no audit row | P1 | CLOSED (live 2026-10-03: paid-invoice cancel refused, R2); cancel audit row not asserted live |
| C2 | Membership delete: no tenant predicate; self and last-admin removal; tenant left with 0 admins | P1 | CLOSED at DB layer (remove_membership, 41cdebb); concurrency proof open (C80) |
| C3 | /inventory/consume and /adjust: read-then-write on nonexistent column; replace with ledger RPCs | P1 | BLOCKED-BY-SCHEMA (R5) |
| C4 | /tenants/provision: any logged-in user, writes orphan Auth user and ACTIVE tenant, random plan_id, default password | P1 | CLOSED (route disabled; provisioning is provision_tenant RPC) |
| C5 | Login: no throttle, no lockout, failed logins unaudited (FK on all-zero tenant), DB constraint names in 401 body; signup has no email verification | P1 | PARTIAL (R9; throttling untested; failed and successful logins now audited via auth_audit_events (email hash); throttling and verification still OPEN (C81)) |
| C6 | JWT 24h, no revocation | P2 | OPEN |
| C7 | Shop create: 0,0 default; writes nonexistent registry_initialized | P1 | CLOSED (51df546, bbee275: create_shop RPC; precision UNKNOWN, cadence NULL) |
| C8 | Bootstrap placeholders in live tables; UTC and USD defaults | P1 | OPEN |
| C9 | Activation: no readiness gate; client-supplied counters; raw payload in audit | P1 | OPEN |
| C10 | Other unscoped by-id writes: ai_request.updateLog, conversation and archive deletes, aggregateMonthlyUsage | P2 | OPEN |
| C11 | 17 whole-row writes trust caller-stamped tenant_id | P2 | OPEN |
| C12 | 58 header fallbacks (x-tenant-id, x-user-id, x-user-role, body.tenant_id) | P2 | OPEN |
| C13 | payment_service recomputes balance; string-matched errors | P2 | OPEN |
| C14 | set_session_context dead call on every request | P3 | OPEN |
| C15 | Dead code: InvoiceRepository.create, InvoiceLineItemRepository.createMany | P3 | OPEN |
| C16 | GitHub #55: log_event null actor | P2 | OPEN |
| C17 | GitHub #56: GHCR mirror auth.uid() discrepancy | P3 | OPEN |
| C18 | issue_invoice duplicate SKUs raw constraint error | P2 | OPEN |
| C19 | No IN_PROGRESS to PLANNED path; no cancel_dispatch_run RPC | P2 | OPEN |
| C20 | D91 INCOMPLETE_STOPS confirmation; DispatchLineItemRepository grants | P2 | OPEN |
| C21 | Login timing difference for unknown user | P3 | OPEN |
| C24 | Single activation path with readiness gate; suspended_at not cleared on reactivation | P1 | OPEN |
| C25 | 17 phantom-table repositories: migrate or delete; allowlist to zero | P1 | OPEN |
| C26 | GET /invoices/:id/lines reads nonexistent invoice_line_items | P2 | CONFIRMED (R4) |
| C27 | Shop creation not journaled; phone in audit metadata; no unique shop identity | P2 | OPEN |
| C28 | Fixtures: strip BOMs; remove tracked credential and phone fields | P2 | OPEN |
| C29 | Telemetry middleware calls undefined increment_tenant_usage on every request | P2 | OPEN |
| C30 | Plans and entitlements model (plan_id is a random UUID today) | P2 | OPEN |
| C31 | Plan and draft routes: gate; PLANNED-only guard; transactional replace. STAFF wiped a live IN_PROGRESS run | P1 | CLOSED (live 2026-10-03: R6, R14); transactional replace not asserted live |
| C35 | Signup and login impossible on the migrated schema (password_hash; REGISTERED status; OWNER role) | P1 | CLOSED (3528853, d2db7d4, f416ac0) |
| C36 | Signup and provision not atomic: orphan Auth users and tenants | P1 | CLOSED (3528853, d2db7d4, f416ac0) |
| C37 | Column-mismatch remediation per entity (inventory_batches, staff_profiles, dispatch_* , invoices, payments, tenants, skus, tenant_settings, shops, users) | P1 | OPEN |
| C39 | Replace OWNER with ADMIN everywhere; last-admin guard | P1 | CLOSED (3528853, d2db7d4, f416ac0) |
| C40 | tenant_onboarding table and state machine | P1 | OPEN |
| C42 | payments.payment_date filter; column is received_at | P2 | OPEN |
| C43 | dispatch_runs.confidence_score and confidence_components do not exist; use DPE scoring RPC | P2 | OPEN |
| C45 | SKU model: pack size, tax code, uom set (G rejected by CHECK) | P2 | OPEN |
| C46 | Retire dispatch_stops.execution_state and dispatch_assignments.status usage | P2 | OPEN |
| C47 | staff_code as unique per-tenant column | P2 | OPEN |
| C48 | Default-deny route policy table with startup and CI enforcement | P1 | IN PROGRESS (table and tests enforce it; inline requireRole duplicates remain, W0-A residual) |
| C49 | Middleware: ACTIVE membership and ACTIVE user only. INVITED, SUSPENDED, REMOVED and DISABLED users get 200 today | P1 | CLOSED (live 2026-10-03: R11) |
| C50 | Lifecycle routes disabled; operator-only suspend and reactivate. R12 secure only because OWNER cannot exist; fixing C39 would expose self-service reactivation | P1 | CLOSED for self-service reactivation (live 2026-10-03: R12); operator-only path is C50b |
| C51 | One lifecycle route set via governed RPCs; build cancel_dispatch_run. COMPLETED to CANCELLED and PLANNED to COMPLETED accepted today | P1 | CLOSED for containment (live 2026-10-03: R13); governed route set is stage E12 |
| C52 | Lifecycle-path regex skips tenant status checks | P2 | OPEN |
| C54 | Central error handler: 4xx and 5xx return raw DB error text with table and column names | P1 | CONFIRMED (R4, R5, R7, R9) |
| C55 | addMember: role enum; users can be force-added by UUID (invitation semantics) | P2 | OPEN |
| C56 | Audit gaps: destructive actions (draft wipe, invoice cancel) wrote no journal row | P1 | CONFIRMED |
| C70 | Remove Render configuration and references (render.yaml was the only footprint) | P3 | CLOSED (92899f8) |
| C75 | types:check undercounted API-reachable functions: parser end-anchored regex dropped single-line entries; fixed in scripts/lib/parse-generated.mjs with a unit test | P2 | CLOSED (0f3c2f6) |
| C76 | Committed clean-replay helper (npm run db:replay): refuses stack ports, asserts image bootstrap ACLs | P2 | CLOSED (c264f96) |
| C77 | Untrack signup_payload.json and new_shops_verification.json; history NOT rewritten (see F6) | P2 | CLOSED (a470884) |
| C72 | service_role holds full privileges on all public tables; tighten finance and audit tables to SELECT-only | P2 | OPEN (see Decision-Log C72) |
| C73 | Application runs a permanent service_role session (Tier 1); Option C refactor, target 2026-12-15 | P1 | OPEN (ADR-ENG-001) |
| C74 | Migrations forward-only; rollback blocks from the next migration onward | P2 | OPEN |
| C78 | POST /api/shops always 400: ShopRepository.create writes nonexistent registry_initialized (supersedes the BLOCKED-BY-SCHEMA note on C7) | P1 | CLOSED (51df546, bbee275) |
| C79 | No POST /api/skus route and no price-write path | P1 | CLOSED (f4ceac0, cb6f9ee, 29d7f8e) |
| C80 | Concurrency of remove_membership and invoice numbering unproven with two real sessions (d145 TEST2 is structural) | P2 | OPEN |
| C81 | Email verification, signup rate limiting, password reset, invites deferred | P1 | OPEN, HARD GATE before any hosted environment |
| C82 | table-existence conformance CI job non-blocking; types gate pulls postgres-meta from public.ecr.aws (rate-limited once); registry-pull retry landed in 749dc2e, job still non-blocking | P2 | OPEN |
| C83b | Inline requireRole gates duplicate the route-policy table; make the table the single authority | P2 | OPEN |
| C83 | auth_audit_events.email_sha256 is an unsalted sha256; replace with a keyed HMAC (pepper outside the database) and rename the column | P2 | OPEN |
| C84 | Live suite must assert auth_audit_events: hash-only, NULL-tenant, no raw address anywhere | P2 | OPEN |
| C50b | Operator-only suspend and reactivate (no operator identity concept yet; can leave disabled) | P3 | OPEN |
| C85 | scripts/live prints '86 checks' but the assertion-count gate is 160; align the banner with run.mjs | P3 | CLOSED (bbee275) |
| C86 | sku_prices foreign keys are not tenant-composite (sku_id and shop_id reference skus(id) and shops(id) only), so a row can point at another tenant's SKU or shop; add composite FKs using the existing (id, tenant_id) unique constraints | P2 | OPEN |
| C87 | `TenantBootstrapService` seeds a placeholder shop, SKU and staff profile with fake names; its route is disabled, so this is dead code. | P3 | OPEN |
| C88 | Other master-data writes are not governed RPCs: shop PATCH and DELETE (journal written after the write, outside a transaction; DELETE answers 500 with the database message when a foreign key refuses), shop and SKU bulkUpsert, staff. Move them in W2. | P2 | OPEN |
| C89 | The cadence shape is decided: `shops.cadence` is `{"days": [...]}` (Charter D106, shops table v1.0.2; NULL is a deliberate opt-out), which the legacy string form (`daily`) does not meet. `shop_cadence` does not exist, yet `ShopCadenceRepository` and the legacy eligibility, demand and planning services read it, and swallowed errors turn that into empty results. Retired with the TypeScript planner (C107). | P2 | OPEN |
| C90 | `provision_tenant` seeds `tenant_settings` with timezone UTC and currency USD (read from the 6-argument version `20261004011000`; the 7-argument replacement says everything else is unchanged, so confirm). Wrong for the Indian SME market, and currency reaches invoices. | P2 | OPEN |
| C91 | `tests/integration/Isolation.test.ts` line 63 asserts nothing: `expect.fail` sits inside the `try` and the `catch` swallows it. Rewrite it as a direct insert without `tenant_id` that asserts the database's NOT NULL refusal. | P3 | OPEN |
| C92 | Two baselined `TenantBootstrapService` tests fail on stale mocks (staff and SKU return shapes), so the `createViaRpc` assertion added with K1 never runs. Fix the mocks, then lock in the improvements with `test:ratchet --update` and `error-swallow-ratchet --update` (SignupService test fixed; MembershipRepository 6 to 5). Planned inside K2-APP. | P3 | CLOSED (cb6f9ee, 29d7f8e) |
| C93 | SKU model: `sku_code` has no uniqueness although `bulkUpsert` keys on it; `SkuRepository` types `uom` as including G, which the CHECK rejects, and `bulkUpsert` writes a nonexistent `pack_size`; SKU names are unique case-sensitively. Extends C45. | P2 | OPEN |
| C94 | Shops created through the API are not dispatchable: `geo_precision` is UNKNOWN (excluded from clustering, D109) and `cadence` is NULL (a deliberate opt-out, D106). The first plan from a tenant's own data (H14) needs a write path for the decided cadence shape and a location verification path with provenance (H5, H6, H24), which has no design yet. The preview (D151) lists such shops with a reason. Needed for W2. | P1 | OPEN |
| C95 | `tests/billing/d140.sql` and `authz.sql` TEST1 messages carry the literal 18 (functions and grants) while their matrix now holds 21 entries; the counts are labels, not assertions. Derive the number from the matrix. | P3 | OPEN |
| C96 | `ci.yml` cancels an in-progress run when a newer commit is pushed (concurrency with cancel-in-progress), so the first of two quick pushes never completes its CI; the cumulative tree is still verified by the later run. Push once per packet, or wait for CI between pushes. | P3 | OPEN |
| C97 | Legacy lifecycle code writes columns that do not exist (`approved_by_user_id`, `execution_started_at`, `status` on assignments, `execution_state` on stops): `DispatchApprovalService`, `DispatchExecutionService` and their controllers, the lifecycle methods of `DispatchRunController` and `DispatchRunService`, the four PATCH routes, `DispatchRunRepository` `approve`, `startExecution`, `complete`, `cancel` and `updateStatus`, and both `activateByRunId` methods. Orphaned or switched off by policy since E12-A. Delete them in E12-C and lock the ratchet baseline (`dispatch_execution.test.ts` is baselined failing). | P2 | CLOSED (b3d9a84, db7d902) |
| C98 | `DispatchDraftService.saveDraft` inserts `status` and `execution_state` columns that do not exist, so any non-empty plan fails (R14 only exercises an empty one), and `POST /dispatch_runs/:id/plan` runs through it. `dpe_persist_plan` (tested, service_role only, creates the run itself from a hashed preview) has no route. The planner route is a preview-then-persist wrapper over it (W2). | P1 | OPEN |
| C99 | Mutation responses carry no `event_id` (ADR-PHASE1-001), and the stop write relies on natural idempotency instead of an `Idempotency-Key` header. The lifecycle functions return no event id. | P3 | OPEN |
| C100 | No `cancel_dispatch_run`: `DispatchRunRepository.cancel` is a raw status write from any status and releases no reservation. E12-B builds the function (APPROVED to CANCELLED only, which is the transition canon shows, releasing the run's reservations). | P2 | CLOSED (fc3146e, ec3c020) |
| C101 | `settle_dispatch_stop_inventory` returns a DEPLETED batch to ACTIVE only when the reserve reaches exactly zero, so a partial return leaves allocatable stock invisible to the allocator, which selects ACTIVE batches only. | P2 | OPEN |
| C102 | Reservations are not reconciled at override or completion: `allocate_inventory_fifo` is a one-time commit per run, and `override_dispatch_run` and `complete_dispatch_run` never touch reservations. A re-planned version keeps the first version's reservation, and leftover reserved stock is never released. | P1 | OPEN |
| C103 | The lifecycle functions resolve the actor through `dpe_actor_role`, which checks the membership but not `users.status`, so a DISABLED user with an ACTIVE membership passes the database checks (the API middleware blocks disabled users first). Make `dpe_actor_role` require an ACTIVE user, with the full billing suite as the guard. | P2 | OPEN |
| C104 | `dpe_select_eligible_shops` ignores credit holds, which the legacy TypeScript eligibility honoured. Decide whether a shop on credit hold may be planned; if not, exclude it with a reason in the preview. | P2 | OPEN |
| C105 | The planner's stock allocation counted shops that never receive a stop (UNKNOWN geo precision, or a cluster with no staff and vehicle capacity), ordered by shop_id, so they could take stock ahead of routed shops and the stock went to nobody. Reproduced against the real function sources. Fix and the read-only `dpe_preview_plan` are packet V (D151). | P1 | CLOSED (7c74aad) |
| C106 | No write path for plan inputs: shop cadence, shop location with provenance, standing orders (`shop_sku_profiles`) and vehicles have none; staff and inventory batches have only raw routes (C88, C3/E15). Warehouses are not read by the planner. A first plan needs all of these. | P1 | OPEN |
| C107 | The TypeScript planning pipeline duplicates the database planner and is broken: H3 cells against the database grid, a `shop_cadence` table that does not exist, a demand step that throws by design, mock route distances. It spans the eligibility, demand, geo-cluster, staff-assignment and route-generation services, five route groups (about 20 policy entries) and eleven test files. Retire it once the new plan routes land. | P2 | OPEN |
| C108 | Under stock shortage the allocation order is shop_id and ignores `priority_tier`, although the column comment says priority drives drop-order. Canon does not say priority governs stock; decide. | P2 | OPEN |
| C109 | `tests/unit/DispatchRunService.test.ts` is baselined failing: it expects `metadata.dispatch_run_id` where the service sends `entity_id`. Fix the expectation. | P3 | OPEN |
| C110 | Shops already DELIVERED on the active run still count in a re-plan's allocation, shorting the remaining shops. Needs the same exclusion as the stop and line-item steps of `dpe_persist_plan` (D124). | P2 | OPEN |
| C111 | The allocate route answers every failure as 400 with the raw error message (database text reaches the client), uses the untyped client and the legacy inline role check. Give it the error taxonomy and the typed client used by the lifecycle and plan routes; fold into C83b. | P2 | OPEN |
| C112 | Allocation, the confidence score and the stock check read the line items of EVERY plan version of a run, so a re-planned run reserved double. `findByRunId` now takes a required scope: CURRENT reads the run's current version. Golden path: 20 units reserved, not 40. | P1 | CLOSED (d3db13a) |
| C113 | Invoice generation (single and batch) billed every line item of the run: superseded versions and stops that were SKIPPED or FAILED. Scope DELIVERED bills only delivered stops of the current version. Golden path: one shop billed 1000, the skipped shop none. | P1 | CLOSED (d3db13a) |
| C114 | `dpe_persist_plan` could never complete behind PostgREST: Supabase loads pg_safeupdate for the PostgREST role and it refuses an unqualified DELETE (21000), even inside a SECURITY DEFINER function. Every direct-connection test missed it. Fixed with `where true`; `d152` now scans every function in public for an unqualified DELETE or UPDATE. | P1 | CLOSED (070b08b) |
| C115 | `update_dispatch_stop_status` idempotent branch for FAILED reads `failed_reason is distinct from p_failed_reason`, which is inverted: a repeat FAILED with the same reason gets INVALID_TRANSITION and a different reason silently returns the old row. | P3 | OPEN |
| C116 | `FifoAllocationService` sent one demand entry per STOP while `inventory_allocations` holds one row per (run, batch), so two stops buying the same SKU hit `inventory_allocations_run_batch_key` and the allocate route answered 400. Demand is now aggregated per SKU before the allocator. Found by the first golden-path run. | P1 | CLOSED (d3db13a) |
| C117 | `allocate_inventory_fifo` does not aggregate duplicate SKU entries itself, so the application is the only guard against C116. Make the function sum per SKU (a migration plus a billing block) so the database is the guard. | P2 | OPEN |
| C118 | Usage metering was not recorded: the middleware called `increment_tenant_usage` on every request and the function and its table were parked in `migrations_archive`, so every request logged a failure and `GET /api/tenant/usage` could only return an empty object. Restored as `tenant_usage_counters` plus a governed `increment_tenant_usage` (D153): atomic upsert, validated, service_role only, table closed to anon and authenticated. The billable unit and plan limits are NOT decided (Strategy). | P2 | CLOSED (5958a13) |
| C119 | PARTIAL. The cadence half is CLOSED at 89e29c6: `PUT /api/shops/:id/cadence` is the only way to set visit days and `PATCH /api/shops/:id` refuses a cadence. The coordinate half is open: `PATCH` can still change `geo_lat` and `geo_lng` while `geo_precision` keeps its old value, so a moved shop can stay ROOFTOP. Closed by the location setter (WP1). | P2 | PARTIAL (cadence closed at 89e29c6) |
| C120 | `ShopRepository.bulkUpsert` writes the string `'daily'` as cadence and accepts a caller-declared `geo_precision`. The planner lists such shops as CADENCE_UNREADABLE; the import path needs the same validation. | P2 | OPEN |
| C121 | `d140.sql` and `authz.sql` print hardcoded counts (`all 18 functions exist`, `18 grants match intent`) last bumped at 41cdebb while their matrices have grown to 23 and 24 rows. The checks are sound (a revoked grant on a new row fails authz, proven in AA4b) but the labels mislead. Derive the count from the matrix. | P3 | OPEN |
| C122 | Every authenticated request makes its own `increment_tenant_usage` call, so each tenant has one hot counter row. Fine for a pilot; batch in process and flush every few seconds before volume. | P3 | OPEN |
| C123 | The cadence block in `scripts/live/verify.mjs` was inserted one line early and is nested inside the usage block's braces. Behaviour is identical and all 21 checks pass; unnest it the next time that file is edited. | P3 | OPEN |

## D. W1 platform foundation

| ID | Item | Status |
|---|---|---|
| D1 | OpenAPI generated from route schemas; /docs outside production; contract tests | OPEN |
| D2 | /api/v1 versioning; retire duplicate route spellings | OPEN |
| D3 | One error envelope | OPEN |
| D4 | Route-policy ratchet | IN PROGRESS (C48) |
| D5 | Tenant-bound repositories and CI ratchet on the census "none" count | OPEN |
| D6 | Route-to-RPC parity check in CI | OPEN |
| D7 | Correlation ID through logs, journal and RPC calls | OPEN |
| D8 | API acceptance suite on a real PostgREST instance | OPEN |
| D9 | Org, registry and host names in environment variables | OPEN |
| D10 | Column, RPC-argument and CHECK-literal conformance in CI (from the 04D scripts) | OPEN |
| D11 | Fresh-database smoke suite through HTTP: signup, login, me, one create and read per entity | OPEN |

## E. W2 product core

| ID | Item | Pri |
|---|---|---|
| E1 | DPE refinement (confidence fixed 0.60; simple clustering; distance_est_km never computed) | P2 |
| E2 | Routing worker (OSRM), dispatch_route_cache writes | P2 |
| E3 | Async dispatch queue (pg-boss, D41) | P2 |
| E4 | Invoice DRAFT immutability and two-step create/issue | P2 |
| E5 | Server-side tax inside issue_invoice (ADR-FIN-003) | P2 |
| E6 | Idempotency-Key on payments, invoices, delivery status, inventory | P2 |
| E7 | Port docker-compose and Grafana work from the unmerged mindfleet-infra branch | P2 |
| E8 | Phase 2 intelligence layer audit | P3 |
| E9 | Staff-app backend contract review | P2 |
| E10 | Staff-app contract reconciliation (login, route, delivery, proof upload) | P1 |
| E11 | DPE vs TypeScript planner reachability decision | DECIDED (A14) |
| E12 | Wire lifecycle, stop status, cancel_invoice, correct_payment to governed RPCs | P1 |
| E13 | Retire TypeScript planner; wire dpe_persist_plan through the API | P1 |
| E14 | Staff-app backend contract: login (phone OTP via Supabase), route, delivery, proof upload | P1 |
| E15 | Ledger-writing RPCs for receive, adjust, consume; delete TypeScript stock arithmetic | P1 |

## F. W3 governance, observability, compliance

| ID | Item |
|---|---|
| F1 | OpenTelemetry logs, metrics, traces; ops dashboard |
| F2 | event_journal append-only at DB level; hash chain; audit export; honest replay |
| F3 | DPDPA: PII register, retention and erasure per table, consent records, access logging; data residency |
| F4 | AI ethics controls: audit before AI-assisted action; human-in-the-loop default; confidence on every output |
| F5 | Adversarial sweep cadence: inventory, DPE persist, onboarding, auth; add route-to-RPC parity and reachability categories |
| F6 | Full-history secret scan and key rotation before any push to a new account; scrub tracked fixture credential and phone numbers |
| F7 | Rotate committed credential if real; scrub fixture history before migration |

## G. W4 AI tier

| ID | Item |
|---|---|
| G1 | Missing AI tables, tenant-scoped from the first migration |
| G2 | Token ledger on ai_requests; budgets and limits from ai_usage_limits |
| G2b | Delete the 8 fictional AI repositories |
| G3 | Model router with plan gating; prompt registry; idempotent requests |
| G4 | Safety hooks on input and output; abuse detection rebuilt |
| G5 | Conversation layer rebuilt with tenant-scoped deletes; retention job scheduled |
| G6 | Change-set primitive: AI proposes, validators check, policy approves, deterministic APIs commit |
| G7 | Autonomy classes L0, L1, L2 and approval policy |
| G8 | AI never mutates dispatch, inventory or financial state directly |
| G9 | Per-tenant AI cost metering, including onboarding extraction |

## H. W5 onboarding

| ID | Item |
|---|---|
| H1 | Onboarding agent and ingestion (Excel, Tally, register photos, WhatsApp text, voice) |
| H2 | Extraction with per-field confidence and source link |
| H3 | Staging tables, validators, dry-run, row-level errors, idempotent re-upload |
| H4 | Fuzzy matching incl. Tamil and English transliteration |
| H5 | Geocoding behind a provider abstraction; coordinate provenance; low-confidence shops blocked from dispatch |
| H6 | Driver geo-tagging through the staff app, audited |
| H7 | Sandbox and live tenant modes |
| H8 | Tiered readiness gate; partial activation; resumable state machine |
| H9 | Opening-state loaders: stock, per-shop balances, price list |
| H10 | Inspectable defaults |
| H11 | Baseline capture and before/after reporting |
| H12 | Instrumentation: time to first dispatch, support touches, first-run success |
| H13 | GST capture: GSTIN, HSN, state |
| H14 | First dispatch plan from the tenant's own data as the aha moment |
| H15 | Concierge onboarding trial with one real prospect |
| H16 | Extraction proof on real files |
| H17 | CSV templates as fallback |
| H18 | Onboarding acceptance suite on real messy files |
| H19 | Dataset: rename, pseudonymise, keep out of git; synthesise coordinates; edge-case fixtures |
| H20 | AG: collect 5-10 real source samples |
| H21 | SKU model (pack size, HSN, GST rate); canonical cadence schema |
| H22 | Staff-app geo capture and provenance |
| H23 | Canonical cadence schema: DECIDED, {"days":[...]} (Charter D106, shops table v1.0.2), NULL is a deliberate opt-out; the write path is C106 |
| H24 | Coordinate provenance and confidence per shop; block dispatch on low confidence |
| H25 | Owner or contact as its own entity (multi-outlet owners) |

## I. Infra and migration (last)

| ID | Item |
|---|---|
| I1 | Fly.io deployment; hosted verification as the true gate |
| I2 | GitHub migration quintt-mindfleet to quintt-ai to official account as a remote swap |
| I3 | .env management, Dockerfile, CI for Fly |

## J. Frontend and process

| ID | Item |
|---|---|
| J1 | Console and staff-app redesign on the OpenAPI contract |
| J2 | Local DB cleanup: repro tenants, orphan Auth users |
| J3 | Re-run repro suite after each W0 group; keep the scripts as regression tests |

## K. Repair order

1. W0-A: authorization containment (C48, C49, C50, C2, C31, C1, C4, C51 disable-pending).
2. W0-B: conformance gate (D10), then column and table repairs entity by entity (C37, C25, C7, C3/E15).
3. W0-C: identity on Supabase Auth with the fresh-database smoke test (C35, C36, C39, A11) — CLOSED at 4113b2f.
   W0-B4 (hygiene: C70, C75, C76, C77) CLOSED 2026-10-03; W0-C (identity) CLOSED at 4113b2f; W0-A containment closed at `4113b2f` except the C48 duplication (W0-A residual, C83b); W0-B5 closed at `cb6f9ee` (C7, C78, C79, C85; C92 at `29d7f8e`); E12 closed; the planner is on the API, the golden path passes and usage metering works (`7c74aad` to `5958a13`); a shop's visit days are set through a validated RPC (`89e29c6`). The build now targets a pilot-ready product (a distributor can be shown it and onboard itself with real data, and delivery staff run a day from their phones): see the Pilot-Ready Plan, work packages WP0 to WP8 in order. Governance depth, the intelligence layer and plan limits are deferred.
4. W1 contract, W2 product core, W3 compliance, W4 AI, W5 onboarding, frontend, then Fly.io and migration.