---
title: "Session Recap — 2026-06-22 — Phase-0 progress: T-0.5 contract freeze locked, Lessons-register ratified"
type: session-recap
status: locked
version: v2.0
last_updated: 2026-06-22
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: "Session-Recap-2026-06-22-stage3-open-t05-r34 (v1.0)"
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33, the active plan
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"       # R21
  - "[[Edu-OS-Fresh-Build-Guide-v0.1]]"                 # R29
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-06-22-phase0-t05-freeze.md
tags: [session-recap, edu-os, stage-3, phase-0, contracts, t-0.5, lessons]
---

# Session Recap — 2026-06-22 (v2.0) — Phase-0: T-0.5 freeze locked

> Holds what the PMO cannot. R33 owns the plan/register/status. This recap owns the live
> per-task ledger (R33 rows flip only at the phase gate), bug root-causes, patterns, and
> the resume pointer. At the Phase-0 gate, this recap's ledger + lessons promote in ONE
> VAULT packet alongside the R33 Phase-0 status update.

## 1. RESUME HERE
- **State:** Plan mode. T-0.5 contract freeze COMPLETE + committed. BUILD window.
- **HEADs:** api `9a9a151` · tutor `f203220` · platform `cd361f1` · frontend `6ca2048` ·
  infra `34c31c3` (greenfield) · vault `9a50494`. All code repos LOCAL only, no remotes.
- **Next action (forward queue, ordered):**
  1. `@academy/contracts` provenance fix — vendor local, cut the academy GitHub remote
     (sovereignty breach + non-reproducible `#main` pin + B2G-DD flag). STEP-0 first.
  2. Retire legacy `contracts/openapi.yaml` (dead 3-path fiction) — entangled with (1).
  3. T-0.3 LiteLLM→Bedrock seam + T-0.4 config — local-doable, unblocked by the freeze.
  4. Phase-0 exit gate = infra/CI-green (hard criterion). Phase 0 not closed until this holds.
- **Parked (not this window):** frontend typegen repoint (dead `/openapi.json` → frozen
  spec) is Phase-6; T-0.2 Half-2 (hosted ap-south-1) awaits founder provisioning; signals
  invariant-review + mastery concept-grain point at the VAULT/R34 track.

