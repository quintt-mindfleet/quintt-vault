---
title: "Session Recap — S-02 — Phase-0: Bedrock LLM-seam (T-0.3 de-leak + T-0.4 env), residency map"
type: session-recap
session_id: S-02
status: locked
version: v1.1
last_updated: 2026-06-23
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: none
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33
  - "[[Session-Recap-S-01]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-S-02.md
tags: [session-recap, edu-os, stage-3, phase-0, bedrock, llm-seam, residency, t-0.3, t-0.4]
---

# Session Recap — S-02 — Phase-0: Bedrock LLM-seam + residency map

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only).
> This recap owns the live task ledger, bug root-causes, patterns, decisions, resume pointer.

## 1. RESUME HERE
- **State:** Plan mode. Bedrock LLM-seam built + committed. Tutor seam is provider-agnostic,
  model config-driven + verified, fallback loud, env scaffolded. Tutor CANNOT call live yet —
  in-region LiteLLM proxy box does not exist (LLM_ALLOW_MOCK=true is the visible stopgap).
- **HEADs:** tutor `ac0ede0` · api `9a9a151` · platform `cd361f1` · frontend `6ca2048` ·
  infra `34c31c3` (greenfield) · vault `9a50494` (pre-S-02-push). Code repos LOCAL only.
