---
title: Distributor OS Build State Register
type: framework
status: living
version: v0.8
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Build-Backlog-v0.1]]"
  - "[[Distributor-OS-Technical-Status-v1.0]]"
  - "[[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/Distributor-OS/Distributor-OS-Build-State-Register-v0.1.md
tags: [framework, distributor-os, build-state, engineering, w0-c]
---

# Distributor OS Build State Register

> A synced-window register so any resumed session starts from the same committed state. Mirrors the
> Session-Summaries entry for ENG-CTOPOD-02; it is the tracked, queryable counterpart to that untracked
> recap. Same State / Debt / Next sections; deliberate duplication for resume fidelity.

## State

### Repos and heads

- `mindfleet-core-api`, branch `build/local`: origin == HEAD == `4113b2f` (clean). Hashes this session:
  `c264f96` replay helper (C76) · `0f3c2f6` types-parser fix (C75) · `a470884` fixtures untracked (C77) ·
  `92899f8` Render removed (C70) · `3528853` FK + provision_tenant · `41cdebb` remove_membership ·
  `d2db7d4` JWKS auth + signup/login · `f416ac0` signup lifecycle · `749dc2e` audit + F1–F4 ·
  `4113b2f` G6 live smoke.
- Vault: `quintt-vault` HEAD `bb38b7a` (ADR-ENG-001 Option C accepted as working decision; C73 target
  2026-12-15). This register's commit follows it.
- CI: run `37116502038` (`4113b2f`) green, 5/5. Conformance job is report-only; once failed only on a
  registry rate limit (`public.ecr.aws`).
- Local: Supabase stack `distributor-os` on 55322, API 55321. No `mf-replay-*` containers should be
  running. API on 3100 stopped.

### Verified at `4113b2f`

- Billing suite: 20 blocks, 189 assertions (images 17.6.1.136 and .155); suite-level leak guard 0→0 on
  five tables.
- Live suite: 160 checks, 0 failed (real GoTrue tokens; no signing key in app or harness).
- `types:check` passes on clean replay containers (26 tables, 1 view, 34 API-reachable functions). On the
  local stack it reports 28 vs 34 because the stack's default privileges for `postgres`/`public` functions
  grant only `postgres`; not a defect — CI uses the replay image.

### Ground truth at `4113b2f`

Source: ENG-CTOPOD-03-C, 2026-10-03. `npm run live:w0a` on the local stack: 160 checks, 0 failed, assertion-count guard 160. R9b is informational: 30 failed logins, all 401, all audited in `event_journal`. Also read: `route-policy.ts`, `tenantContextMiddleware.ts` and every `requireRole` call site. The Build Backlog W0-A status labels predate `d2db7d4` and `f416ac0`; this table supersedes them. Vault HEAD when this section was first written: `1df1640`.

| Item | Live evidence | Status |
|---|---|---|
| C1 | R2: cancel of a fully paid invoice answers 409 `CANCELLATION_REJECTED`; status stays ISSUED | CLOSED; audit row on cancel not asserted live |
| C31 | R6: STAFF plan on an IN_PROGRESS run 403. R14: STAFF draft 403; ADMIN draft over an IN_PROGRESS run 409 `RUN_NOT_PLANNED`; no data changed | CLOSED; transactional replace not asserted live |
| C49 | R11: INVITED, SUSPENDED and REMOVED memberships 403; DISABLED user 403 | CLOSED |
| C50 | R12: tenant activate, suspend and archive answer 404; ADMIN onboarding-activate on a SUSPENDED tenant 400; STAFF 403 | CLOSED for self-service reactivation; operator-only path is C50b |
| C51 | R13: PATCH cancel, complete, approve and start answer 404; run status unchanged | CLOSED for containment; governed route set is E12 |
| C48 | R10b: of the 35 routes that carried no role gate before Group 1, STAFF reaches 0 (403 x19, 404 x16). Policy table (public, roles, disabled) enforced at registration and per request; `route-policy.test.ts` 16 passed | IN PROGRESS: duplication only (C83b) |