## 2. Phase-0 completed-action ledger (live; R33 rows flip at the gate, not here)
| Task | Done | Commit |
|---|---|---|
| T-0.0 Genesis | 5 edu-os-* repos cloned from local academy WCs (full history); infra greenfield; parent+platform AGENTS.md | `860a1d7` |
| T-0.1 Drift-freeze | Orphan migration `20260616121438_add_onboarding_jsonb.sql` removed (broke from-zero migrate) | — |
| T-0.2 Half-1a | Local Supabase (OrbStack + CLI 2.107.0); conditional SSL in migrate.ts; from-zero verified → 22 tables + 2 views + 44 RLS policies (corrects audit's "23") | — |
| T-0.2 Half-1b | RLS suite 6/6, 0 skips; silent-skip guard validated | — |
| T-0.2 sibling | check_db.ts same conditional-SSL fix | `cd361f1` |
| T-0.5 Freeze | 32-route audit → verbatim schema extraction → OpenAPI 3.1 gen (2 repos) → multi-round fidelity review → freeze | api `9a9a151` / tutor `f203220` |

## 3. Bugs cleared (root-cause ledger — promote to Lessons register at gate)
1. Orphan migration ALTERed a non-existent table → broke from-zero migrate → removed.
2. Hardcoded SSL in migrate.ts → conditional `isLocal ? false : {rejectUnauthorized:false}`.
3. Same SSL bug in check_db.ts (missed sibling) → same fix (`cd361f1`).
4. RLS silent skip → ROOT CAUSE: `eval "$(supabase status -o env)"` and `cat >> .env` ran
   in separate shells → `$API_URL` expanded empty → fixed by collapsing eval+write into ONE
   invocation.
5. TS6 vs openapi-typescript (wants TS5) → `--legacy-peer-deps`.
6. `nullable: true` invalid in OpenAPI 3.1 → `type: [string,'null']`.

## 4. Decisions & Ratifications (this session)
- **T-0.5 = spec-first, zod-derived, frozen.** Runtime `/openapi.json` is dead; hand-authoring
  rotted the prior 3-path fiction → derive frozen spec from real zod once, freeze, drift-test.
- **Two error shapes frozen honestly:** api `ErrorEnvelope {code,message,retryable}` (+details/
  reason variants) vs tutor `TutorError {error,details?}`. Normalizing tutor→envelope is FRESH
  (harden phase), NOT a freeze action.
- **Commerce quarantine** via inline `x-disposition: pending-disposition` (enrollments, payments,
  certs, webhooks) — present for accuracy, NOT typegen'd. Capstone = pending + `likely-keep-
  governance` (AI-disclosure is fiduciary, not commerce).
- **Signals = HOLD** (`pending-invariant-review`): free-string `{signal_key,signal_value,source}`
  with no behavioral-exclusion write-gate = the invariant-forbidden path. Documented, not
  typegen'd. Permitted-signal taxonomy + write-gate are downstream (taxonomy → likely VAULT).
- **Mastery = provisional** (`grain-pending, R34`): module-grained today, violates invariant #6;
  re-shapes on the concept-grain decision → re-freeze.
- **`@academy/contracts` provenance = sovereignty breach** (api builds against academy-platform.git
  #main). Flagged: vendor local + cut remote. Possible R33 register line.
- **R33 cadence UNCHANGED — phase-gate only.** Per-task status-flipping rejected (churns the SSoT,
  re-entangles instances). T-0.5 is intra-Phase-0 = live progress, not a status event.
- **Standing Lessons-Learned register RATIFIED** (R-number TBD): single durable vault doc, append-
  only/living (R01-style), fed by session recaps, PROMOTED AT PHASE GATES alongside the R33 status
  update — one VAULT packet, two outputs. Gives per-task granularity (in the recap) without per-task
  vault writes. Authored at the Phase-0 gate (or as a scoped VAULT-window exception if pulled forward).

## 5. Patterns & Operating Lessons
- **Verbatim gate works in BOTH directions.** It caught nothing false into the commit AND stopped
  Brain from "correcting" four faithful schemas. Every flagged "defect" was a blind spot in Brain's
  verify script, not a Hands error.
- **Scripted verification must parse composition keywords.** The verify script read only `.properties`
  → flattened `oneOf`/`allOf`/response-`$ref` to "none"/"inline" → produced 4 false defects on correct
  work. Next scripted check: resolve oneOf/allOf/`$ref` (incl. response-refs), don't just read props.
- **Compaction-survival = disk-reading scripts.** After the Codify Agent compacts, its in-context
  verbatim is gone — but a script reading files off disk survives and re-runs identically. Prefer
  disk-reading verification over context-held artifacts across long agent loops.
- **Verbatim-skip pattern recurred 3×.** Hands closed to "awaiting authorization" without pasting raw
  content (tool-indicator instead of file; skipped blocks; compacted to summary). Mitigation that
  worked: a single-task deterministic script whose stdout IS the artifact and cannot be paraphrased.
- **Instrument vs artifact.** When a check disagrees with expectation, suspect the instrument before
  the artifact. Four times here the artifact was right and the instrument was lying.

## 6. Anomalies & Drifts (open, non-blocking to the freeze)
- `@academy/contracts` git-dep on academy remote `#main` (breach + non-reproducible) — register item.
- Legacy `contracts/openapi.yaml` 3-path fiction still present alongside the two new frozen specs —
  freeze isn't "one truth" until retired (entangled with the provenance fix).
- Port mismatch: api serves 3000, frontend `VITE_API_URL` defaults 8000 — Phase-6 frontend item.

## 7. Open Threads
- Phase-0 exit gate (infra/CI-green) — not yet met.
- Lessons-Learned register — ratified, authored at Phase-0 gate (or scoped exception).
- Signals permitted-taxonomy + write-time exclusion gate — downstream (taxonomy → VAULT/R34 lane).
- Mastery concept-grain — VAULT/R34; re-freezes route 10 when decided.
- T-0.2 Half-2 (hosted ap-south-1) — awaits founder provisioning + Brain parity-config scope.