- **Next action (forward queue, ordered):**
  1. `academy-origin` remote on edu-os repos — STILL WIRED (tutor + api report "ahead of
     academy-origin/development"). Sovereignty breach + B2G-DD flag. Vendor `@academy/contracts`
     local, cut remote. STEP-0 first. (Carried from S-01 item 1, unactioned.)
  2. In-region LiteLLM proxy box — NEW infra task (Half-2 lane). The thing between
     "seam built" and "tutor answers live". Holds AWS_BEARER_TOKEN_BEDROCK + model-alias
     routing. Flip tutor LLM_ALLOW_MOCK=false once it exists. → R33 register gap.
  3. Route/contract drift: tests hit /api/tutor/query, controller registers /v1/tutor/turn
     (audit line 122 [BROKEN]). T-0.5 freeze-drift; own STEP-0 vs frozen openapi.yaml.
  4. T-0.3/T-0.4 sibling repos: api/platform LLM call sites — same de-leak audit if they
     call the model layer (this session only de-leaked tutor).
  5. Phase-0 exit gate = infra/CI-green (hard criterion). node_modules not installed in
     edu-os-tutor (express/pg/vitest missing) blocks real test runs — Phase-0/T-0.4 dep gap.
- **Parked:** T-0.2 Half-2 (hosted ap-south-1, founder provisioning) — now also gates the
  proxy box; multi-role routing (Magistral/Gemma) deferred to R34/R35 role-taxonomy.
- **Phase-0 gate deliverables queued (ONE VAULT packet at gate):** R33 Phase-0 rows → green;
  Lessons register CREATED + seeded from §3/§5; plug-and-play invariant locked to SSoT;
  residency-tier policy seeded (R34/R35); this recap + S-01 archived.

## 2. Completed-action ledger (R33 rows flip at the gate, not here)
| Task | Done | Commit |
|---|---|---|
| T-0.3 De-leak tutor LLM seam | response model → config-sourced (provenance lie fixed); mock → LLM_ALLOW_MOCK loud-fail gate; provider default de-vendored (throws if unset) | tutor `aa3a12a` |
| T-0.4 Env scaffold | .env.example + .env (gitignored); verified Mistral ID; proxy-target; AWS key quarantined to proxy | tutor `ac0ede0` |
| Bedrock discovery | Mistral L3 + Magistral 2509 = ON_DEMAND/ACTIVE/residency-clean; mantle key authenticates vs classic bedrock-runtime; data-plane round-trip OK | (CloudShell, no commit) |

## 3. Bugs/defects cleared (root-cause ledger → Lessons register at gate)
1. Provenance falsehood — response.model literal (haiku) decoupled from model actually run
   (sonnet default). Two call sites were RESPONSE FIELDS, not selectors (corrected mid-session;
   my initial "hardcoded selection" read was wrong — verbatim bytes caught it).
2. Silent mock false-green — provider returned canned "[Source 1]" string on fetch-fail that
   even passed the citation regex. RLS-skip twin. Gated behind LLM_ALLOW_MOCK; loud-throw default.
3. Silent Claude/global-CRIS default — unset env → silent claude-3-5-sonnet fallback = latent
   residency breach via missing var. Removed; throws loud if LITELLM_DEFAULT_MODEL unset.
4. CloudShell surface confusion — discovery ran in Mac zsh 3× (no aws CLI). Resolved: CLI lives
   in browser CloudShell only. Surface-map clarification (not a code bug).
5. Bearer-token vs IAM-session conflation — set AWS_BEARER_TOKEN_BEDROCK for control-plane LIST
   calls → "Invalid API Key format". Discovery = IAM session; bearer = runtime invoke only.
6. VERIFY guard matched its own documentation comment (var NAME in prose) → false DANGER.
   Fixed: credential-VALUE pattern match (AKIA/ASIA/bedrock-api-key-/base64 after =), not name.

## 4. Decisions & Ratifications (this session)
- **"Open = locked" = plug-and-play invariant, in code.** Call sites name a role/use config,
  never a model; model ID appears in ONE place (env/proxy config); no provider-specific
  prompt/parse upstream. The three picks are NOT part of the invariant. Enforced by T-0.3.
- **Dev/test/demo roster (RECAP-tier, NOT vault; synthetic data):** primary = Mistral Large 3
  (`mistral.mistral-large-3-675b-instruct`); reasoning = Magistral Small 2509 (when role layer
  lands). Gemma DROPPED — absent from classic Bedrock ap-south-1 (mantle-only). Certified
  production model = undecided by design, post-demo, VAULT lane.
- **Residency map (EMPIRICAL, account 486208158119):** inference profiles split `apac.*`
  (APAC-geo-bounded, Tier-A-eligible) vs `global.*` (worldwide, Tier-B-only). ALL frontier
  Claude in ap-south-1 = global.* only (Opus 4.5–4.8, Sonnet 4.5/4.6, Haiku 4.5, Fable 5).
  Mistral/Magistral = bare-ID ON_DEMAND, no profile → in-region, cleanest residency. This is
  the empirical seed for the R34/R35 residency-tier policy. Screenshot kept for B2G DD file.
- **Residency-tier model:** Tier A (student PII / tutor runtime) = apac.* or in-region bare-ID
  ONLY. Tier B (no-PII utility / design-time) = anything incl. global.*. Orthogonal to
  "which model" — model-openness does NOT discharge residency.
- **Proxy-location fork ruled = (a)** in-region LiteLLM proxy box (Half-2 infra). Provider
  already speaks OpenAI-proxy → zero code change; centralizes key + aliasing + audit.
- **T-0.4 env = proxy-target + mock-on stopgap (option 1).** Direct-Bedrock (option 2) rejected
  — would reopen committed provider surface (aa3a12a).
- **Provenance fix = Option A** (config-sourced field). Option B (generate() returns actual
  model run — honest-audit return type) DEFERRED to R34/R35 role-rework (one change not two).
- **Bedrock API key:** 30-day long-term mantle key (MantleApiKey-…, exp 2026-07-22). Acceptable
  for dev-exploration; production short-term/IAM-role = register item. Key lives on proxy, not repos.

## 5. Patterns & Operating Lessons
- **Verbatim-over-summary earned its keep twice:** caught my "hardcoded selection" misread
  (they were response fields), and caught a paraphrased "9 failures all pre-existing" that hid
  whether the controller test regressed (it didn't — fails at import, express missing, A==B baseline-proven).
- **Control-plane vs data-plane auth are different credentials.** LIST/GET = IAM session;
  invoke = bearer token. Don't set the bearer for discovery.
- **A scanner that flags its own comment will get muted.** Guards must match values, not names —
  or the founder learns to wave past DANGER, and the one real leak ships. Corrected the guard
  rather than dismissing the warning.
- **"ap-south filter" ≠ residency guarantee.** Model callable-from-region says nothing about
  processing-region. Only inference-profile prefix + ON_DEMAND vs INFERENCE_PROFILE proves it.
- **Surface discipline:** CloudShell = in-browser only; Codify terminal (Mac zsh) has no aws CLI
  and must not get one (keeps Mac clean + calls in-region). Smoke tests run in CloudShell.
- **Adhoc scope stayed adhoc** — closed at a clean seam boundary; proxy box deliberately NOT
  tailed on (drift-freeze).

## 6. Anomalies & Open Threads
- `academy-origin` remote STILL on edu-os-tutor + edu-os-api (S-01 item 1 unactioned, resurfaced).
- Route/contract drift /api/tutor/query vs /v1/tutor/turn (audit line 122 [BROKEN]) — T-0.5 lane.
- node_modules not installed in edu-os-tutor — blocks live test runs.
- Mantle endpoint (34 open-weight models incl. Gemma) vs classic bedrock-runtime — two surfaces;
  this session standardized on CLASSIC. Mantle integration unscoped.
- Image-generation models (Nova Canvas/Titan/Stability) for R34/R35 demo visuals — not enabled,
  not in classic Mistral/Claude set. Separate enablement.
- Speech lane (Transcribe/Polly or Voxtral) — unscoped; Voxtral present in ap-south-1 classic.
- CloudTrail inferenceRegion confirmatory check on the Mistral invoke — not yet pulled (bare-ID
  ON_DEMAND is in-region by construction, so confirmatory not blocking).

## 7. Addendum (v1.1 — same-session, post-recap completion)

Recap body above was written mid-session (earlier "proceed"). These items occurred after.

**Item 1 — sovereignty breach CLOSED (S-01 item 1 / S-02 §1 queue item 1).**
`@academy/contracts` dead git-dep removed; academy-origin remotes cut on all 3 repos;
packages renamed to edu-os-*. Commits: api `a4e68f2` (7 files), tutor `352c79e` (4 files),
platform `0527f55` (4 files). Root AGENTS.md provenance line → self-sovereign.
Residuals intentionally left: CSS class names (frontend design system), Postman collections
(hygiene) — neither a sovereignty concern.

**NEW register gap (not a blocker):** `academy_*` table names persist in live Supabase schema
(types/database.ts reflects real DB objects). Not sovereignty — B2G-DD optics + future-migration
cost. Log against the schema/migration lane; do not resolve mid-Phase-0.

**PMO-cadence ruling (durable, cross-stage).** R33 staleness mid-phase is BY DESIGN, not neglect.
Resolution: (1) R33 row-status flips at PHASE GATES only — per-task vault writes stay banned
(SSoT churn + lane violation); (2) the SESSION RECAP's completed-action ledger (§2) is the
BINDING live-status surface between gates — "is task X done?" is answered from the current recap,
not R33; (3) Phase-0 gate reconciles T-0.0→T-0.4 rows in one VAULT packet at infra/CI-green.
No Live-Status pointer field added to R33 (would touch the locked doc; cadence makes it moot).

**Resolved this session:** S-02 §6 "academy-origin remote still wired" → cut (Item 1).

**Forward queue unchanged from §1, minus Item 1:** (2) LiteLLM proxy box — founder-infra-blocked,
Half-2; (3) route/contract drift STEP-0 — unblocked, next-window; (4) api/platform call-site
de-leak audit; (5) Phase-0 exit gate (node_modules install + infra/CI-green).
