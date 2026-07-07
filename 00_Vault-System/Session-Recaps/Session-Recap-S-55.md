---
session_id: S-55
date: 2026-07-05
stage: 3 (Development)
phase: 6 (Frontend) — OPEN; interim status reconciliation done, full gate NOT run
resumed_from: S-54
status: clean close — tutor teaches live on hosted (moat centrepiece); full stack live in Mumbai; R33 Phase-6 reconciled 9/10; all repos + vault pushed
headline: "Grounded governed tutor LIVE on hosted (grounds+cites+abstains, DB cross-tenant refusal proven). Frontend deployed Fly Mumbai — full stack in-India, browser-proven 3-view walk. R33 Phase-6 interim flip 9/10 done. T-6.9/T-6.10 BUILT (were thought deferred). All 5 code repos + vault pushed to GitHub."
heads:
  platform: 33345b5   # 0077 mastery seam → 0078 backfill seam → 0079 curriculum seams → 0080 can_read_source → 0081 policy limb (+ ch17 chunk seed)
  api:       a6dfaf7   # getMastery seam-route; curriculum structure-seam route; CORS via ALLOWED_ORIGINS secret; live v15
  tutor:     df1875c
  frontend:  29f793e   # guardian child_id → hosted; server.mjs SSR wrapper; .env.production durable; Dockerfile; fly-deploy workflow; live v10
  infra:     ffd14c9
  vault:     cf2cc89   # R33 interim Phase-6 flip (38f42b1) + ADR-P002 v0.4 straggler (cf2cc89)
push_state: ALL PUSHED — 5 code repos 0-ahead; vault 0-ahead. Nothing stranded.
---

# SESSION RECAP — S-55

## RESUME-HERE (next window, first actions)

Open with resume S-55. The single largest Phase-6 item — tutor teaches on hosted — is DONE and live-proven. Next window's primary build is T-6.5 harden (the sole open Phase-6 row): DS realignment (teal→gold+purple+green, DS-001 drift), the 37 TS errors, frontend test suite (BUILT zero→green). Then the full Phase-6 gate (distinct from tonight's interim flip): R36 Tier-2 consolidation + OpenAPI contract-freeze (5 paths: /v1/faculty/students, /v1/escalations, /v1/school/analytics, /v1/government/analytics, /v1/guardian/mastery) + ADR-P002 v0.5 reconcile. resume S-55 → STEP-0 on edu-os-frontend (T-6.5 scope: DS tokens, tsc error inventory, test-harness state).

Thursday (real minister demo): demo-ready NOW on hosted — 3 browser-proven governed views + 3 tutor beats. Pre-demo: rehearse once; warm both Fly apps ~2 min before (single machine each — HA 2nd destroyed by scale count 1, restore in pilot).

## DONE THIS WINDOW (mapped to R33)

The tutor-teaches build (the centrepiece) — hosted, live, proven:

0080 — `can_read_source(chapter_id)` migrated local→hosted (was absent hosted; the student-read predicate).
0081 — `chunks_select_policy` student limb added (mirror proven-local: `agent_scope='global'` OR `has_role('institution-admin')` OR `can_read_source(chapter_id)`).
8 ch17 chunks seeded hosted (tenant-scoped, faithful copy, chapter_id set). Allocation row (`curriculum_allocations`) pre-existed.
PROVEN LIVE (real student, live URL): grounds decision=answer chunks=3 (cited §17.1/§17.2); abstains decision=abstain chunks=0 (off-syllabus); DB cross-tenant refusal (non-scoped principal → 0 rows). → T-6.9 done, T-6.10 grounded-live (re-teach loop browser-verify owed).

