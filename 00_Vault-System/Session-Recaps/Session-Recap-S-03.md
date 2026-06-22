---
title: "Session Recap — S-03 — Phase-0: Bedrock seam, sovereignty cut, R33 reconciliation, R36 created"
type: session-recap
session_id: S-03
status: locked
version: v1.0
last_updated: 2026-06-23
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: none
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33 — the plan
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"          # R36 — provenance (created this window)
  - "[[Session-Recap-S-02]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-S-03.md
tags: [session-recap, edu-os, stage-3, phase-0, bedrock, sovereignty, r33, r36, loop]
---

# Session Recap — S-03 — Phase-0 build + register/provenance stand-up

> Per-window operative payload. R33 owns plan/status. R36 owns build-provenance. This recap
> owns the live ledger + decisions + resume pointer for THIS window only.

## 1. RESUME HERE
- **State:** Plan mode. Window did real Phase-0 work + stood up the full task-loop machinery
  (R36 created, R33 status column reconciled). Clean close.
- **HEADs:** tutor `ac0ede0` · api `9a9a151` (+ sovereignty `a4e68f2`) · platform `cd361f1`
  (+ sovereignty `0527f55`) · frontend `6ca2048` · infra `34c31c3` (greenfield) ·
  vault HEAD after this window's pushes: R33 v1.4 → Phase-0-status commit → R36 `a085434`
  → (this recap). Code repos LOCAL only, no remotes (academy-origin CUT this window).
- **Next action (forward queue — most of Phase-0 is FOUNDER-BLOCKED on infra):**
  - **BLOCKED (need founder provisioning):** in-region LiteLLM proxy box (completes T-0.3,
    holds AWS_BEARER_TOKEN_BEDROCK); hosted dev+staging ap-south-1 (T-0.2 Half-2);
    secrets-manager (T-0.4). None movable by Brain/Codify until provisioned.
  - **MOVABLE now (pick one to start next window):**
    1. Route/contract drift `/api/tutor/query` vs `/v1/tutor/turn` (R33 line-122 BROKEN) — T-0.5 lane, own discovery.
    2. api/platform call-site de-leak audit (same pattern as tutor T-0.3) — check sibling repos for hardcoded models.
    3. `node_modules` install in edu-os-tutor (express/pg/vitest missing) — unblocks live test runs.
- **Phase-0 gate:** cannot close until infra/CI-green (T-0.6). Gate packet (flip rows → done,
  consolidate R36 Tier-2 phase segment) waits for that.

## 2. Completed-action ledger (this window)
| Item | Done | Commit |
|---|---|---|
| T-0.3 (partial) de-leak tutor LLM seam | model field config-sourced; mock → LLM_ALLOW_MOCK loud-fail; silent Claude default removed | tutor `aa3a12a` |
| T-0.4 (partial) env scaffold | .env/.env.example; verified model id; proxy-target; mock-on stopgap | tutor `ac0ede0` |
| Bedrock discovery (CloudShell) | Mistral L3 + Magistral = ON_DEMAND/residency-clean; mantle key auth vs classic bedrock-runtime; data-plane round-trip OK | — |
| Sovereignty breach CLOSED | academy-origin remotes cut; @academy/contracts removed; pkgs renamed edu-os-* | api `a4e68f2` / tutor `352c79e` / platform `0527f55` |
| R33 v1.4 | Stage-3 Phase-0 changelog entry (first Stage-3 entry) | (vault) |
| R33 Phase-0 status cells | T-0.2/T-0.3/T-0.4/T-0.5 planned → in-progress (honest partial; done/outstanding per row) | (vault) |
| R36 Lessons-Learned Register CREATED | seeded: 3 Tier-1 entries + 6 Tier-2 method lessons | vault `a085434` |

## 3. Bugs/defects cleared (also in R36 Tier-1)
1. Provenance falsehood — response.model literal (haiku) decoupled from model run (sonnet default). The literals were RESPONSE FIELDS not selectors (corrected mid-window via verbatim bytes). → config-sourced.
2. Silent mock false-green — provider returned canned "[Source 1]" on fetch-fail, passed citation regex. RLS-skip twin. → LLM_ALLOW_MOCK gate, loud-throw default.
3. Silent Claude/global-CRIS default — unset env → silent sonnet fallback = latent residency breach. → throws if LITELLM_DEFAULT_MODEL unset.
4. CloudShell surface confusion ×3 — discovery ran in Mac zsh (no aws CLI). → CLI lives in browser CloudShell only.
5. Bearer-token vs IAM-session conflation — set bearer for control-plane LIST → "Invalid API Key format". → discovery=IAM session, bearer=invoke only.
6. Verify-guard matched its own doc comment (var NAME) → false DANGER. → guard matches credential VALUE shapes, not names.

