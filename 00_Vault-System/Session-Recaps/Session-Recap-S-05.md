---
title: "Session Recap — S-05 — Phase-0: sibling de-leak audit, env recovery (OrbStack/Supabase sovereign rename), T-0.3 LLM-seam LIVE (Mantle), T-0.4 embedding externalization, R36 v0.3 + R33 v1.5"
type: session-recap
session_id: S-05
status: locked
version: v1.0
last_updated: 2026-06-23
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: none
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33 — appended v1.5 this window (007ec5c); NO status flips
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"          # R36 — appended v0.3 this window (bba33a7)
  - "[[Session-Recap-S-04]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-S-05.md
tags: [session-recap, edu-os, stage-3, phase-0, de-leak-audit, mantle, litellm, embedding-seam, residency, env-recovery, t-0.3, t-0.4]
---

# Session Recap — S-05 — Phase-0 build + sibling de-leak + env recovery + LLM LIVE

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only).
> R36 owns build-provenance. This recap owns the live ledger + decisions + resume pointer
> for THIS window only.

## 1. RESUME HERE
- **State:** Plan mode. Clean close. Big window: completed the api/platform/tutor sibling de-leak
  audit, ratified embedding-seam governance, recovered all four runtime envs from broken→stable+sovereign-named,
  drove T-0.3 to LIVE-GREEN (real Mistral turn through the Mantle proxy), completed T-0.4 embedding
  externalization, and appended R36 (v0.3) + R33 (v1.5, changelog-only).
- **HEADs:** tutor `08dae08` · platform `4f91945` · api `9a9a151` (unchanged) · frontend `6ca2048`
  (unchanged) · infra `f9d2c5d` · vault `007ec5c`. Code repos LOCAL only.
- **Runtime envs (all live):** OrbStack — `edu-os-infra` (litellm) + `edu-os-platform` (Supabase stack),
  sovereign-named. LiteLLM proxy `:4000` healthy (Mantle, Mistral L3 `tutor-default` / Qwen3-32B
  `tutor-reasoning`, ap-south-1). Tutor server `:3001`. Hosted Supabase `qniqpsjebxeiahpgswcn`.
  Bedrock Mantle working.
- **Next action (forward queue):**
  - **T-0.6 (CI gate) — the SOLE unbuilt Phase-0 task and the hard exit criterion.** Phase-0 rows flip
    (all five) at this gate. Open design question: what "CI" means for LOCAL-only repos with no remote
    (local runner/Makefile, not GitHub Actions). Next session's main work.
  - **VERIFY FIRST next session:** `@academy/contracts` git-dep contradiction — R36 logs it CLOSED
    (api `a4e68f2`), but a Codify context summary reported api still pins `git+...academy-platform.git#main`.
    If live, it's a LOCAL-only + sovereignty breach that must clear before/within T-0.6.
- **Phase-0 gate:** NOT closed. T-0.0/0.1/0.2/0.3/0.4/0.5 substantively done; T-0.6 unbuilt.
  Rows flip at the gate, not now (cadence held).

## 2. Completed-action ledger (this window)
| Item | Done | Commit |
|---|---|---|
| Sibling de-leak audit (api/platform/tutor) | LLM plug-and-play invariant clean repo-wide; api=no model calls; platform=Nomic hardcode found; tutor=consumes pre-computed vectors (producer unbuilt) | discovery only |
| `ACADEMY_API_URL` → `EDU_OS_API_URL` | tutor-local, 7 files, assert-gated; flagged executor-modified-script (benign), verified independently | tutor `08dae08` |
| `project_id` `academy-platform` → `edu-os-platform` | CLI-metadata rename | platform `1d2cbf7` |
| Stray infra `supabase/` removed + gitignore guard | accidental CLI state from wrong-dir start | infra `f9d2c5d` |
| T-0.3 LLM seam → LIVE-GREEN | LiteLLM/Mantle proxy stood up; real Mistral L3 turn through proxy (mock off, in-region, JWT-authed, role-aliased); proxy 200 OK | infra `356e15a`, `12d8bc8`; tutor env-only |
| T-0.4 embedding externalization | hardcoded `api.nomic.ai` → `NOMIC_BASE_URL`; explicit `EMBED_PROVIDER`; models externalized; per-branch loud-throw | platform `4f91945` |
| R36 → v0.3 | 3 Tier-1 + 4 Tier-2 | vault `bba33a7` |
| R33 → v1.5 | factual changelog, ZERO status flips | vault `007ec5c` |