Inline `requireRole` call sites measured 2026-10-03: 35 across 19 route files (7 plugin-wide `addHook`, 28 route-level). They run after the policy table and can only narrow it, so they are not an exposure. Removing one can widen access wherever the table allows a role the inline gate refuses (C83b).

Not asserted by the live suite: `auth_audit_events` rows (R9b counts `event_journal` only), the audit row on invoice cancel, transactional plan replace. Each live run truncates 20 public tables and deletes every auth user on the local stack, so the local database holds no durable fixtures.

### Build state at `f4ceac0` (ENG-CTOPOD-03: K1 and K2-DB)

`mindfleet-core-api` `build/local`: origin == HEAD == `f4ceac0`, clean. This supersedes the head line above. Commits: `51df546` (create_shop RPC, migration `20261004050000`, billing block d148), `bbee275` (POST /api/shops through create_shop; `ShopRepository.create` and every reference to the nonexistent `registry_initialized` column removed; live-suite G6 shop half asserted positively) and `f4ceac0` (create_sku and set_sku_price RPCs, migration `20261004060000`, billing block d149, the `sku` journal vocabulary). CI runs `37124828881`, `37126145004` and `37127531895` all completed success.

| Check | Result |
|---|---|
| Billing suite, both image tags (17.6.1.136, 17.6.1.155) | 22 blocks, 220 assertions, leak guard 0 to 0 on all five tables |
| Live suite | 171 checks, 0 failed; SKU creation still an EXPECTED-FAIL pin (404) until K2-APP |
| Generated types | 37 API-reachable functions; types:check passes on both images |
| Ratchets | untyped 35 of 35 (6 typed); error-swallow 1 below baseline; tests 9 failing against a baseline of 10 |

POST /api/shops: strict body (name, address, phone, geo_lat and geo_lng together or not at all; unknown keys refused); ADMIN or MANAGER, bound to the tenant in the database; the row and its ShopCreated journal row in one transaction; geo_precision always UNKNOWN; cadence NULL; stable codes, never database text. SKU and price RPCs (not yet routed): create_sku by ADMIN or MANAGER (uom L, ML, KG or PCS; name unique per tenant, case-sensitive); set_sku_price by ADMIN only (price greater than 0, at most 10000000, at most 4 decimals; effective date today or later in UTC; insert-only; SKU and shop must belong to the tenant; the journal row carries the previous price for the scope). Decisions: [[D-2026-10-03-shop-create-via-rpc]] and [[D-2026-10-03-sku-and-price-governed-writes]].

### Build state at `29d7f8e` (ENG-CTOPOD-03: K2-APP)

`mindfleet-core-api` `build/local`: origin == HEAD == `29d7f8e`, clean. This supersedes the `f4ceac0` subsection above. Commits: `cb6f9ee` (POST /api/skus and POST and GET /api/skus/:sku_id/prices through `create_sku` and `set_sku_price`; `SkuService` and strict schemas; the direct-insert `SkuRepository.create` deleted; policy table 121 entries; live-suite SKU and price checks; the two stale bootstrap tests repaired) and `29d7f8e` (ratchet baselines lowered). CI: run `37141121887` on `29d7f8e` completed success; the run on `cb6f9ee` was cancelled by the workflow's concurrency setting (C96), and the later run covers the same tree plus two baseline files.

| Check | Result |
|---|---|
| Live suite | 205 checks, 0 failed (was 171); no creation gap remains in G6 |
| Billing suite | 22 blocks, 220 assertions (unchanged by these commits) |
| Ratchets | untyped 35 of 35 (6 typed); error-swallow 32 with baseline 32; tests 7 failing with baseline 7 (was 10) |
| Route policy table | 121 entries: GET /api/skus/:sku_id/prices (adminManager), POST /api/skus (adminManager), POST /api/skus/:sku_id/prices (admin) |

