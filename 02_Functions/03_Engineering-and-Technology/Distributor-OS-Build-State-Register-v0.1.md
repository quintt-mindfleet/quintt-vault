---
title: Distributor OS Build State Register
type: framework
status: living
version: v0.3
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Build-Backlog-v0.1]]"
  - "[[Distributor-OS-Technical-Status-v1.0]]"
  - "[[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Distributor-OS-Build-State-Register-v0.1.md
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

## Debt

### Open items (provisional IDs; renumber from the highest existing)

- **C79** No POST `/api/skus` route and no price-write path. The `create_sku` and `set_sku_price` RPCs
  landed in `f4ceac0` (d149); the routes, policy entries and live checks are K2-APP. The live suite still
  pins the missing route as EXPECTED-FAIL (404).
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
- **C89** `shop_cadence` does not exist, yet `ShopCadenceRepository` and the eligibility, demand and
  planning services read it, and swallowed errors turn that into empty results. `shops.cadence` is jsonb
  with no decided shape (H23). P2.
- **C90** `provision_tenant` seeds `tenant_settings` with timezone UTC and currency USD (read from the
  6-argument version `20261004011000`; the 7-argument replacement says everything else is unchanged, so
  confirm). Wrong for the Indian SME market, and currency reaches invoices. P2.
- **C91** `tests/integration/Isolation.test.ts` line 63 asserts nothing: `expect.fail` sits inside the `try`
  and the `catch` swallows it. Rewrite it as a direct insert without `tenant_id` that asserts the database's
  NOT NULL refusal. P3.
- **C92** Two baselined `TenantBootstrapService` tests fail on stale mocks (staff and SKU return shapes), so
  the `createViaRpc` assertion added with K1 never runs. Fix the mocks, then lock in the improvements with
  `test:ratchet --update` and `error-swallow-ratchet --update` (SignupService test fixed;
  MembershipRepository 6 to 5). Planned inside K2-APP. P3.
- **C93** SKU model: `sku_code` has no uniqueness although `bulkUpsert` keys on it; `SkuRepository` types
  `uom` as including G, which the CHECK rejects, and `bulkUpsert` writes a nonexistent `pack_size`; SKU
  names are unique case-sensitively. Extends C45. P2.
- **C94** Shops created through the API are not dispatchable: `geo_precision` is UNKNOWN (excluded from
  clustering, D109) and `cadence` is NULL (manual-only, D106). The first plan from a tenant's own data (H14)
  needs the verification path (H5, H6, H24) and the cadence shape (H23). How the eligibility service treats
  a NULL cadence is unverified. Needed for W2. P1.
- **C95** `tests/billing/d140.sql` and `authz.sql` TEST1 messages carry the literal 18 (functions and
  grants) while their matrix now holds 21 entries; the counts are labels, not assertions. Derive the number
  from the matrix. P3.

## Next

- **Decided (ctopod, ENG-CTOPOD-03).**
  1. K2-APP is next: three SKU and price routes with policy entries, `SkuService`, strict schemas, deletion of the
     direct-insert `SkuRepository.create`, 35 live checks (171 to 205), the two stale bootstrap tests repaired, and the
     ratchet improvements locked in a separate commit.
  2. E12 follows K2-APP. Its live checks seed dispatch runs by SQL, as the suite does today; the planner flow is W2.
  3. The W0-A residual (C83b) follows E12, gated on a per-route differential.
  4. I0 stays unprovisioned; trigger in [[D-2026-10-03-i0-hosted-staging-deferred]].
  5. C83 (keyed HMAC for `email_sha256`) accepted; C84 pins it live.
  6. Shops and SKUs are written through governed RPCs: [[D-2026-10-03-shop-create-via-rpc]],
     [[D-2026-10-03-sku-and-price-governed-writes]]. Open risk C94: API-created shops are not dispatchable yet.
- **Next action on resume:** run Packet ENG-CTOPOD-03-K2-APP (it is saved under /Users/ag/ctopod-packets).
- **Closed:** ENG-CTOPOD-02: C70, C75, C76, C77, C35, C36, C39, W0-B4, W0-C; C2/C4 status-closed at DB layer; C5 audit gap closed
  (throttling and verification still open). ENG-CTOPOD-03: C1, C31, C49, C50 (self-service reactivation) and C51 (containment) at
  behaviour level; C7, C78 and C85 closed at `bbee275`. C48 remains IN PROGRESS (duplication only).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-10-03 | Birth. Tracked counterpart of ENG-CTOPOD-02 session recap; captures build state, verdicts, open debt, and next action at `4113b2f` / `bb38b7a`. | Anand Ganesan (Founder & MD) |
| v0.2 | 2026-10-03 | Ground truth (`4113b2f`) recorded; C83/C84/C85/C50b added; I0 deferred to a four-part trigger (decision entry in the Decision Log); old C83 renumbered C83b (inline requireRole residue, folded into C48). | ctopod (Engineering) |
| v0.2.1 | 2026-10-03 | Replaced the v0.2 ground-truth block, which misstated several live results; restated Next and the closed list; C82 retry noted; C86 added. | ctopod (Engineering) |
| v0.3 | 2026-10-03 | Build state at `f4ceac0` recorded (K1 and K2-DB); C7, C78, C85 closed; C79 in progress; C87-C95 added; Next restated; two decision entries linked. | ctopod (Engineering) |
