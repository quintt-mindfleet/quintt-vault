---
title: "D-2026-10-03 — Identity token verification via JWKS only"
type: decision-log
status: living
version: v1.0.1
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]]"
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-identity-token-verification.md
tags: [decision-log, auth, jwks, jwt, gotrue, distributor-os]
---

# D-2026-10-03 — Identity token verification via JWKS only

## Status

**decided, ratified** (AG alone; Founder-only project, Mano review vacant)

## Context

Supabase Auth (GoTrue) signs access tokens with **ES256** and publishes the public
key at `/auth/v1/.well-known/jwks.json`. Before `d2db7d4` the application held a
`JWT_SECRET`, signed its own HS256 tokens, and verified every token against that
secret; the live-suite harness minted HS256 tokens with it too, so a signing key
reached both the application and its test harness. The project head committed to JWKS-based verification for all three
frames (test, local, hosted) with no shared-signing-key dependency. A signing key
must never reach the application or its test harness.

## Decision

Verify identity tokens via **JWKS only**, fetched from GoTrue's published
endpoint (`jwksUrl` derived from `SUPABASE_URL`). Pin the allowed algorithm to
**ES256** (`algorithms: ['ES256']`, issuer and audience checked, `sub` required to
be a uuid) in `src/lib/authToken.ts`. Remove HS256 and self-signed token
acceptance, and remove `JWT_SECRET` from the application. Pin `jose` as the
verification library. The **anon key** (never the
service-role key) is used on the user-facing password grant.

## Alternatives

- **HS256 shared-secret verification** — rejected: leaks the signing secret into
  the app process; no revocation boundary.
- **Self-signed / offline verification of a fixed key** — rejected: no key rotation,
  no trust anchor to a hosted tenant.

## Consequences

- No signing key in app or harness; live-suite tokens are real GoTrue tokens
  (160 checks, 0 failed at `4113b2f`).
- Pinning ES256 closes algorithm confusion (an HS256 token signed with the EC
  public key as an HMAC secret) and rejects `alg=none`; both are covered in
  `tests/unit/authToken.test.ts`.
- User-facing grant uses the anon key, keeping the service-role key out of that path.

## Correction log

Corrected 2026-10-03 against [[Distributor-OS-Build-State-Register-v0.1]] and commit `d2db7d4`. Decision intent unchanged; v1.0 factual statements corrected:

- GoTrue signs **ES256** (JWKS `alg` checked on the local stack), not HS256. The HS256 tokens were the application's own, signed with a `JWT_SECRET` it held; removed in `d2db7d4`.
- The pinned algorithm is now stated (ES256, with issuer, audience and uuid `sub` checks); `JWT_SECRET` is gone from the application.
- Pinning is credited with closing algorithm confusion and `alg=none`, not downgrade attacks in general.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs decision to verify identity tokens via JWKS only, algorithms pinned, HS256/self-signed removed, anon key on the user-facing password grant. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-10-03 | Factual correction against Build-State-Register-v0.1 and `d2db7d4`: GoTrue signs ES256 (not HS256); the HS256 path was the app's own secret; pinned algorithm and removal of JWT_SECRET stated. | ctopod (Engineering) |
