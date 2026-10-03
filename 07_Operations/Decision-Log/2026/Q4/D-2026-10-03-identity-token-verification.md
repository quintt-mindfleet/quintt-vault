---
title: "D-2026-10-03 — Identity token verification via JWKS only"
type: decision-log
status: living
version: v1.0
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

Supabase Auth (GoTrue) issues HS256 tokens under a project-level secret, and the
application previously accepted self-signed and HS256-verified tokens as the only
identity path. The project head committed to JWKS-based verification for all three
frames (test, local, hosted) with no shared-signing-key dependency. A signing key
must never reach the application or its test harness.

## Decision

Verify identity tokens via **JWKS only**, fetched under an explicit public-key
verification path. Pin the allowed algorithms. Remove HS256 and self-signed token
acceptance. Pin `jose` as the verification library. The **anon key** (never the
service-role key) is used on the user-facing password grant.

## Alternatives

- **HS256 shared-secret verification** — rejected: leaks the signing secret into
  the app process; no revocation boundary.
- **Self-signed / offline verification of a fixed key** — rejected: no key rotation,
  no trust anchor to a hosted tenant.

## Consequences

- No signing key in app or harness; live-suite tokens are real GoTrue tokens
  (160 checks, 0 failed at `4113b2f`).
- Pinned algorithms reject downgrade attacks.
- User-facing grant uses the anon key, keeping the service-role key out of that path.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs decision to verify identity tokens via JWKS only, algorithms pinned, HS256/self-signed removed, anon key on the user-facing password grant. | Anand Ganesan (Founder & MD) |