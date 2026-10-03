---
title: Distributor OS Build State Register
type: framework
status: living
version: v0.2.1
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

## Debt

### Open items (provisional IDs; renumber from the highest existing)

- **C78** POST `/api/shops` always 400: `ShopRepository.create` writes nonexistent column
  `registry_initialized` (`shop.routes.ts:105`, `ShopRepository.ts:19`). Supersedes the BLOCKED-BY-SCHEMA
  note on C7.
- **C79** No POST `/api/skus` route; no price-write path. Both pinned as EXPECTED-FAIL in the live suite
  (400 and 404).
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
- **C85** scripts/live prints "86 checks" but the assertion-count gate is 160; align the banner with
  run.mjs. P3.
- **C86** `sku_prices` foreign keys are not tenant-composite (sku_id, shop_id reference `skus(id)` and
  `shops(id)` only): a row can point at another tenant's SKU or shop. Add composite FKs on the existing
  `(id, tenant_id)` unique constraints. P2.

## Next

- **Decided 2026-10-03 (ctopod, ENG-CTOPOD-03); supersedes the earlier ordering.**
  1. W0-B5 thin slice is next. W0-A is behaviourally closed (ground truth above). Its residual, C83b (inline
     `requireRole` duplication), is hygiene with no exposure, so it moves after W0-B5 and E12 and is gated on a
     per-route differential (inline roles against table roles). New routes get a route-policy entry and no
     inline gate.
  2. W0-B5 scope: C78/C7, remove `registry_initialized` everywhere (repository, route, TenantBootstrapService,
     `Shop` type, tests); POST `/api/shops` through ShopService with an event-journal row; coordinates stored
     with `geo_precision` UNKNOWN because the API never records caller-asserted precision (consequence: such
     shops are excluded from DPE clustering until verified, per D109). C79: POST `/api/skus`; price write
     through a governed RPC (explicit actor, service_role only, effective-dated, insert-only, tenant ownership
     of SKU and shop verified inside), ADMIN-only (low confidence; one-line policy change). Policy entry
     before each new route; no DB error text in responses. G6 pins become positive checks and the check
     count changes deliberately in `run.mjs`, the README and the banner (C85).
  3. E12 after W0-B5, with fixtures created through the API.
  4. I0 stays unprovisioned; trigger in [[D-2026-10-03-i0-hosted-staging-deferred]].
  5. C83 (keyed HMAC for `email_sha256`) accepted as debt; C84 pins it live.
- **Next action on resume:** run Packet ENG-CTOPOD-03-H (read-only STEP-0), then the W0-B5 build packet.
- **Closed:** ENG-CTOPOD-02: C70, C75, C76, C77, C35, C36, C39, W0-B4, W0-C; C2/C4 status-closed at DB layer;
  C5 audit gap closed (throttling and verification still open). ENG-CTOPOD-03: C1, C31, C49, C50
  (self-service reactivation) and C51 (containment) closed at behaviour level on live evidence; C48 remains
  IN PROGRESS (duplication only).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-10-03 | Birth. Tracked counterpart of ENG-CTOPOD-02 session recap; captures build state, verdicts, open debt, and next action at `4113b2f` / `bb38b7a`. | Anand Ganesan (Founder & MD) |
| v0.2 | 2026-10-03 | Ground truth (`4113b2f`) recorded; C83/C84/C85/C50b added; I0 deferred to a four-part trigger (decision entry in the Decision Log); old C83 renumbered C83b (inline requireRole residue, folded into C48). | ctopod (Engineering) |
| v0.2.1 | 2026-10-03 | Replaced the v0.2 ground-truth block, which misstated several live results; restated Next and the closed list; C82 retry noted; C86 added. | ctopod (Engineering) |
