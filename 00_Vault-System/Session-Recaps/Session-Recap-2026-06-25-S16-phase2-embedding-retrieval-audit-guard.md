---
title: "Session Recap — S-16 — Phase-2: in-region embedding substrate, real retrieval WIRE (T-2.7), relay-owns-G2 + append_audit_log session-guard (T-2.6), grain (T-2.10)"
type: session-recap
status: locked
version: v1.0
last_updated: 2026-06-25
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: none
session_id: S-16
heads: { platform: c33870d, api: ee5f710, tutor: a55f44a, infra: 615766a, vault: 294a237, frontend: 6ca2048 }
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0-1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0-1]]"
  - "[[Edu-OS-R34-Curriculum-Structured-Format-and-Ingestion-v0-1]]"
  - "[[Session-Recap-2026-06-25-S15-phase1-close-hosted-convergence]]"
tags: [session-recap, edu-os, stage-3, phase-2, t-2.7, t-2.6, t-2.10, embedding, retrieval, rrf, relay-owns-g2, append-audit-log, definer-guard, residency, false-green]
---

# S-16 — Phase-2 open: embedding substrate + real retrieval + relay-owns-G2 + audit guard

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only).
> R36 owns build-provenance (consolidates at the gate). This recap owns the live ledger +
> root-causes + decisions + resume pointer for THIS window only.

## 1. RESUME-HERE
- **State:** Phase-2 open, tutor lane substantially through. Clean plan-mode close: embedding
  substrate built, real retrieval wired + standalone-proven, audit DEFINER hardened +
  adversarially forge-proven. Both registers updated (interim) + pushed.
- **HEADs:** platform `c33870d` (0029 audit guard; built on `618ce8c`/`d690489` grain 0026-0028) ·
  tutor `a55f44a` (retrieval final; built on `d874efe`) · infra `615766a` (embed-server) ·
  api `ee5f710` (unchanged, Phase-1 baseline) · frontend `6ca2048` (unchanged) ·
  vault `294a237` (R36 v0.10; R33 v1.11 `769a1e8` in history; pushed `79e0603..294a237`).
  Code repos LOCAL only.