W0-B5 is closed: a tenant can create its shops, SKUs and prices through governed paths. Not yet possible through the API: a dispatchable plan from those shops (C94, C89), the dispatch lifecycle routes (E12), and inventory writes by RPC (C3, E15).

### Build state at `89e29c6` (ENG-CTOPOD-03: the cadence setter)

`mindfleet-core-api` `build/local`: origin == HEAD == `89e29c6`, clean. CI run `37486593647` completed success. This supersedes the `5958a13` subsection below. A shop's visit days can now be set only through `PUT /api/shops/:id/cadence`; `PATCH /api/shops/:id` refuses a cadence.

| Commit | What it did |
|---|---|
| `89e29c6` | D154: `set_shop_cadence` RPC (validated days stored in week order, ACTIVE ADMIN or MANAGER actor, journal row only when the value changes); `PUT /api/shops/:id/cadence`; PATCH refuses a cadence; billing block `d154`; 13 schema and 8 service unit tests; 21 live checks |

| Check | Result |
|---|---|
| Live suite | 355 checks, 0 failed |
| Billing suite | 27 blocks, 271 assertions on both image tags |
| Types | 41 API-reachable functions, 27 tables |
| Route policy table | 116 entries |
| Ratchets | unchanged: untyped 35 of 35 (8 typed); error-swallow 32 with baseline 32; tests 6 failing with baseline 6 |

Direction change recorded the same day: the build now targets a pilot-ready product. See [[Distributor-OS-Pilot-Ready-Plan-v0.1]] and [[D-2026-10-06-pilot-ready-product-first]]. Governance depth, the intelligence layer and plan-limit enforcement are deferred.

### Build state at `5958a13` (ENG-CTOPOD-03: planner routes, golden path and usage metering)

`mindfleet-core-api` `build/local`: origin == HEAD == `5958a13`, clean. CI run `37472232387` completed success. This supersedes the `db7d902` subsection below. A tenant's plan can be previewed and persisted through the API, one live scenario drives the whole loop to a paid invoice, and API requests are now counted per tenant.

| Commit | What it did |
|---|---|
| `7c74aad` | D151: stock allocation serves only shops that will receive a stop (C105); read-only `dpe_preview_plan`; billing block `d151` |
| `070b08b` | D152: `dpe_persist_plan` works behind PostgREST (C114); billing block `d152` scans every function in `public` for an unqualified DELETE or UPDATE |
| `84116a0` | POST /api/dispatch_plans/preview and POST /api/dispatch_plans (ADMIN or MANAGER; stale preview 409, wrong version 409, run not PLANNED 409); 30 live checks |
| `d3db13a` | Line items scoped to the run's current version, bills only DELIVERED stops, demand aggregated per SKU (C112, C113, C116); 29-check golden path |
| `5958a13` | D153: `tenant_usage_counters` and a governed `increment_tenant_usage` restore usage metering (C118); billing block `d153`; 4 live checks |

| Check | Result |
|---|---|
| Live suite | 334 checks, 0 failed |
| Billing suite | 26 blocks, 259 assertions on both image tags |
| Types | 40 API-reachable functions, 27 tables |
| Route policy table | 115 entries, 21 disabled |
| Ratchets | untyped 35 of 35 (8 typed); error-swallow 32 with baseline 32; tests 6 failing with baseline 6 |

The golden path (plan, re-plan, approve, allocate, start, deliver one stop, skip the other, complete, invoice, pay) asserts stock, reservation, ledger, billing and journal at each stage. Decision: [[D-2026-10-06-current-plan-scoping-and-the-golden-path]].

Not yet possible: a plan from a tenant's own data (no governed write path for cadence, standing orders, vehicles or verified location, C106); any UI on the new contract; hosted verification; GST; plan limits, because the billable unit is not decided (Strategy).

### Build state at `db7d902` (ENG-CTOPOD-03: E12 closed)

