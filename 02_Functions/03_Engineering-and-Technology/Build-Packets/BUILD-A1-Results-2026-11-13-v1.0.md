---
title: "BUILD-A1 Results — API connection swap to Aurora (the flip), 2026-11-13"
type: build-results
status: final
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[BUILD-A1-api-connection-swap-to-aurora-v1.0]]"
  - "[[BUILD-A1-SOP-A-smoke-account-console-only-v1.0]]"
  - "[[BUILD-RDS-APPLY-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-A1-Results-2026-11-13-v1.0.md"
tags: [build-packet, results, flip, aurora, phase-2]
---

# BUILD-A1 — Results (2026-11-13, evening). **Verdict: PASS — production data plane runs on Aurora.**

The flip is **live and verified**. The API's `DATABASE_URL` now points at Aurora; the hosting
evidence, the catalogue, the identity-plane counts, the corpus counts, and the public-gateway
route all measured green. The one optional replication step (curl-based login) was **waived by
the Founder's call** with audit-log evidence already proving the same auth path.

## The flip, verified (opencode Step 1 — PASS, verbatim facts)

- Env write: `/opt/academy/env/api.env` updated; backup `/opt/academy/env/api.env.bak.20261113122914`
  on the box (the rollback artifact).
- Container recreated (`docker-api-1`), health 200 at `127.0.0.1:8000/health`.
- **Discriminator:** `inet_server_addr() = 172.31.19.77/32` — Aurora's **private IPv4** (per
  SEC-EXPOSE-001, the endpoint resolves privately post-EIP-release). Pre-flip the same probe
  returned the pooler's IPv6 (`2406:da1a:…`). This is the one-truth indicator of the flip.
- `current_database() = academy_production`; **users 45; chunks 1153; programmes 2**.
- Live catalogue via the **public gateway**: `GET https://api.quintt.co.in/v1/programmes` →
  `{count: 2, slugs: [ai_governance, fde]}`. (Route is public by design — posture note below.)
- API error-log scan: **no error lines** (one benign driver notice about pooler-vs-direct).

## The auth side (evidence from the system of record, not our curls)

- SOP-A executed cleanly: smoke user `c8e8b0c7-2f30-4399-8b43-d9daa907ae56`
  (`academy-smoke-001@quintt.ai`) created via Dashboard Auto-confirm at 18:13 IST (GoTrue Admin
  API traffic corroborates — the supported route, not SQL).
- Supabase Auth audit log shows **`auth.token.refreshed` (status 200) for that user at 18:36 IST
  via a Chrome/Mac client** — i.e. the account received a token and *used* a session. JWT
  issuance/validation path: proven by the platform's own ledger.
- The relay-side curl attempts ended in a jq parse error (non-JSON 4xx HTML body under `-sS`;
  the rate-limit streak in the same audit window corroborates) — a **client-side scripting
  failure, not an auth failure**. Per the Founder's judgment, re-running it would spend Phase-2
  hours re-validating a component **the D-lane is about to migrate to Cognito anyway**; waived.

## Doctrines/lessons banked by this run (the vault learned things)

1. **No app-side login route exists at all** — browsers authenticate directly against Supabase
   Auth; the API validates JWTs downstream. The flip therefore touched the *data plane only*;
   auth was out-of-scope by architecture, a fact established mid-run by the route diagnostic.
2. **`academy.quintt.ai` buried** — NXDOMAIN; the "official" host is `learn.quintt.co.in` per
   PRD §3; the API's public host is `api.quintt.co.in`. Packet doctrine: cite canonical docs
   for public URLs, never infer (Founder-caught erratum, recorded in BUILD-A1 v1.1).
3. **Tokens are credentials** — never pasted into the relay (opencode's "send me the token"
   suggestion was overruled; passwords had been correctly firewalled two halts earlier).
4. **`curl -sf`, not `-sS`,** when piping to jq — else HTML error bodies explode the parser
   (the exact failure we saw).
5. **`/v1/programmes` is public** — anonymous 200; consistent with the Pentagon posture scan's
   unauthenticated-discovery line. Noted for the H-lane's eventual auth-posture review.
6. Smoke-user lifecycle: Dashboard Auto-confirm create → (post-soak) dashboard delete + a
   one-line domain cleanup — SOP-A stands as the permanent pattern.

## State left in place

- Aurora serves production reads/writes **now**. Supabase remains the *auth issuer* (until D).
- Rollback artifact `api.env.bak.20261113122914` on the box; measured-rollback drill remains
  available as a *chore* rather than a same-night gate (Founder's waiver).
- `~/.academy-rds-url` consumed-and-removed per packet discipline (tie-off said "removed").
- Smoke account `academy-smoke-001@quintt.ai` exists in Supabase auth (disable/delete in the
  U-lane's 24-h chores).

## N-590 → DONE. What it unlocks

- **N-591** (smoke barrage against RDS): effectively satisfied by this run's flips+probes;
  formally closed when the post-soak health window confirms stability (24-h U-lane check).
- **N-592** (tutor swap): expected **no-op** — the tutor reads chunks through the API, which now
  reads Aurora. A one-probe confirmation run will close it.
- Parallel lanes open: **B** (FDE build), **C** (TTS), **D** (Cognito), **E** (routing/SG),
  with **H** (hardening incl. the PILOT-GATE rows) gated on the system being live — which it
  now is.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial results doc. Verdict PASS: flip live+verified on the private-IPv4 discriminator; auth proven by platform audit log; curl-login step waived by Founder (component migrates to Cognito in D). Six lessons banked. Rollback artifact in place; drill converted to a chore. | AG via session |
