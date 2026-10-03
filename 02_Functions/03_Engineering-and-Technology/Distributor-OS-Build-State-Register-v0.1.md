---
title: Distributor OS Build State Register
type: framework
status: living
version: v0.2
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

> Decided 2026-10-03 (ctopod, ENG-CTOPOD-03) from the live suite: `npm run live:w0a` = 160 checks, 0
> failed, assertion-count guard 160 (R9b informational: 30 failed logins, all 401, all audited in
> `event_journal`; no build and no repo access mutations were attempted).
>
> Vault HEAD at this update was `1df1640` (the four D-2026-10-03 auth decision entries corrected).
> The Build Backlog W0-A status labels predate `d2db7d4` and `f416ac0`; this table supersedes them.
> Rows closed at the DB or behaviour level but needing a second, networked look before remove:

- **C1** CLOSED. Requested cancel on a paid invoice refused, 409 `CANCELLATION_REJECTED`, status stays
  ISSUED; the cancel audit row is asserted only by the unit test, not live.
- **C31** CLOSED. Two live verifications: unknown role → 403 (R6); STAFF over a run `IN_PROGRESS` → 409
  `RUN_NOT_PLANNED` (R14); writing process is not asserted live.
- **C49** CLOSED. R11 live: INVITED, SUSPENDED, REMOVED, DISABLED all 403.
- **C50** CLOSED for self-service. R12 live: OWNER cannot exist, so self-service reactivation cannot be
  reached; the governed path is E12 (see C51); operator-only suspend/reactivate is C50b.
- **C51** CLOSED for containment. R13 live: all lifecycle routes disabled except `activate`; governed
  lifecycle is stage E12.
- **C48** IN PROGRESS. Policy table and its tests enforce default-deny; inline `requireRole` hooks
  remain (`shop.routes.ts:16`, `dispatch_run.routes.ts:17`) — duplication only, no enforcement gap.
- **F1** (auth header) BLOCKED-BY-SCHEMA until C81 is implemented and the JWKS param is gone.
- **C82** not re-run; CI report-only flag stands.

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
- **C82** Conformance CI job still non-blocking; types gate depends on pulling `postgres-meta` from
  `public.ecr.aws` (rate-limited once); add retry or mirror to GHCR.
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

## Next

- **Decided 2026-10-03 (ctopod, ENG-CTOPOD-03):** next action is W0-B5 thin slice, then E12.
- W0-A containment closed at `4113b2f` except the C48 duplication (W0-A residual); remove the inline
  requireRole hooks so the route-policy table is the single authority. Mechanical, its own packet/commit.
- W0-B5 thin slice: fix C78 (shop insert), add POST /api/skus, price-write path matching the sku_prices
  schema (per shop/SKU in the seed; to confirm), extend the live suite and change the 160 count in
  run.mjs and README deliberately. Policy-table entry before each new route.
- E12 after W0-B5 with fixtures created through the API, not the seed.
- I0 stays unprovisioned; trigger in [[D-2026-10-03-i0-hosted-staging-deferred]].
- C83 (keyed HMAC for `email_sha256`) accepted as debt; see C84 for the live checks that pin it.
- **Next action on resume:** run Packet ENG-CTOPOD-03-D (read-only STEP-0), then dedupe and W0-B5 build
  packets.
- **Closed this session:** C1, C31, C49, C50 (self-service reactivation), C51 at behaviour level on live
  evidence; C48 closed as duplication-only. W0-A containment closed; W0-B5 next (C7/C78, C79; C3/E15
  only if coupled).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-10-03 | Birth. Tracked counterpart of ENG-CTOPOD-02 session recap; captures build state, verdicts, open debt, and next action at `4113b2f` / `bb38b7a`. | Anand Ganesan (Founder & MD) |
| v0.2 | 2026-10-03 | Ground truth (`4113b2f`) recorded; C83/C84/C85/C50b added; I0 deferred to a four-part trigger (decision entry in the Decision Log); old C83 renumbered C83b (inline requireRole residue, folded into C48). | ctopod (Engineering) |
