---
type: session-recap
session_id: S-33
date: 2026-06-28
stage: 3 (Development)
phase: Phase-5 (T-5.1 carries — Mumbai converge + capstone close + DB-password rotation; no phase gate)
predecessor: S-32
status: locked
version: v1.0
owner: Anand Ganesan (Founder & MD)
classification: Internal
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"
  - "[[Session-Recap-2026-06-28-S32-full-corpus-parser-arc-local-reseed]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-06-28-S33-mumbai-converge-capstone-close-db-rotation.md
tags: [session-recap, edu-os, stage-3, phase-5, mumbai-converge, capstone, answer-when-grounded, tier2-clean-200, db-rotation, r34]
---

Per-window operative payload. R33 owns plan/status (no row flips — no phase gate). R36 owns build-provenance. This recap owns the live ledger + decisions + resume pointer. Recap overrides memory on any volatile-state conflict.

1. RESUME-HERE (next window opener)
The capstone is CLOSED. Both halves of the grounding gate are now proven live on hosted Mumbai: refuse-when-thin (S-26) + answer-when-grounded (this window). The hosted corpus is the clean full 381. The DB-password exposure is rotated + reproven. What remains is capture and gate-owed vault work — no build risk left in this arc.
Next action — three, in order:

CAPTURE THE EVIDENCE FIRST. Save the capstone turn JSON verbatim into the proof/evidence lane — audit_ref, decision:answer, the 5 citations (§13.3/§14.1.1/§14.2/§14.4/§11.10.5), similarity_scores (top 0.836), latency_ms 8418. This is the single most demonstrable government-DD artifact in the build; it lives only in this chat's tool output until written down. First thing, before anything else.
Phase-5 gate vault work (when a gate fires): R33 T-5.1 status flips + R36 Tier-2 consolidation S-26→S-33. Deliberately NOT done this window (fatigue boundary). See §9.
Optional: Boolean-algebra second grounded turn — belt-and-suspenders demo example, NOT proof (capstone closed on C++ alone).

In flight / paused: none — window banked clean. No code changes this window (all work was hosted-DB + Fly-secrets + Supabase-auth ops, zero commits).
NOT to be done: do NOT re-route corpus embedding to hosted embedder (standing ×3 rejection holds). Do NOT treat litellm-master/Bedrock-bearer rotation as urgent — separate exposures, NOT re-exposed this session, coordinated R34 window.
2. HEADs at close

No code commits this window. All HEADs unchanged from S-32 close: platform b9f2ec0 · tutor f634f8d · api fd55dd0 · infra e8e49f2 · frontend 6ca2048.
Hosted Mumbai (qniqpsjebxeiahpgswcn): NOW CLEAN FULL CORPUS — converged this window from contaminated S-30 68-chunk → clean 381. Tenant db123b0f: curriculum_sources=1, chapters=18, sections=346, concepts=346, chunks=381, dims=768, §2.9.9=1. Local and hosted now match.
New hosted state: test user capstone-demo@edu-os.test (auth uid/sub 13790b09-de67-4fd6-aad2-b94dd3d3132d, app_metadata.tenant_id=db123b0f, fixture pw CapstoneDemo2026!); public.users row for that uid. DB password ROTATED (new pw in .env.hosted + api/tutor Fly secrets; old 0hoCo5WJencxmpdT dead).

3. The Mumbai converge — 68→381, atomic, verified
STEP-0 read-the-bytes on seed_hosted.ts (sha 93816f5…) confirmed safe wiring BEFORE authorizing destructive: source hardcoded local (read-only SELECT), dest HOSTED_DB_URL env-only (no hardcoded creds), DELETE block on hosted client h only, single connect()'d client, in-tx parity + vector-integrity gate before COMMIT, fail-closed ROLLBACK on any assertion/exception. Dry-run baseline read (gated behind founder go + runtime URL) captured the before-picture: 2 ch / 0 concepts / 68 contaminated chunks. Then the destructive run: cleared 68/0/62/2/1 → copied 18/346/346/381 → all parity OK → vector-integrity dims=768 self_dist=0 OK → COMMIT. Post-converge independent read confirmed 381 / §2.9.9=1. The furniture-contamination fix (S-31) propagated to hosted.
4. The capstone — answer-when-grounded, CLOSED
Built the real-user auth path to a clean-200 grounded turn, resolving every FK first via read-the-bytes discovery:

session_id = freeform correlation UUID, NOT FK-validated (no sessions row needed).
The real prerequisite: audit_log.user_id → users (hard FK) + the relay deriving tenant from app_metadata.tenant_id. Dashboard "Add user" form does NOT set tenant_id → stamped via direct auth.users SQL UPDATE (chose pg-wire over legacy service-role key to avoid fresh exposure of a key S-31 deferred rotating) + provisioned public.users row (uid = auth sub).
Auth wrinkles cleared: invalid_credentials → diagnosed as pw mismatch (user confirmed + has_pw via read, not guessing) → set deterministic fixture pw via crypt(..., gen_salt('bf')) (proved pgcrypto live on Mumbai).
The turn: POST /v1/tutor/relay, query "What is a class in C++…" → decision:"answer", 10 chunks retrieved / 5 cited (§13.3, §14.1.1, §14.2, §14.4, §11.10.5), similarity top 0.836 (cited set 0.79–0.84, all > COSINE_FLOOR 0.75), audit_ref present, clean 200, latency 8418ms.