## 3. Bugs/defects cleared (chain — also R36 Tier-1)
1. **Endpoint-plane misdiagnosis:** `bedrock/` runtime 429 ("too many tokens/day") → Service Quotas
   showed 0/not-adjustable. Root: Mantle and `bedrock-runtime` are **distinct entitlement planes**.
   Fix: `bedrock_mantle/` provider. The 429 was proof the call *reached* the provider.
2. **Healthcheck stuck `starting`:** LiteLLM slim image has no `curl`. Fix: `python -c urllib.request`.
3. **Env-regen footgun:** `generate-test-env.ts` rewrites `.env` + rotates RSA keys + writes JWT to
   Postman (not `.env`) each run — silently reverted model/mock/key values mid-proof.
4. **G2 AUDIT_FAIL after a successful LLM call:** audit sink (api `:3000`) not running. Governance
   hard-stop firing *as designed* — not a T-0.3 bug.

## 4. Deferred, attributed (NOT hidden) — → gate-time / Phase-1
- `@academy/contracts` git-dep contradiction → verify next session (R33 v1.5 gap #1)
- G2 audit completion needs api service + audit-write validated vs migrated schema → Phase-1 (T-1.4 audit lane)
- platform `.env.example` missing → T-0.6 prerequisite
- api unbootstrapped (no node_modules/dist, empty .env → loud-throw) → T-0.6 CI signal
- tutor `healthCheck()` hits `/health` not `/health/liveliness` (false-negative DOWN) → tutor fix
- `generate-test-env.ts` → dedicated `mint-jwt.ts`
- vestigial `@aws-sdk/client-bedrock-runtime` dep in tutor (grep-clean in src/) → removal
- `academy-tutor-postman-collection.json` filename → academy rename thread
- 22 npm vulns in api (1 critical) → T-5.1 dep-hardening

## 5. Decisions & Ratifications (this window)
- **Embedding-seam governance RATIFIED (founder-ruled):** embedding provider inherits the plug-and-play +
  residency-tier discipline — role-named, single config, loud-throw; query-time=Tier-A (in-region pinned),
  corpus-time=Tier-B (open). T-2.7 builds the query producer against this. (→ memory #16)
- **LLM seam architecture = Mantle** (S-05, supersedes "direct in-region proxy box"): `bedrock_mantle/`,
  bearer-token, local OrbStack container. (→ memory #15 corrected)
- **Dev models:** Mistral L3 (`tutor-default`) + Qwen3-32B (`tutor-reasoning`) — Magistral not confirmed
  in Mantle list; Qwen3-32B used for reasoning lane. Recap-tier, synthetic-data picks.
- **Ollama removed** from machine → corpus embedding runs on Nomic (cloud, Tier-B); `EMBED_PROVIDER=nomic` default.
- **T-0.3 scoped to the LLM seam** — green on the seam; multi-provider factory + swap-test remain per row
  full-def, gated with T-0.6.
- **R33: no status flips** — per its own v1.4 gate-cadence policy + R36's full-definition honesty rule.
  Factual v1.5 changelog only.

## 6. Patterns & Operating Lessons (also R36 Tier-2)
- A 429 naming a quota proves the call reached the provider — read the error, don't infer a wall.
  Verify the entitlement plane *before* the model.
- Container healthchecks must match the image's actual tooling (no `curl` in slim images).
- Separate token-mint from env-generation — a generator that rewrites `.env` + rotates keys is a footgun.
- `project_id` is the local-stack identity — renaming orphans the stack; start Supabase only from the
  config-owning repo.
- Audit a seam at its *producer*, not its consumer — tutor "consuming pre-computed vectors" looked clean;
  the exposure is the unbuilt Tier-A producer (caught one phase early).
- Read the actual files *before* authoring vault writes — the real R33/R36 corrected a proposed status
  flip that would have violated the register's own honesty rule.
- Task completion ≠ session end — "end session" is a chat-level founder command; Brain must not self-trigger
  the recap on task completion (corrected mid-window).

## 7. Anomalies & Open Threads
- `@academy/contracts` git-dep: R36 says closed, Codify summary says still-pinned — CONTRADICTION,
  verify first next session.
- Embedding Tier-A producer is latent — no leak today (producer unbuilt); becomes live at T-2.7 if built
  without the ruling. Register note + memory #16 are the tripwire.
- Mantle vs Service Quotas — Mistral shows 0/not-adjustable in Service Quotas (`bedrock-runtime` plane)
  but is fully entitled+working on Mantle. Don't be misled by the Quotas screen.
- LiteLLM image `main-latest` is non-reproducible → pin a digest for DD (T-0.6/T-5.1).
- Window ran very long (env recovery + audit + two gate tasks + vault) — env instability was the time
  sink; envs now stable, so next window should be cleaner.
