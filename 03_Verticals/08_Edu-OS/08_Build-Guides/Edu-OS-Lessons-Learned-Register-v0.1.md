---
title: "Edu OS — Lessons-Learned Register"
type: vertical-kb
status: active
version: v0.1
last_updated: 2026-06-23
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
ref_id: R36
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33 — the plan
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
---

# Edu OS — Lessons-Learned Register (R36)

> Living, append-only build-provenance log for Stage 3. Captures what was learned while
> codifying each planned task — reworks, errors, root causes, and how they were resolved —
> plus cross-cutting method lessons not tied to a single task.
>
> **Cadence:** appended after each completed task, manually (no automation). R33 owns the
> plan/status; this owns the *why it was hard and how we fixed it*. Two tiers:
> **Tier 1** = task-bound provenance (one block per committed Task ID).
> **Tier 2** = method lessons (surface-level, not task-bound — running list).

---

## Tier 1 — Task provenance

> Template per task: **Task ID** · What was built · Bug/error hit · Root cause · Fix ·
> Pattern/lesson · Decision/disposition · Commit.

### T-0.3 — De-leak tutor LLM seam (partial; minimal scope)
- **What was built:** Tutor LLM seam made provider-agnostic — response `model` field sourced
  from config not literal; mock fallback gated behind `LLM_ALLOW_MOCK` (loud-throw otherwise);
  silent Claude/Sonnet provider default removed (throws if `LITELLM_DEFAULT_MODEL` unset).
- **Bug/error hit:** (1) response reported `claude-3-haiku` while code actually ran
  `claude-3-5-sonnet` — a false provenance field. (2) provider returned a canned mock string
  (with a fake `[Source 1]` that passed the citation regex) on `fetch failed`.
- **Root cause:** (1) hardcoded literals on the `TutorTurnResponse` object, decoupled from the
  model the provider actually used. (2) silent mock fallback designed as a dev convenience,
  indistinguishable from a real grounded answer.
- **Fix:** model field single-sourced from `LITELLM_DEFAULT_MODEL`; mock path gated + loud;
  default de-vendored with a loud guard.
- **Pattern/lesson:** a "model literal at a call site" was actually a *provenance field*, not a
  selector — caught only by reading verbatim bytes, not the grep summary. False-green mock is the
  twin of the RLS silent-skip.
- **Decision/disposition:** KEEP+de-leak (seam already existed). Option A (config-sourced field);
  Option B (generate() returns the model actually run) deferred to R34/R35 role-rework.
- **Commit:** `aa3a12a` (edu-os-tutor)

### T-0.4 — Tutor LLM seam env scaffold (partial)
- **What was built:** `.env` + `.env.example` for the tutor seam; verified model ID
  `mistral.mistral-large-3-675b-instruct` (ON_DEMAND, ap-south-1, residency-clean); proxy-target
  config; `LLM_ALLOW_MOCK=true` as the explicit visible stopgap until the in-region proxy exists.
- **Bug/error hit:** verify-guard fired DANGER on its own documentation comment containing the
  string `AWS_BEARER_TOKEN_BEDROCK`.
- **Root cause:** guard matched a credential *variable name*, not a credential *value*.
- **Fix:** guard rewritten to match value shapes (`AKIA`/`ASIA`/`bedrock-api-key-`/base64-after-=),
  not names.
- **Pattern/lesson:** a scanner that flags its own comment gets muted — and a muted scanner misses
  the real leak. Guards must match values, not names. AWS key belongs on the proxy box, never in
  the tutor repo (tutor calls a LiteLLM proxy, not Bedrock directly).
- **Decision/disposition:** proxy-location fork ruled (a) in-region LiteLLM proxy box;
  env points at proxy target, mock-on stopgap (Option 1). OUTSTANDING vs R33 row: secrets-manager,
  MOCK forced off.
- **Commit:** `ac0ede0` (edu-os-tutor)

### Sovereignty-breach closure (S-01/S-02 queue item 1)
- **What was built:** `@academy/contracts` dead git-dep removed; academy-origin remotes cut;
  packages renamed `academy-*` → `edu-os-*` across 3 repos.
- **Root cause:** clones carried academy GitHub remotes + a `#main` git-dep — a sovereignty
  breach and non-reproducible pin (B2G-DD flag).
- **Fix:** remotes cut, dep vendored/removed, packages renamed, AGENTS.md provenance updated.
- **Pattern/lesson:** genesis-from-clone carries the parent's remotes silently; sovereignty must
  be actively cut, not assumed. Residual `academy_*` *table names* in live schema left as a
  separate DD-optics register gap (not sovereignty).
- **Commit:** api `a4e68f2` · tutor `352c79e` · platform `0527f55`

---

## Tier 2 — Method lessons (not task-bound)

- **Verbatim over summary, both directions.** Verbatim output caught a misread ("hardcoded
  selection" was a response field) AND a paraphrased "9 failures all pre-existing" that hid
  whether a test regressed. Never author edits or accept verification from a summary.
- **Control-plane vs data-plane auth are different credentials.** AWS LIST/GET (discovery) uses
  the IAM session; model invoke uses the bearer token. Setting the bearer for discovery calls
  fails with "Invalid API Key format."
- **"Callable-from-region" ≠ "processed-in-region."** Residency is proven only by inference-profile
  prefix (`apac.*` bounded vs `global.*` worldwide) + ON_DEMAND-vs-INFERENCE_PROFILE, never by a
  region filter on a model list.
- **Match ceremony to risk.** Assert-gated split write/commit + multi-verify belongs on
  student-data code and SSoT-schema edits — not on a one-line status-cell or frontmatter edit.
  Over-checkpointing simple work is its own failure.
- **Register honesty beats register tidiness.** A row marked `done` must meet its *full* definition;
  T-0.2 ("hosted dev+staging stack") stays not-done while only local Half-1a exists. A truthful
  `planned`/partial beats a false `done` written into the plan-of-record.
- **Surface discipline.** AWS CLI lives in browser CloudShell only (in-region, zero local load);
  the Mac/Codify terminal has no `aws` CLI and must not get one. Smoke tests run in CloudShell.

---

## Changelog
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-23 | Register created + seeded from S-02 (Tier-1: T-0.3, T-0.4, sovereignty closure; Tier-2: 6 method lessons). | Founder (AG) — with Chief Product Architect |