This is the artifact S-26 was missing. Refuse-when-thin (S-26) + answer-when-grounded (now) = full grounding-gate DD set, live, in-region, private-net. Also closes S-28's Tier-2 clean-200 "rides R34" carry — the audit write succeeded because the public.users FK resolved (vs S-28's 23503 on a tenant-less throwaway).
5. DB-password rotation — closed + reproven
Triggered because the rotated Mumbai pw was re-exposed repeatedly in-transcript (the password was typed inline for every hosted read). Old pw dead the moment Supabase reset → security objective met immediately. Restoring Fly function took several mechanical iterations (see §6 lesson): the failure was 28P01 password authentication failed for user "postgres" — the value pushed to Fly secrets ≠ the value that connects (derivation/quoting drift), NOT a wrong password. Fix that worked: prove the exact $NEW_URL variable connects (VAR CONNECTS OK) + fingerprint (len 110) → push that same variable to api + tutor → verify turn returned a fresh audit_ref 2b45eb04… + decision:answer. New password now correct on every DB-touching rung (api RLS, tutor retrieval, audit write). .env.hosted direct-form URL authenticates as bare postgres — confirmed api wants exactly that string.
6. Decisions & Ratifications

Read-the-bytes before destructive (held). Verified seed_hosted.ts source/dest wiring on the actual file before authorizing the irreversible converge — not the recap summary. The dry-run baseline read existed specifically to prove the env URL points at Mumbai not local (the first dry-run accidentally hit local with the local URL — caught, harmless, exactly why the gate exists).
Stamp tenant_id via pg-wire, not service-role (Brain's call). Avoided fresh exposure of the legacy service-role key S-31 deferred rotating; used the DB credential already in hand. Smaller blast radius, same residency plane.
Prove-the-variable-before-push (new rotation discipline). Two secrets set failed identically because both inherited one un-verified source string. The fix added the missing step: probe the value you're about to set connects, then push that exact variable. S-32's "value-probe not existence-probe," one level deeper.
Bank at the fatigue boundary (founder-confirmed end session). Fifth consecutive credential snag on a non-proof task (rotation = hygiene, capstone already banked) = the S-31 climbing-error-rate signal. Held the line: finished only because the fix became deterministic (proven-good string in hand), then stopped rather than pushing into Phase-5 gate authoring tired.
Capstone closed on C++ turn alone. Boolean-algebra second probe is optional demo material, not a gate.

7. Anomalies & Drifts Surfaced

D — terminal session closed mid-arc twice ([Process completed], and an ABORT wrong repo from running outside the repo). Both benign — idempotent steps, nothing mid-write. Re-ran from inside the repo. Pattern: re-cd into the named repo before any guarded command after a shell churn.
D — HTTP 000 mistaken-for-error. Was the fly proxy tunnel/redeploy-in-flight window, not an api error. Distinguished via /health 200 + fly status. 000 = nothing answered (connection); 500 = api answered + rejected. Different classes.
D — .env.hosted URL is direct-form (bare postgres) despite a pooler-looking host. api's "not the pooler" warning is a heuristic on the host string; the URL authenticates fine. Confirmed api wants this exact string.
D — local↔hosted corpus divergence (S-32 open thread) now CLOSED by the converge.
Carried D from S-32: chunk-46 12K codepage table — embedded, not touched by this query, still a poor retrieval unit → R34 ingestion-quality lock.

8. Open Threads

Evidence capture — the capstone JSON → proof lane. RESUME-HERE item #1.
Phase-5 gate vault work — R33 T-5.1 flips + R36 Tier-2 (S-26→S-33). Owed when a gate fires.
Carried, non-blocking: litellm-master + Bedrock-bearer rotation (coordinated R34 window, NOT re-exposed this session); chunk-46 sub-chunk → R34; service-role migration → R34; §2.9.9 residue verify; 0.75 floor golden-set calibration (now confirmed sane on a real hit — calibration is fine-tuning, not a fix); R34 v0.1→v1.0 lock; S-26 recap backfill; tutor dev→main reconcile; R26/R27 counsel; R29 amendments; GAP-23/25/27/31; platform [ahead 5] local-only by design.

9. R33 / R36 status
No R33 row flips (no phase gate — Phase-5 open; T-5.1 carries advanced, not gate-closed). Brain owed @ Phase-5 gate: R33 T-5.1 status flips (security seal S-31 + full re-seed S-32 + Mumbai converge/capstone/rotation S-33; DODs unrewritten; Fly-Mumbai-not-Render deviation recorded in status cell) + R36 Tier-2 consolidation S-26→S-33 (incl. this window's read-the-bytes-before-destructive, pg-wire-over-service-role, prove-the-variable-before-push, bank-at-fatigue, 000-vs-500 classification lessons).