`mindfleet-core-api` `build/local`: origin == HEAD == `db7d902`, clean. CI run `37277511256` completed success. This supersedes the `3468e54` subsection below. E12 is closed: the lifecycle runs through the governed functions (`3468e54`), a run can be cancelled with its reservations released (`fc3146e`, `ec3c020`), and the legacy lifecycle code is gone (`b3d9a84`, `db7d902`).

| Commit | What it did |
|---|---|
| `fc3146e` | `cancel_dispatch_run`: ADMIN or MANAGER, APPROVED to CANCELLED only, refused when a stop has left PENDING, releases every unresolved reservation, `InventoryReturned` ledger rows, idempotent. Billing suite 23 blocks, 234 assertions on both image tags; types 38 functions. |
| `ec3c020` | POST /api/dispatch_runs/:id/cancel; `findByDate` ignores CANCELLED so a cancelled run frees its date. Live suite 271 checks. |
| `b3d9a84` | Deleted the legacy approval and execution services, controllers, tests and report; test baseline 7 to 6. |
| `db7d902` | Removed the eight PATCH lifecycle routes, their handlers and five run-repository methods and both `activateByRunId` methods. |

| Check | Result |
|---|---|
| Live suite | 271 checks, 0 failed |
| Route policy table | 113 entries, 21 disabled |
| Ratchets | untyped 35 of 35 (7 typed); error-swallow 32 with baseline 32; tests 6 failing with baseline 6 |

Not yet possible: a plan from a tenant's own data. The planner is the database engine (D106 to D112, D124); its allocation counts shops that never get a stop (C105), it has no preview, and its inputs have no write path (C106). Decision: [[D-2026-10-05-planner-is-the-database-engine]].

### Build state at `3468e54` (ENG-CTOPOD-03: E12-A)

