---
title: "Session Recap — S-01 — Phase-0: T-0.5 contract freeze + continuity/lessons governance"
type: session-recap
session_id: S-01
status: locked
version: v1.0
last_updated: 2026-06-22
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: "Session-Recap-2026-06-22-stage3-open-t05-r34 (v1.0 draft); v2.0 chat-bank"
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"       # R21
  - "[[Edu-OS-Fresh-Build-Guide-v0.1]]"                 # R29
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-S-01.md
tags: [session-recap, edu-os, stage-3, phase-0, contracts, t-0.5, continuity, lessons]
---

# Session Recap — S-01 — Phase-0: T-0.5 freeze + continuity/lessons governance

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only).
> This recap owns the live task ledger, bug root-causes, patterns, decisions, resume pointer.

## 1. RESUME HERE
- **State:** Plan mode. T-0.5 contract freeze COMPLETE + committed. BUILD window, closing.
- **HEADs:** api `9a9a151` · tutor `f203220` · platform `cd361f1` · frontend `6ca2048` ·
  infra `34c31c3` (greenfield) · vault `9a50494` (pre-this-recap-push). Code repos LOCAL only.
- **Next action (forward queue, ordered):**
  1. `@academy/contracts` provenance fix — vendor local, cut academy GitHub remote
     (sovereignty breach + non-reproducible `#main` pin + B2G-DD flag). STEP-0 first.
  2. Retire legacy `contracts/openapi.yaml` (dead 3-path fiction) — entangled with (1).
  3. T-0.3 LiteLLM→Bedrock seam + T-0.4 config — local-doable, unblocked by the freeze.
  4. Phase-0 exit gate = infra/CI-green (hard criterion). Phase 0 not closed until this holds.
- **Parked:** frontend typegen repoint (Phase-6); T-0.2 Half-2 (hosted ap-south-1, awaits
  founder provisioning); signals invariant-review + mastery concept-grain → VAULT/R34 track.
- **Phase-0 gate deliverables queued (ONE VAULT packet at gate):** R33 Phase-0 rows → green;
  Lessons-Learned register CREATED + seeded from §3/§5; this recap archived.

## 2. Phase-0 completed-action ledger (R33 rows flip at the gate, not here)
| Task | Done | Commit |
|---|---|---|
| T-0.0 Genesis | 5 edu-os-* repos cloned from local academy WCs (full history); infra greenfield; parent+platform AGENTS.md | `860a1d7` |
| T-0.1 Drift-freeze | Orphan migration `20260616121438_add_onboarding_jsonb.sql` removed | — |
| T-0.2 Half-1a | Local Supabase (OrbStack + CLI 2.107.0); conditional SSL migrate.ts; from-zero → 22 tables + 2 views + 44 RLS policies | — |
| T-0.2 Half-1b | RLS suite 6/6, 0 skips; silent-skip guard validated | — |
| T-0.2 sibling | check_db.ts same conditional-SSL fix | `cd361f1` |
| T-0.5 Freeze | 32-route audit → verbatim schema extraction → OpenAPI 3.1 gen (2 repos) → multi-round fidelity review → freeze | api `9a9a151` / tutor `f203220` |

## 3. Bugs cleared (root-cause ledger → promote to Lessons register at gate)
1. Orphan migration ALTERed non-existent table → broke from-zero migrate → removed.
2. Hardcoded SSL migrate.ts → conditional `isLocal ? false : {rejectUnauthorized:false}`.
3. Same SSL bug check_db.ts (missed sibling) → same fix (`cd361f1`).
4. RLS silent skip → ROOT CAUSE: `eval "$(supabase status -o env)"` and `cat >> .env` ran in
   separate shells → `$API_URL` empty → fixed by collapsing eval+write into ONE invocation.
5. TS6 vs openapi-typescript (wants TS5) → `--legacy-peer-deps`.
6. `nullable: true` invalid in OpenAPI 3.1 → `type: [string,'null']`.

## 4. Decisions & Ratifications
- **T-0.5 = spec-first, zod-derived, frozen.** Runtime `/openapi.json` dead; derive once, freeze, drift-test.
- **Two error shapes frozen honestly:** api `ErrorEnvelope` vs tutor `TutorError`. Normalize later (FRESH).
- **Commerce quarantine** via `x-disposition: pending-disposition` (enrollments/payments/certs/webhooks);
  capstone = pending + `likely-keep-governance`. NOT typegen'd.
- **Signals = HOLD** (`pending-invariant-review`): free-string payload, no behavioral-exclusion write-gate.
- **Mastery = provisional** (`grain-pending, R34`): module-grained, violates invariant #6; re-freeze on grain decision.
- **`@academy/contracts` = sovereignty breach** (api builds vs academy-platform.git#main). Vendor + cut remote.
- **R33 cadence UNCHANGED — phase-gate only.** Per-task status-flip rejected.
- **Lessons-Learned register RATIFIED** — living vault doc, three-tier rollup, gate-driven writes (memory #13).
- **Session/resume = PROTOCOLS not automations** (memory #12, Part A). Monotonic session_id (S-01…).
- **Memory = event-driven only** (durable decisions / stage boundaries), never session-end dump (memory #11).
- **Project-knowledge trim:** folders 02_Functions + 04_Personas removed from project knowledge
  (context reduction, fixed across all stages). RESIDUAL FLAG ↓ (§6).

## 5. Patterns & Operating Lessons
- **Verbatim gate works in BOTH directions** — caught nothing false in; stopped Brain "correcting" 4 faithful schemas.
- **Scripted verification must parse composition keywords** — `.properties`-only read flattened oneOf/allOf/response-`$ref`
  → 4 false defects on correct work. Next check: resolve oneOf/allOf/`$ref` (incl. response-refs).
- **Compaction-survival = disk-reading scripts** — survive agent compaction; context-held verbatim does not.
- **Verbatim-skip pattern recurred 3×** — mitigated by single-task deterministic script whose stdout IS the artifact.
- **Instrument vs artifact** — when a check disagrees with expectation, suspect the instrument first.

## 6. Anomalies & Open Threads
- **04_Personas removal — VERIFY:** confirm the Edu-OS five-persona design lives under
  03_Verticals/08_Edu-OS (self-contained), NOT in the removed 04_Personas. If it lived in 04,
  that is a self-containment breach → VAULT absorption task, and persona design must be re-provisioned.
- `@academy/contracts` git-dep on academy `#main` (breach + non-reproducible) — register item.
- Legacy `contracts/openapi.yaml` 3-path fiction still present — retire (entangled w/ provenance fix).
- Port mismatch api:3000 vs frontend VITE_API_URL:8000 — Phase-6 item.
- Lessons register doc + entry-template doc — author at Phase-0 gate (or scoped VAULT exception).
- Signals permitted-taxonomy + write-gate; mastery concept-grain — VAULT/R34 lane.
- T-0.2 Half-2 (hosted ap-south-1) — awaits founder provisioning.