- **NEXT (Phase-2, ordered):**
  1. **[GAP-11] Seal the full-stack governed turn** — seed a tenant+user (audit FK) so the relay
     path returns a real UUID `audit_ref` not a test-data FK. T-2.7 E2E proof closes here
     (`decision:abstain` + real `audit_ref`).
  2. **Corpus ingestion** — Class-11 CS textbook
     (`03_Verticals/08_Edu-OS/Class_11_Computer_Science_English_2024_Edition-www.tntextbooks.in.md`,
     620KB; `search_document:` prefix, asymmetric to query `search_query:`).
     **GATED on AG reading R34 §3/§5** (grain=section ratified Locked #6; provenance §5).
  3. Platform-governance bulk: T-2.1 (M4 consent ledger), T-2.2 (signals exclusion gate),
     T-2.3 (M7 child-data), T-2.4 (M5 regrain), T-2.5 (M6 hash-chain), T-2.8 (M8 govt-aggregator),
     T-2.9 (compliance tables).
- **Phase-2 gate:** NOT closed. ~25-30% by row count (T-2.10 done; T-2.6/T-2.7 substantially done
  w/ caveats; 7 not started). Rows flip together at the gate, one VAULT packet, per-row DOD-reconcile.

## 2. Completed-action ledger (this window)
| Item | Done | Commit |
|---|---|---|
| T-2.10 grain (chapters/sections/concepts + chunks-EXTEND + search_vector) | migrate-green; search_vector forward-fixed to STORED GENERATED (0028) | platform `618ce8c`/`d690489` |
| In-region embedding substrate (embed-server, offline nomic, TEI replaced) | smoke-test PROXY_OK + EMBED_DIM=768 + EMBED_OK | infra `615766a` (+ host-staged weights/code) |
| T-2.7 real retrieval WIRE (producer + RLS-scoped vector‖keyword→RRF; columns aliased; side-effect-free) | typecheck-green; standalone retrieval+abstention PROVEN | tutor `a55f44a` (+ `d874efe`) |
| T-2.6 relay-owns-G2 reconcile + audit DEFINER hardening (0029 session-guard + authenticated grant) | adversarially forge-proven (matched→INSERT; forged→42501) | platform `c33870d` |
| R33 v1.11 (changelog-only; NO status flips) | Phase-2 interim progress + GAP-10..13 | vault `769a1e8` |
| R36 v0.10 (INTERIM Phase-2 segment) | Tier-1 ×3 + Tier-2 ×5 | vault `294a237` |

## 3. Bugs/defects cleared (also R36 Tier-1)
1. **TEI 1.5 cannot serve NomicBert** — Rust serde fabricates a duplicate `max_position_embeddings`
   even from a strict-clean local config (proven dup-free on disk + HF). Not config-fixable →
   sentence-transformers.
2. **trust_remote_code offline** needs the separate custom-code repo (`nomic-bert-2048`) staged +
   `auto_map` de-prefixed + `.py` co-located.
3. **search_vector dead column** (0027 plain tsvector, no writer → BM25 zero-match) → 0028 STORED GENERATED.
4. **Column mismatch** (`chunk_id`/`document_id` vs real `id`/`file_path`; mock hid it) → SQL aliases.
5. **Relay audit permission-denied** (granted only to service_role; relay runs as authenticated) →
   0029 grant + conditional session-guard.

## 4. Decisions & Ratifications (this window)
- **Relay-owns-G2+G3 (architectural ruling, Brain, recorded).** The api relay (`relay.ts`) is the
  SOLE author of G2 (audit) + G3 (escalation). Tutor side-effect-free (retrieve→gate→generate→return);
  its prior self-audit was a vestigial academy double-write to a never-existent route. Direct tutor
  calls dev-only + intentionally un-audited. → T-2.6 DOD-reconcile at gate; `POST /v1/tutor/audit` in
  the row text is VOID (GAP-13).
- **append_audit_log session-guard must be CONDITIONAL.** A DEFINER granted to `authenticated` is a
  backdoor unless it re-imposes its predicate — but the guard fires only when `current_x() IS NOT NULL`,
  so service_role callers (no claims → NULL) aren't regressed. Mirrors provision_profile (0025).
  Adversarially proven (matched→INSERT line 18; forged→RAISE 42501 line 9).
- **Embedding substrate = self-hosted, offline, in-region.** Residency (Tier-A query-time) forced
  self-hosting; the TEI failure forced sentence-transformers; the result is a stronger artifact
  (no runtime network, deploy-portable to India) than the happy path. Supersedes any TEI/Mantle-
  embedding assumption.
- **Interim-register discipline (founder-instructed).** Registers always updated before session end
  even mid-phase — but cadence held: R33 changelog-append + R36 interim segment, NO status-cell flips.

## 5. Open threads / carries
- **[GAP-10]** G1 key-distribution seam unbuilt — api mints G1 RS256 ephemeral; tutor verifies a
  STATIC `G1_JWT_PUBLIC_KEY` unrelated to the api signer; no JWKS/kid handshake → T-1.4b/auth line.
- **[GAP-11]** Full-stack turn needs seeded tenant+user (audit FK) — next-window opener.
- **[GAP-12]** tutor `.env` `DATABASE_URL` default `5432` ≠ local Supabase `54322` — align/document.
- **[GAP-13]** T-2.6 row text references the VOID `/v1/tutor/audit` route — correct at gate.
- **M6 hash-chain** not built — couples to T-2.5.
- **[SECURITY — PENDING]** AWS Bedrock bearer token printed in plaintext during earlier discovery —
  rotate when convenient (scoped Mantle key, in-region, master-key-gated; not urgent).
- **Carries from S-15 (unchanged):** T-1.4b half-2 (api ES256 token-verify vs hosted rotated key) →
  terminal-deploy-prep; GAP-4 rbac.ts legacy JWT vocab; GAP-6 audit other api governed writes vs
  DEFINER pattern; GAP-7 test-ordering; GAP-8 gamification points; GAP-9 capstone ai_use_disclosure →
  M5; tutor branch development→main; academy naming residue (cosmetic); RAGAS armed-pending→live;
  R35 deferred.

## 6. Patterns & operating lessons (also R36 Tier-2)
- `set_config(...,is_local:=true)` dies across auto-committed `docker exec psql` statements →
  GUC-reading functions read NULL → guard silently never engages. Wrap GUC-set + call in ONE
  `BEGIN/COMMIT`. (False-green class.)
- After `docker restart`, read `docker logs --since <restart>`, not `--tail`.
- `supabase` commands run from edu-os-platform ONLY — infra is a different CLI project; running
  supabase there stopped the platform DB once.
- `psql` not on host — use `docker exec supabase_db_edu-os-platform psql`.
- Brain owned two route-404s by guessing endpoints — applied read-don't-guess to its own fixtures.

## 7. R33 / R36
- R33 v1.11 (`769a1e8`) — changelog-only, NO status flips. Phase-2 rows stay `planned`/`blocked`
  until the gate (verified against the uploaded file).
- R36 v0.10 (`294a237`) — INTERIM Phase-2 segment; consolidates at the Phase-2 gate.
- Both pushed: `79e0603..294a237` on origin/main.
