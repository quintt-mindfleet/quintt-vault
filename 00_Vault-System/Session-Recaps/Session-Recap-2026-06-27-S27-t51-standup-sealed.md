---
type: session-recap
status: locked
version: v1.0
session_id: S-27
date: 2026-06-27
stage: 3 (Development)
phase: Phase-5 / T-5.1 standup
predecessor: S-26
headline: T-5.1 standup SEALED — full inference + governance chain LIVE in Mumbai, proven by a real authed tutoring turn that correctly ABSTAINED on empty corpus
---

# RESUME-HERE
(c1)+(c2) sealed. Four-app chain live + proven on hosted Fly Mumbai (ap-south-1), private-only, by a real authed tutoring turn returning a correct `abstain` (0 chunks → refused → escalated). Next: (1) secret-audit for placeholder leakage across api secrets, (2) push commits, (3) (a) formalization — Supabase-front-door / GAP-11 / half-2 (Path A), (4) R34 corpus seeding (hosted DB schema-only, empty). None blocks; start at secret-audit.

# CODE HEADs (volatile)
- edu-os-api       fd55dd0   (c1 deploy artifacts; deployed healthy 2 machines bom)
- edu-os-tutor     0562568   (c1 artifacts + LITELLM_DEFAULT_MODEL fix + array-fix; development branch)
- edu-os-infra     e8e49f2   (c2 artifacts + flycast/mem/key fixes + litellm dummy-key)
- edu-os-platform  40b8466   (unchanged)
- edu-os-frontend  6ca2048   (unchanged)
Push owed: infra a4f67c5..e8e49f2, tutor session commits, api fd55dd0. Only infra a4f67c5 confirmed pushed mid-session.

# COMPLETED (T-5.1)
## (c1) APP TIER api+tutor → Fly Mumbai — SEALED
- Dockerfiles+fly.tomls authored, locally build-verified (api 335MB tsc-clean, tutor 548MB tsx-baked), committed, deployed.
- api fd55dd0: multistage tsc→dist→node, HTTP /health check, NODE_ENV=production. Booted clean — RS256-required-in-prod throw did NOT fire (fresh keypair landed, digest-matched tutor public). 2 machines healthy.
- tutor 0562568: tsx-runtime, TCP check (not LLM-coupled /health), LITELLM_DEFAULT_MODEL=tutor-default. Private-only.
- Fresh G1 RS256 keypair (~/edu-os-g1-*.pem) across api(priv+pub)+tutor(pub) — first matched handshake on hosted. GAP-10 resolved.
- Both: public IPs released, private flycast IPs allocated.

## (c2) INFERENCE TIER — hardened
- embed+litellm healthy Mumbai, private-only, flycast-routable.
- litellm gained own private flycast IP (fdaa:...::5) — was only a caller before; tutor needed it by name.

## CAPSTONE — live tutoring turn — PROVEN
- Real G1 token (local-minted, deployed key, contract-matched claims) → /v1/tutor/turn → STATUS 200:
  decision=abstain, reason="Insufficient evidence: retrieved 0 chunks, required 2", escalation_triggered=true, model=tutor-default, latency_ms=344
- Moat invariant LIVE: refused to fabricate on empty curriculum; abstained+escalated. Empty-corpus correct abstention = strongest grounding-gate proof.
- Chain: api-mint-G1 → tutor-verify-RS256 → litellm.flycast(master-key) → embed.flycast(768) → vector search → abstention guard → escalation. All ap-south-1, private.

# DECISION LEDGER
- Deploy target = Fly Mumbai app tier too (R33 §6 Render deviation; uniform-residency).
- Fresh RS256 keypair not reuse (api .env keys commented → ephemeral fallback; no matched pair existed). Reversed initial "reuse" call on the .env read.
- Commerce env omitted from deployed secrets, code untouched (Stage-4 disposition preserved).
- tutor TCP check not HTTP /health (avoids litellm-coupling liveness flap).
- Path B (G1-inward) before Path A (Supabase front-door) for turn proof — cleaner isolation. Path A owed.
- tenant_id = throwaway UUID (hosted DB schema-only, zero seed). Content-rich turn deferred to R34.

# LESSONS (Tier-1, for R36 @ Phase-5 gate)
1. PLACEHOLDER SECRET NEVER SUBSTITUTED — `LITELLM_API_KEY='<LITELLM_MASTER_KEY>'` literal placeholder set; `secrets list` showed "Deployed" (looked fine). THE blocker, masqueraded as no_db_connection. LESSON: verify secret VALUES (digest-check len/first6/last4), not just existence.
2. litellm no_db_connection 400 = red herring for "unrecognized auth key" (the placeholder). Don't trust error strings; diff working-vs-failing calls.
3. WRONG HYPOTHESIS string-vs-array — repro disproved (bare string returned 768-vec); array-fix 0562568 committed on wrong theory (harmless, valid spec, NOT the fix). LESSON: don't prestage a fix conditional on a test the executor may race past; wait for result then author.
4. [[services]] no-ports ≠ Flycast-routable (S-26 reconfirm): port-defined + no-public-IP = internal-only.
5. litellm needed its OWN flycast IP — every app called-by-name over flycast needs its own private flycast IP even if it already calls others.
6. api RS256 hard-throws in prod (jwt.ts:36-40, no ephemeral fallback) — fail-closed governance guard; feed key or no boot.
7. tutor LITELLM_DEFAULT_MODEL hard-throws (read directly in provider, not env.ts — missed in discovery). Discovery via env.ts misses direct-process.env reads in service files.
8. fly deploy interactive IP prompt — answer NO for internal-only services (Yes → $2/mo public IPs).

# CARRIED / OWED (none blocks next)
- Secret-audit: confirm api DATABASE_URL/SUPABASE_JWT_SECRET got real values (turn didn't exercise api secrets).
- Push infra/tutor/api commits.
- Rotate litellm master key (exposed repeatedly).
- (a) formalization — Path A: Supabase-session → api /v1/tutor/relay → JWKS front-door (GAP-11 / T-1.4b half-2).
- R34 corpus seeding (hosted DB schema-only).
- tutor development→main reconcile.
- Carried S-26/25: R26/R27 counsel; GAP-6/23/25/27/31; controller-500 reds; Bedrock bearer rotation; R29 amendments.
- Brain owed @ Phase-5 gate: R33 status flips (T-5.1), R36 Tier-2 (all Fly lessons).