`mindfleet-core-api` `build/local`: origin == HEAD == `3468e54`, clean. This supersedes the `29d7f8e` subsection above. Commit `3468e54` serves the dispatch lifecycle through the governed RPCs: POST /api/dispatch_runs/:dispatch_run_id/{approve,start,complete,override} (ADMIN or MANAGER; `expected_version` or `base_version`; 409 VERSION_MISMATCH, INVALID_TRANSITION or INCOMPLETE_STOPS; tenant-safe 404) and POST /api/deliveries/:dispatch_stop_id/status (STAFF only, on the caller's own assignment, version-pinned, idempotent). The legacy approval and execution route files are deleted and their three disabled policy entries now point at the new handlers. CI run `37155431922` completed success.

| Check | Result |
|---|---|
| Live suite | 251 checks, 0 failed (was 205); 46 lifecycle checks, including the staff stop write and a stale write after an override |
| Route policy table | 120 entries (new: `staffOnly` policy, the override route and the deliveries route; three hyphenated disabled entries removed); 29 disabled |
| Ratchets | untyped 35 of 35 (7 typed); error-swallow 32 with baseline 32; tests 7 failing with baseline 7 |
| Billing suite | 22 blocks, 220 assertions (unchanged) |

Not yet possible through the API: cancelling an approved run (E12-B), a plan from a tenant's own data (C98, C94, C89), and inventory writes by RPC (C3, E15). Decision: [[D-2026-10-03-dispatch-lifecycle-routes]].

## Debt

### Open items (provisional IDs; renumber from the highest existing)

- **C80** Concurrency of `remove_membership` and invoice numbering not proven with two real sessions
  (d145 TEST2 is structural).
- **C81** Email verification, signup rate limiting, password reset, invites: deferred; **HARD GATE**
  before any hosted environment.
- **C82** Conformance CI job still non-blocking; the `postgres-meta` pull from `public.ecr.aws` now
  retries (landed in `749dc2e`).
- **F6** Full-history secret scan: `signup_payload.json` and `new_shops_verification.json` remain in
  history from `e578518`. Treat as exposed.
- **C72** service_role grants; **C73** runtime posture (Tier 1, 2026-12-15); **C74** forward-only
  migrations (rollback blocks from the next migration).
- **C83b** Inline `requireRole` gates still duplicate the route-policy table; make the table the single authority.
- **I0** hosted staging project not provisioned. AG actions: `gh auth setup-git`; CA review of GST;
  rename MYLK; flag pricing story to Strategy (A8).
- **C83** auth_audit_events.email_sha256 is an unsalted sha256; replace with a keyed HMAC
  (pepper outside the database) and rename the column. P2.
- **C84** Live suite must assert auth_audit_events: hash-only, NULL-tenant, no raw address anywhere. P2.
- **C50b** Operator-only suspend and reactivate (no operator identity concept yet; can leave disabled). P3.
- **C86** `sku_prices` foreign keys are not tenant-composite (sku_id, shop_id reference `skus(id)` and
  `shops(id)` only): a row can point at another tenant's SKU or shop. Add composite FKs on the existing
  `(id, tenant_id)` unique constraints. P2.
- **C87** `TenantBootstrapService` seeds a placeholder shop, SKU and staff profile with fake names; its
  route is disabled, so this is dead code. P3.
- **C88** Other master-data writes are not governed RPCs: shop PATCH and DELETE (journal written after the
  write, outside a transaction; DELETE answers 500 with the database message when a foreign key refuses),
  shop and SKU bulkUpsert, staff. Move them in W2. P2.
- **C89** The cadence shape is decided: `shops.cadence` is `{"days": [...]}` (Charter D106, shops table
  v1.0.2; NULL is a deliberate opt-out), which the legacy string form (`daily`) does not meet.
  `shop_cadence` does not exist, yet `ShopCadenceRepository` and the legacy eligibility, demand and planning
  services read it, and swallowed errors turn that into empty results. Retired with the TypeScript planner
  (C107). P2.
- **C90** `provision_tenant` seeds `tenant_settings` with timezone UTC and currency USD (read from the
  6-argument version `20261004011000`; the 7-argument replacement says everything else is unchanged, so
  confirm). Wrong for the Indian SME market, and currency reaches invoices. P2.
- **C91** `tests/integration/Isolation.test.ts` line 63 asserts nothing: `expect.fail` sits inside the `try`
  and the `catch` swallows it. Rewrite it as a direct insert without `tenant_id` that asserts the database's
  NOT NULL refusal. P3.
- **C93** SKU model: `sku_code` has no uniqueness although `bulkUpsert` keys on it; `SkuRepository` types
  `uom` as including G, which the CHECK rejects, and `bulkUpsert` writes a nonexistent `pack_size`; SKU
  names are unique case-sensitively. Extends C45. P2.
- **C94** Shops created through the API are not dispatchable: `geo_precision` is UNKNOWN (excluded from
  clustering, D109) and `cadence` is NULL (a deliberate opt-out, D106). The first plan from a tenant's own
  data (H14) needs a write path for the decided cadence shape and a location verification path with
  provenance (H5, H6, H24), which has no design yet. The preview (D151) lists such shops with a reason.
  Needed for W2. P1.
- **C95** `tests/billing/d140.sql` and `authz.sql` TEST1 messages carry the literal 18 (functions and
  grants) while their matrix now holds 21 entries; the counts are labels, not assertions. Derive the number
  from the matrix. P3.
- **C96** `ci.yml` cancels an in-progress run when a newer commit is pushed (concurrency with cancel-in-
  progress), so the first of two quick pushes never completes its CI; the cumulative tree is still verified
  by the later run. Push once per packet, or wait for CI between pushes. P3.
- **C97** Legacy lifecycle code writes columns that do not exist (`approved_by_user_id`,
  `execution_started_at`, `status` on assignments, `execution_state` on stops): `DispatchApprovalService`,
  `DispatchExecutionService` and their controllers, the lifecycle methods of `DispatchRunController` and
  `DispatchRunService`, the four PATCH routes, `DispatchRunRepository` `approve`, `startExecution`,
  `complete`, `cancel` and `updateStatus`, and both `activateByRunId` methods. Orphaned or switched off by
  policy since E12-A. Delete them in E12-C and lock the ratchet baseline (`dispatch_execution.test.ts` is
  baselined failing). P2, CLOSED at b3d9a84 and db7d902.
- **C98** `DispatchDraftService.saveDraft` inserts `status` and `execution_state` columns that do not exist,
  so any non-empty plan fails (R14 only exercises an empty one), and `POST /dispatch_runs/:id/plan` runs
  through it. `dpe_persist_plan` (tested, service_role only, creates the run itself from a hashed preview)
  has no route. The planner route is a preview-then-persist wrapper over it (W2). P1.
- **C99** Mutation responses carry no `event_id` (ADR-PHASE1-001), and the stop write relies on natural
  idempotency instead of an `Idempotency-Key` header. The lifecycle functions return no event id. P3.
- **C100** No `cancel_dispatch_run`: `DispatchRunRepository.cancel` is a raw status write from any status
  and releases no reservation. E12-B builds the function (APPROVED to CANCELLED only, which is the
  transition canon shows, releasing the run's reservations). P2, CLOSED at fc3146e and ec3c020.
- **C101** `settle_dispatch_stop_inventory` returns a DEPLETED batch to ACTIVE only when the reserve reaches
  exactly zero, so a partial return leaves allocatable stock invisible to the allocator, which selects
  ACTIVE batches only. P2.
- **C102** Reservations are not reconciled at override or completion: `allocate_inventory_fifo` is a one-
  time commit per run, and `override_dispatch_run` and `complete_dispatch_run` never touch reservations. A
  re-planned version keeps the first version's reservation, and leftover reserved stock is never released.
  P1.
- **C103** The lifecycle functions resolve the actor through `dpe_actor_role`, which checks the membership
  but not `users.status`, so a DISABLED user with an ACTIVE membership passes the database checks (the API
  middleware blocks disabled users first). Make `dpe_actor_role` require an ACTIVE user, with the full
  billing suite as the guard. P2.
- **C104** `dpe_select_eligible_shops` ignores credit holds, which the legacy TypeScript eligibility
  honoured. Decide whether a shop on credit hold may be planned; if not, exclude it with a reason in the
  preview. P2.
- **C105** The planner's stock allocation counted shops that never receive a stop (UNKNOWN geo precision, or
  a cluster with no staff and vehicle capacity), ordered by shop_id, so they could take stock ahead of
  routed shops and the stock went to nobody. Reproduced against the real function sources. Fix and the read-
  only `dpe_preview_plan` are packet V (D151). P1, CLOSED at 7c74aad.
- **C106** No write path for plan inputs: shop cadence, shop location with provenance, standing orders
  (`shop_sku_profiles`) and vehicles have none; staff and inventory batches have only raw routes (C88,
  C3/E15). Warehouses are not read by the planner. A first plan needs all of these. P1.
- **C107** The TypeScript planning pipeline duplicates the database planner and is broken: H3 cells against
  the database grid, a `shop_cadence` table that does not exist, a demand step that throws by design, mock
  route distances. It spans the eligibility, demand, geo-cluster, staff-assignment and route-generation
  services, five route groups (about 20 policy entries) and eleven test files. Retire it once the new plan
  routes land. P2.
- **C108** Under stock shortage the allocation order is shop_id and ignores `priority_tier`, although the
  column comment says priority drives drop-order. Canon does not say priority governs stock; decide. P2.
- **C109** `tests/unit/DispatchRunService.test.ts` is baselined failing: it expects
  `metadata.dispatch_run_id` where the service sends `entity_id`. Fix the expectation. P3.
- **C110** Shops already DELIVERED on the active run still count in a re-plan's allocation, shorting the
  remaining shops. Needs the same exclusion as the stop and line-item steps of `dpe_persist_plan` (D124).
  P2.
- **C111** The allocate route answers every failure as 400 with the raw error message (database text reaches
  the client), uses the untyped client and the legacy inline role check. Give it the error taxonomy and the
  typed client used by the lifecycle and plan routes; fold into C83b. P2.
- **C112** Allocation, the confidence score and the stock check read the line items of EVERY plan version of
  a run, so a re-planned run reserved double. `findByRunId` now takes a required scope: CURRENT reads the
  run's current version. Golden path: 20 units reserved, not 40. P1, CLOSED at d3db13a.
- **C113** Invoice generation (single and batch) billed every line item of the run: superseded versions and
  stops that were SKIPPED or FAILED. Scope DELIVERED bills only delivered stops of the current version.
  Golden path: one shop billed 1000, the skipped shop none. P1, CLOSED at d3db13a.
- **C114** `dpe_persist_plan` could never complete behind PostgREST: Supabase loads pg_safeupdate for the
  PostgREST role and it refuses an unqualified DELETE (21000), even inside a SECURITY DEFINER function.
  Every direct-connection test missed it. Fixed with `where true`; `d152` now scans every function in public
  for an unqualified DELETE or UPDATE. P1, CLOSED at 070b08b.
- **C115** `update_dispatch_stop_status` idempotent branch for FAILED reads `failed_reason is distinct from
  p_failed_reason`, which is inverted: a repeat FAILED with the same reason gets INVALID_TRANSITION and a
  different reason silently returns the old row. P3.
- **C116** `FifoAllocationService` sent one demand entry per STOP while `inventory_allocations` holds one
  row per (run, batch), so two stops buying the same SKU hit `inventory_allocations_run_batch_key` and the
  allocate route answered 400. Demand is now aggregated per SKU before the allocator. Found by the first
  golden-path run. P1, CLOSED at d3db13a.
- **C117** `allocate_inventory_fifo` does not aggregate duplicate SKU entries itself, so the application is
  the only guard against C116. Make the function sum per SKU (a migration plus a billing block) so the
  database is the guard. P2.
- **C118** Usage metering was not recorded: the middleware called `increment_tenant_usage` on every request
  and the function and its table were parked in `migrations_archive`, so every request logged a failure and
  `GET /api/tenant/usage` could only return an empty object. Restored as `tenant_usage_counters` plus a
  governed `increment_tenant_usage` (D153): atomic upsert, validated, service_role only, table closed to
  anon and authenticated. The billable unit and plan limits are NOT decided (Strategy). P2, CLOSED at
  5958a13.
- **C119** PARTIAL. The cadence half is CLOSED at 89e29c6: `PUT /api/shops/:id/cadence` is the only way to
  set visit days and `PATCH /api/shops/:id` refuses a cadence. The coordinate half is open: `PATCH` can
  still change `geo_lat` and `geo_lng` while `geo_precision` keeps its old value, so a moved shop can stay
  ROOFTOP. Closed by the location setter (WP1). P2, PARTIAL.
- **C120** `ShopRepository.bulkUpsert` writes the string `'daily'` as cadence and accepts a caller-declared
  `geo_precision`. The planner lists such shops as CADENCE_UNREADABLE; the import path needs the same
  validation. P2.
- **C121** `d140.sql` and `authz.sql` print hardcoded counts (`all 18 functions exist`, `18 grants match
  intent`) last bumped at 41cdebb while their matrices have grown to 23 and 24 rows. The checks are sound (a
  revoked grant on a new row fails authz, proven in AA4b) but the labels mislead. Derive the count from the
  matrix. P3.
- **C122** Every authenticated request makes its own `increment_tenant_usage` call, so each tenant has one
  hot counter row. Fine for a pilot; batch in process and flush every few seconds before volume. P3.
- **C123** The cadence block in `scripts/live/verify.mjs` was inserted one line early and is nested inside
  the usage block's braces. Behaviour is identical and all 21 checks pass; unnest it the next time that file
  is edited. P3.

## Next

- **Decided (AG, 2026-10-06).** The build now targets a *pilot-ready product*: a new distributor can be shown it and can onboard itself with real data, and delivery staff can run a day from their phones. No pilot customer exists (MYLK is no longer a client); clients are approached once the product is ready. Plan: [[Distributor-OS-Pilot-Ready-Plan-v0.1]]. Decision: [[D-2026-10-06-pilot-ready-product-first]].
- **Work packages in order (ctopod).** WP0 contract and gaps discovery; WP1 planner inputs (location with provenance, standing orders, vehicles); WP2 inventory-off mode; WP3 staff collections and manager-confirmed handover; WP4 Excel import with preview and confirm; WP5 staff phone app; WP6 manager console; WP7 hosting and operations; WP8 pilot kit. Everything else is Later.
- **Process (ctopod).** Risk-tiered gates: [[D-2026-10-06-right-sized-gates]].
- **For Strategy.** [[P-2026-10-06-core-reset-and-pricing-unit]]: canon proposal covering the core promise, the ICP, the staff-financial policy, optional inventory and the billable unit.
- **Next action on resume:** WP0, the read-only contract and gaps discovery packet.
- **Closed:** ENG-CTOPOD-02: C70, C75, C76, C77, C35, C36, C39, W0-B4, W0-C; C2/C4 status-closed at DB layer; C5 audit gap closed
  (throttling and verification still open). ENG-CTOPOD-03: C1, C31, C49, C50 (self-service reactivation) and C51 (containment) at
  behaviour level; C7, C78, C79 and C85 closed (`bbee275`, `cb6f9ee`); C92 closed (`29d7f8e`); E12 closed (`3468e54`, `fc3146e`, `ec3c020`,
  `b3d9a84`, `db7d902`), which closes C97 and C100; C105 (`7c74aad`), C114 (`070b08b`), C112, C113 and C116 (`d3db13a`), C118 (`5958a13`), the cadence half of C119 (`89e29c6`). C48 remains IN PROGRESS (duplication only).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-10-03 | Birth. Tracked counterpart of ENG-CTOPOD-02 session recap; captures build state, verdicts, open debt, and next action at `4113b2f` / `bb38b7a`. | Anand Ganesan (Founder & MD) |
| v0.2 | 2026-10-03 | Ground truth (`4113b2f`) recorded; C83/C84/C85/C50b added; I0 deferred to a four-part trigger (decision entry in the Decision Log); old C83 renumbered C83b (inline requireRole residue, folded into C48). | ctopod (Engineering) |
| v0.2.1 | 2026-10-03 | Replaced the v0.2 ground-truth block, which misstated several live results; restated Next and the closed list; C82 retry noted; C86 added. | ctopod (Engineering) |
| v0.3 | 2026-10-03 | Build state at `f4ceac0` recorded (K1 and K2-DB); C7, C78, C85 closed; C79 in progress; C87-C95 added; Next restated; two decision entries linked. | ctopod (Engineering) |
| v0.4 | 2026-10-03 | Build state at `29d7f8e` recorded (K2-APP); C79 and C92 closed; C96 added; Next restated to E12 STEP-0. | ctopod (Engineering) |
| v0.5 | 2026-10-03 | Build state at `3468e54` recorded (E12-A); C97-C103 added; Next restated to E12-B; decision entry linked. | ctopod (Engineering) |
| v0.6 | 2026-10-05 | E12 closed at `db7d902`; C97 and C100 closed; C89 and C94 corrected (the cadence shape is decided by D106); C104-C110 added; Next restated to packet V and the plan routes; planner decision linked. | ctopod (Engineering) |
| v0.7 | 2026-10-06 | Build state at `5958a13` recorded (planner routes, safeupdate guard, current-plan scoping, golden path, usage metering); C105, C112, C113, C114, C116, C118 closed; C111, C115, C117, C119 to C122 added; Next restated to the input write RPCs and the billable-unit proposal; decision linked. | ctopod (Engineering) |
| v0.8 | 2026-10-06 | Build state at `89e29c6` recorded (the cadence setter); the cadence half of C119 closed, C123 added; direction change to a pilot-ready product recorded with the plan, two decisions and a proposal to Strategy; Next restated to work packages WP0 to WP8. | ctopod (Engineering) |
