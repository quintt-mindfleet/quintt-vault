---
type: session-recap
status: locked
version: v1.0
session_id: S-28
date: 2026-06-27
stage: 3 (Development)
phase: Phase-5 (T-5.1 carries — Path A auth-seam proof)
predecessor: S-27
headline: Path A auth seam PROVEN live in Mumbai (GAP-11 / T-1.4b half-2 CLOSED) — real Supabase ES256 user token drove JWKS-verify → tenant-context → G1-mint → live tutor turn → DB-refused audit; G2 governance gate demonstrated live. Secret-audit caught+fixed SUPABASE_JWT_SECRET placeholder. api/tutor/infra commits pushed.
---

# RESUME-HERE
Path A proven (GAP-11 / T-1.4b half-2 CLOSED at Tier-1). Window banked at a clean boundary; nothing in flight; trees clean; all owed commits pushed. NEXT major arc = R34 corpus seeding — but FIRST a readiness check: does lesson-ingestion design exist in the vault, or must R34/R35 amendment be authored first (VAULT track)? Tier-2 clean-200 AND T-5.1's MV-refresh-worker limb BOTH ride R34 (a `tenants` row must exist before content seeds under it). Optional quick wins, none blocking: litellm master-key rotation (any 200 turn re-proves), SUPABASE_JWT_SECRET env.ts strip. Brain owed @ Phase-5 gate: R33 T-5.1 status flips + R36 Tier-2.

# CODE HEADs (volatile — UNCHANGED from S-27; now remote-backed)
- edu-os-api       fd55dd0   (pushed 55416ae..fd55dd0 → origin/main)
- edu-os-tutor     0562568   (pushed cc1da85..0562568 → origin/development)
- edu-os-infra     e8e49f2   (pushed a4f67c5..e8e49f2 → origin/main)
- edu-os-platform  40b8466   (unchanged, not pushed this window)
- edu-os-frontend  6ca2048   (unchanged)
No code authored this window. Local-only invariant crossed at T-5.1 standup (S-27); repos now durably remote-backed at quintt-mindfleet/edu-os-*.

# HOSTED STATE CHANGES (persist; not commits)
- edu-os-api SUPABASE_JWT_SECRET: placeholder → fresh 64-char random (openssl rand -hex 32). Machines rolled to VERSION 2, bom, passing. NOT the real Supabase secret (prod rejects HS256).
- Supabase hosted (qniqpsjebxeiahpgswcn) auth.users: test user provisioned — email patha-proof@edu-os.test, sub 9e4a5648-3bc4-4c5b-9c44-11eb52815e01, app_metadata.tenant_id db123b0f-6792-4e62-bdda-267bceb40b2c (service-role-set), email pre-confirmed. Reusable for Tier-2; no matching `tenants` row exists (zero-seed).

# COMPLETED this window
## Secret-audit (four-app surface) — DONE
- Method: Fly digest cross-check matrix (digests hash the VALUE → matching digests prove value-equality at zero exposure) + non-exposing value-probe (ssh `node -e` printing only len + placeholder-marker booleans).
- CLEAN seams: litellm key digest-matches tutor LITELLM_API_KEY == litellm LITELLM_MASTER_KEY (32eb7b23); G1 keypair digest-matches api JWT_RS256_PUBLIC == tutor G1_JWT_PUBLIC (2e284d3e); DATABASE_URL clean-by-transitivity (8876e68e, api==tutor, exercised by the S-27 turn); embed = ZERO credential surface (baked weights, network-identity auth).
- CAUGHT: SUPABASE_JWT_SECRET len=21 placeholder=true = literal `<SUPABASE_JWT_SECRET>` (21 chars). The lesson-1 trap — `fly secrets list` showed "Deployed". Caught BEFORE Path A → vindicates audit-first.
- FIXED: fresh random set; re-probe confirmed len=64 placeholder=false; api healthy post-roll.

## Pushes — DONE
- infra a4f67c5..e8e49f2 (main), tutor cc1da85..0562568 (development — reconcile stays deferred), api 55416ae..fd55dd0 (main). All trees clean, even with origin. Clean push boundary.

## Path A proof (GAP-11 / T-1.4b half-2) — PROVEN GREEN, end-to-end
- Provisioned hosted test user with app_metadata.tenant_id via service-role admin API (one call good for both tiers).
- Acquired real ES256 session token (password grant + anon key). Validated BY CONSTRUCTION against every auth.ts gate: alg=ES256, kid=58fd6c2d… (matches live JWKS), iss=…/auth/v1 (in acceptedIssuers), aud=authenticated, tenant_id+sub present.
- Fired at api /v1/tutor/relay over a fly-proxy private-net tunnel (8080:3000).
- Result: HTTP 500 AUDIT_FAILURE — logs prove the FULL chain executed: JWKS fetched+verified ("Key not found in cache. Fetching JWKS…", kid 58fd6c2d) → rls tenant-context → G1 mint → tutor_turn_start (user 9e4a5648) → live tutor turn → audit write refused by DB FK (code 23503, "Key (tenant_id)=(db123b0f…) is not present in table tenants", in append_audit_log SECURITY DEFINER). Auth seam GREEN four stages before the stop.
- GOVERNANCE GATE DEMONSTRATED LIVE (G2 audit-before-respond, relay.ts:85-128): answer withheld ("response withheld per governance policy"); out-of-band system_errors write attempted on a fresh connection (also 23503-refused — phantom tenant); founder alert fired (no webhook → log only). "The database makes it impossible" shown at the RESPONSE layer on the real-user path. Stronger DD artifact than a happy-path 200.
- Tier-1 (auth seam, no tenant row) PROVEN. Tier-2 (clean 200) needs a `tenants` row matching the token's tenant_id → rides R34.