Backend governed-read fixes (this window, resolving S-54's DECIDED-not-authored):

0077 — mastery seam re-sourced chunks→sections (SPEC-P001 §8a); `getMastery` routed through it (api). Fixed S-54's phantom Fix-A.
0078 — `ensure_scope_binding` narrow governed backfill seam (adversarially proven: non-admin → 42501); seeded student curriculum access. Fixed curriculum-empty.
0079 — `curriculum_chapters()`/`curriculum_chapter_sections()` tenant-scoped structure seams; api repointed off chunks; retired `CHAPTER_TITLES` hardcode (S-39 debt).

Deploy (full stack in-India):

Frontend deployed Fly Mumbai (Node-SSR via `server.mjs` srvx wrapper — Vercel ruled out, no adapter for h3-v2 SSR build); `.env.production` durable source-of-truth; cold-start hardened; CORS via `ALLOWED_ORIGINS` secret. Guardian `child_id` → hosted UUID.
Browser-proven (headless): student (mastery+curriculum), guardian (child progress), admin (roster) render against hosted.

Hygiene: all 5 code repos committed (deploy tooling into git) + pushed (~93 commits off the laptop). R33 Phase-6 interim reconciliation committed+pushed. ADR-P002 v0.4 straggler committed+pushed.
R33 Phase-6 interim flip (38f42b1): 9/10 planned→done w/ evidence + reconcile notes; T-6.5 stays open; DODs untouched; changelog v1.23. NOT a full gate close.

## R36 TIER-1 LESSONS (for Tier-2 consolidation at the true gate)

1. Paste-to-attachment relay failure — the UI auto-converts large terminal pastes into empty "PASTED" attachments that don't reach Brain; short inline text lands. Cost many turns. Fix: relay short/inline, never large-paste.
2. Vault-Agent-wrote-but-never-committed — the R33 flip was written to disk but the commit was never authorized in-cycle; surfaced only at push-time `git status`. Writes ≠ commits; verify HEAD, not just file state.
3. Wrong-test-UUID false-alarm → accidental moat proof — Brain's RLS check used the stale local student UUID (04b5d111, non-member on hosted) → 0 rows looked like a broken chain; was actually correct DB-refusal of a non-member. The error was the isolation proof.
4. False-green-regex (S-53 echo) — guardian "renders: true" matched shell nav, not child data; assert on data fields, not page text.
5. S-40 env-blank trap recurred — Dockerfile empty `ENV VITE_*` overrode `.env.production` on flagless redeploy; fixed by making `.env.production` source-of-truth.
6. `fly scale count 1` destroys HA — dropped api+frontend from 2→1 machine; intended warm-keep, actually killed redundancy. Use `min_machines_running`, not `scale count`.
7. Executor's "expand the select scope" instinct = the S-46 global-scope breach — the correct RLS fix is tenant-scoped allocation (`can_read_source`), never widening to `agent_scope='global'`. Rejected repeatedly; mirror proven-local governance, don't invent on the moat substrate.

## REGISTER GAPS (→ R33/vault at true gate; not papered)

- `/v1/me` wards-resolution — guardian child is a frontend hardcode (`DEMO_CHILD_ID`); production resolves from JWT/guardianship.
- Faculty principal not seeded hosted — 5th view (teacher) needs GoTrue-admin seed via `ensure_scope_binding` chokepoint.
- Provenance backfill — R1 reconcile objects psql'd onto hosted, not in repo migrations (0080/0081 now committed — good; older objects still owed).
- Re-teach LOOP browser-verify (T-6.10 carry) — grounding proven; the miss-probe→re-teach-differently multi-turn not yet browser-verified hosted.

## OWED AT THE TRUE PHASE-6 GATE (not tonight)

T-6.5 harden · R36 Tier-2 phase-segment consolidation · OpenAPI contract-freeze (5 paths) · ADR-P002 v0.5 reconcile.

## STANDING CARRIES (unchanged)

Credential rotation (EduOsGovt!2026 govt-DB, litellm-master, Bedrock-bearer, guardian@demo) · HA 2nd machine restore · off-machine DB backup · persisted-volume fix · ≥100-user standup · chunks RLS 2nd-tenant hardening. Stage-3 bar beyond Phase 6 (S-06): ≥100 users + survives-DD-every-policy — pilot/hardening, ~1–2 weeks, post-gate.

## STATE FLAGS

- Phase 6: 9/10 built; T-6.5 open; R33 reflects it. Full stack live in Mumbai, tutor teaches, browser-proven.
- Thursday demo-ready (3 governed views + 3 tutor beats, live in India). NOT full Stage-3 bar (that's pilot).
- All trees clean, all pushed.
