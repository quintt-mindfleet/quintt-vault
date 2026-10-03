---
title: Distributor OS Build State Register
type: framework
status: living
version: v0.1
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
- Inline `requireRole` gates still duplicate the route-policy table; make the table the single authority.
- **I0** hosted staging project not provisioned. AG actions: `gh auth setup-git`; CA review of GST;
  rename MYLK; flag pricing story to Strategy (A8).

## Next

- **Next action on resume:** decide W0-B5 thin slice (fix `shop` insert, add POST `/api/skus` with price,
  extend live suite) versus E12 directly (dispatch lifecycle via governed RPCs). Brain recommendation:
  W0-B5 thin slice, then E12. Also decide whether to create I0 now.
- **Closed this session:** C70, C75, C76, C77, C35, C36, C39, W0-B4, W0-C; C2/C4 status-closed at DB
  layer; C5 audit gap closed (throttling/verification still open).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-10-03 | Birth. Tracked counterpart of ENG-CTOPOD-02 session recap; captures build state, verdicts, open debt, and next action at `4113b2f` / `bb38b7a`. | Anand Ganesan (Founder & MD) |