# DECISION LEDGER
- SUPABASE_JWT_SECRET fix = fresh random, NOT the real Supabase secret. Rationale: prod rejects HS256 (auth.ts:84) so the real value is never needed; random satisfies the zod .min(1) boot-gate AND converts a known-guessable-string landmine to unguessable → fail-closed even if the HS256 path ever reactivated. Structural strip (env.ts prod-conditional-optional, remove from prod surface) homed to terminal-deploy-prep.
- Key rotations (litellm master + Bedrock Mantle bearer) DEFERRED to a coordinated R34 window. Both private-only (flycast 6PN — not externally reachable; in-session exposure was to logs, not internet) → neither a live external hole. Bedrock re-prove requires a GENERATING turn (needs corpus). Batch both + one generating-turn re-prove = less churn than two redeploys.
- Path A proven at Tier-1; Tier-2 clean-200 rides R34 (tenant must exist before corpus seeds under it). Same boundary as MV-refresh-worker limb of T-5.1.
- Banking boundary chosen over pressing into R34. R34 corpus seeding likely trips the VAULT track (lesson-template / ingestion-grain design gap unauthored) → it's an amendment arc, not a quick seed; better as its own window with fresh budget. (Lessons: don't push the heaviest remaining task at session tail.)
- Test user provisioned WITH app_metadata.tenant_id from creation — one call serves both tiers.

# LESSONS (Tier-1, for R36 @ Phase-5 gate)
1. DIGEST CROSS-CHECK = free value-equality proof. Fly secret digests hash the value; matching digests across apps prove identical secrets without ever exposing them. Cleared three seams at zero exposure.
2. `fly secrets list` shows "Deployed" for a placeholder — only a VALUE-probe (len + placeholder-marker booleans via ssh node -e) catches lesson-1-class leakage. Existence ≠ correctness. (Reinforces S-27 lesson 1.)
3. zsh history-expansion eats `!` even inside double-quoted -d payloads → "event not found", and interrupted multi-line pastes interleave into garbage. FIX: base64-encode the script to ONE line (pure alphanumerics — nothing for zsh to expand), decode-to-file, run. Reproducible + DD-auditable. Standing pattern for any node -e / special-char payload on zsh.
4. The `_len` sanity check on exported secrets (svc_len/anon_len) catches placeholder-paste AND truncated-paste before a phantom remote error. Real Supabase keys are 200+; a 19-27 char len = the placeholder text got pasted. Saved a debug cycle.
5. `fly proxy LOCAL:REMOTE` — REMOTE must be the app's internal_port (read fly.toml; don't assume). api listens on 3000 (internal_port=3000; server.ts binds env.PORT). Proxying to :8080 → reset → curl HTTP_STATUS=000. `000` = no-HTTP-response (transport), NEVER an auth signal.
6. A 500-AUDIT_FAILURE is a DEEPER auth proof than a 403. Reaching the G2 catch (relay.ts:123) requires auth + rls + validateBody + G1-mint + tutor-turn ALL passed. Status-code-ladder reasoning: each middleware rung returns a distinct code, so the code you GET tells you exactly how far the request travelled — use it as a positional proof, not just pass/fail.
7. The relay zod UUID schema enforces RFC version/variant nibbles ([1-8] version, [89ab] variant). A naive 1111-1111-… dummy fails validation (variant nibble wrong). Use a real v4 (version=4, variant∈{8,9,a,b}) for relay test bodies.

# CARRIED / OWED (none blocks next window)
- NEW GAP candidate (→ terminal-deploy-prep): system_errors carries the same tenant_id FK to `tenants`, so the out-of-band error sink CANNOT capture errors for malformed/unprovisioned-tenant requests (it 23503s too). A real seeded tenant makes it moot for the demo; structural fix = system_errors.tenant_id nullable OR a sentinel system-tenant. Hardening item, register-gap-worthy.
- R34 corpus seeding — remaining major arc; home for Tier-2 clean-200 + T-5.1 MV-refresh-worker limb. Likely needs an R34/R35 vault amendment first (lesson template / ingestion-grain — long-lead-open).
- litellm-master + Bedrock-bearer rotation → coordinated R34 window.
- SUPABASE_JWT_SECRET env.ts structural strip → terminal-deploy-prep.
- Hosted test user persists (patha-proof@edu-os.test) — reusable for Tier-2; keep or delete per preference.
- S-26 recap vault-presence: did NOT surface in project-knowledge searches this window (S-25 and S-27 did). Confirm synced or backfill. (Carried from S-27/memory.)
- Carried S-27/26/25: R26/R27 counsel sign-off; GAP-6/23/25/27/31; controller-500 standing reds (GAP-35/36 class); R29 amendments (concept_progress + assessment_items.section_ref pin; compliance_assessments inconclusive-state); tutor development→main reconcile.
- Brain owed @ Phase-5 gate: R33 status flips (T-5.1 rows — incl. Path-A-proven evidence + the Fly-Mumbai-not-Render deviation delta recorded in the status cell, DOD unrewritten); R36 Tier-2 consolidation (all S-26/27/28 Fly/deploy/secret-audit/Path-A lessons).