## 4. Decisions & Ratifications (this window)
- **THE TASK-LOOP RATIFIED (durable, whole-stage).** Per task: Brain reads recap → reads R33
  (planned vs actual, next task) → reads relevant Edu-OS vault file → emits discovery packet →
  manufactures surgical instruction → Codify implements → tests as clearance → **append R36
  (lessons) + update R33 status cell, both MANUAL** → next task. Recap ONLY on "end session"
  (one per window, not per task). Memory ONLY at stage change (= the role/charter).
- **Match ceremony to risk (corrected overbuild).** Assert-gated split-write/multi-verify is for
  student-data code + SSoT-schema edits — NOT for one-line status/frontmatter edits. The
  `live_status` frontmatter pointer was added then REMOVED as overbuild. Phase-gate-ONLY rigidity
  relaxed: R33 status updated after each task, manually, honestly.
- **`in-progress` status token ADOPTED for R33.** Rows with committed partial work read
  `in-progress — <done> / <outstanding>`; `done` reserved for FULL row-definition completion at
  the gate. Prevents both staleness and false-green. (T-0.2 row = hosted stack, stays not-done
  while only local Half-1a exists — register honesty over tidiness.)
- **R36 = two-tier (deviation from flat-8-col template, founder-approved).** Tier-1 task
  provenance (8 fields as a block) + Tier-2 method lessons (not task-bound). ref_id R36 chosen to
  avoid R34/R35 (reserved for ingestion + multimodal-governance gaps).
- **Dev/test/demo roster (RECAP-tier, synthetic data):** primary Mistral Large 3
  (`mistral.mistral-large-3-675b-instruct`); reasoning Magistral 2509 (when role layer lands);
  Gemma DROPPED (mantle-only, absent from classic Bedrock ap-south-1). Certified prod model =
  undecided by design, post-demo, VAULT lane.
- **Proxy-location fork = (a)** in-region LiteLLM proxy box (Half-2 infra). Provider speaks
  OpenAI-proxy already → zero code change; centralizes AWS key + aliasing + audit.
- **Provenance fix = Option A** (config-sourced field). Option B (generate() returns actual model
  run) deferred to R34/R35 role-rework.
- **Bedrock key:** 30-day long-term mantle key (exp 2026-07-22), dev-exploration only; production
  short-term/IAM-role = register item. Key lives on proxy box, never in repos.

## 5. Patterns & Operating Lessons (also R36 Tier-2)
- Verbatim over summary, both directions (caught a misread AND a paraphrased false "all pre-existing").
- Control-plane vs data-plane auth = different credentials (IAM session vs bearer).
- "Callable-from-region" ≠ "processed-in-region" — residency proven by profile prefix + ON_DEMAND only.
- Register honesty beats tidiness — no false `done` in the plan-of-record.
- Surface discipline — aws CLI in browser CloudShell only; Mac/Codify terminal must not get it.
- This window ran 5 threads (Bedrock config → seam refactor → sovereignty → R33 reconcile → R36).
  Closed clean but breadth = the drift pattern; next window should open with ONE declared task.

## 6. Anomalies & Open Threads
- Route/contract drift /api/tutor/query vs /v1/tutor/turn (R33 line-122 BROKEN) — T-0.5 lane, movable.
- node_modules not installed in edu-os-tutor — blocks live test runs.
- academy_* table names persist in live Supabase schema (types/database.ts) — B2G-DD optics + future-migration, register gap (NOT sovereignty).
- T-2.10 status/text mismatch in R33 (row=planned, text=blocked) — Phase-2 hygiene.
- Mantle (34 open-weight models incl. Gemma) vs classic bedrock-runtime — two surfaces; standardized on CLASSIC; mantle integration unscoped.
- Image-gen models (Nova Canvas/Titan/Stability) for R34/R35 demo visuals — not enabled.
- Speech lane (Transcribe/Polly or Voxtral) — unscoped; Voxtral present in classic ap-south-1.
- CloudTrail inferenceRegion confirmatory check on Mistral invoke — not pulled (bare-ID ON_DEMAND is in-region by construction; confirmatory not blocking).
- Residency map (apac.* bounded vs global.* worldwide; frontier Claude = global-only in ap-south-1) → seeds R34/R35 residency-tier policy (VAULT lane, owed).
