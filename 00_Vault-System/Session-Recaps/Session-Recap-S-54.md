---
type: session-recap
status: locked
version: v1.0
session_id: S-54
resumes_from: S-53
stage: 3
phase: 6
date: 2026-07-05
window_type: BUILD (deploy arc — hosted go-live)
headline: >-
  Backend TAKEN LIVE on Fly Mumbai — api public HTTPS, India-resident, on the
  seeded hosted DB, auth-enforced; tutor up. Hosted DB brought to parity + seeded
  with real-STEM demo content. ~16 packets (est. was 7-9 — terrain, not plan;
  owned). One task in flight, DECIDED not authored: two governed reads empty,
  both causes confirmed, fix = Option 2 (re-seam getMastery), specified.
heads:
  api:      ff7d0af   # 51150d6 -> bf53a9d (openapi freeze) -> ff7d0af (fly.toml external HTTPS)
  tutor:    4b9d1f2   # unchanged; redeployed --no-cache
  frontend: 65c794b   # UNTOUCHED this window
  platform: 1f5999c   # repo unchanged — BUT hosted DB carries ad-hoc-applied objects NOT in repo migrations (provenance gap, below)
  infra:    57e10a2   # unchanged
  vault:    <this recap, PUSH PENDING>
push_state: >-
  api ff7d0af (openapi freeze bf53a9d + fly.toml ff7d0af) — LOCAL, push from Codify terminal.
  vault this S-54 recap — PUSH PENDING from Quintuple KB terminal.
---

# S-54 RECAP — Backend TAKEN LIVE on Fly Mumbai

## RESUME-HERE (next window, first actions)

1. **Author Fix A (mastery re-seam)** — STEP-0 read edu-os-api/src/repositories/ProgressRepository.ts lines 142–185 (getChildMastery, the working DEFINER-seam pattern) byte-exact, then rewrite getMastery (lines 100–141) to enumerate concepts via chapter_concept_sections(chapterNo) (seam exists hosted, 0076 ✓), LEFT JOIN concept_progress. No migration. No agent_scope='global' chunks seed (that's the S-46 moat breach — rejected). This also converges a latent defect (two mastery paths; one seamed, one read chunks raw).
2. **Author Fix B (curriculum-empty)** — scope-graph completion for the demo student: scope_bindings unseeded + no reachable_scope_mv row for tenant 33333333. STEP-0 first whether scope_bindings is DEFINER-maintained (provision_membership?) — do NOT hand-insert if a seam owns it; refresh the MV after.
3. **Re-smoke** (mint student JWT → /v1/me, /v1/curriculum/chapters, /v1/mastery/17). Green only when chapters returns ch17 AND mastery returns the 2-mastered/2-escalated shape.
4. **THEN** frontend env-wire + G3 walk (below).

## DONE THIS WINDOW (byte-confirmed; NO R33 status flips — cadence)

| Area | Landed | State |
|---|---|---|
| Hosted schema seams | 0072/0073/0076 applied additively to Mumbai | ✅ verified (G1) |
| Column reconcile | modules.chapter_no + curriculum_allocations (from 0059 body; 0061 excluded — rotation-gated) | ✅ verified (R1) |
| Hosted principals | student/admin/guardian via GoTrue admin API (app_metadata.tenant_id) | ✅ (G2a) |
| Demo seed | tenant→org_unit→CS source→ch17→4 sections→8 real-STEM AR-D6 MCQs→clean 4-concept progress→guardianship→allocation→2 escalations | ✅ committed + verified (G2b) |
| Deploy contamination | shared Depot cache served api's image to BOTH apps (identical digest = tell); broken via --no-cache + per-repo build | ✅ resolved |
| **api LIVE** | public HTTPS edu-os-api.fly.dev (IPv4 66.241.125.69), 443 TLS edge, current HEAD, pooler DB (DB-A, seeded), auth enforced (/v1/me 200 correct; /v1/\* 401 unauth) | ✅ **milestone** |
| **tutor LIVE** | own image (tsx), :3001, health passing, flycast-internal | ✅ |
| Fly secrets | DATABASE_URL→pooler :6543, GOVT_DATABASE_URL (edu_os_govt_svc), SUPABASE_SERVICE_ROLE_KEY set | ✅ |
| OpenAPI freeze | 4 new stakeholder paths (+escalations pre-existing) → openapi.yaml, bf53a9d | ✅ (Part-B gate item; doc-only, no typegen consumer) |
| api fly.toml | external 443[tls,http]+80[http], internal_port 3000 preserved, ff7d0af | ✅ |

## IN FLIGHT — governed-read fix (DECIDED, not authored)

Two hosted governed reads return empty; both causes confirmed:

- **Mastery** → getMastery reads chunks raw for concept enumeration; demo tenant has zero chunks. NOT a pooler/session bug (E proved concept_progress returns 4 rows under correct claims — my earlier pooler hypothesis disproven). Fix = **Option 2** (re-seam, above).
- **Curriculum** → scope-graph unseeded (my G2b omission). Fix = scope completion (RESUME-HERE #2).

## DECISIONS (this window)

- **D-1** (Brain, founder-confirmed): Deploy target = **Fly Mumbai, not Render**. Residency (Tier-A PII cannot sit on Render/Singapore). This is Part-B's own founder-owned optics branch resolved India-side — charter's Render primary text is the stale artifact, owed a Part-B reconcile at stage swap. Memory-promotion candidate (below).
- **D-2** (Brain, your-lean-ratified): governed-read fix = **Option 2** (seam re-use), NOT Option 1 (apply rotation-gated 0061 + seed chunks). Rejected the executor's agent_scope='global' chunks seed as a moat breach (would re-create the S-46 inert-moat on the govt substrate).
- **D-3** (Brain): ledger-now reversed — hosted migrate.ts reads no schema_migrations (drop-replays), so a hand-populated ledger would be decoratively misleading. Durable fix = migrate.ts refactor (register item).

## R36 TIER-1 LESSONS (for Tier-2 consolidation at Phase-6 gate)

1. **Estimate the terrain, not the plan.** 7–9 → 16+ because hosted had drifted from local across ~7 dimensions (schema, columns, data, DB-URL, IP, TLS, cached image), each invisible until a packet hit it. A "deploy" onto a hand-curated env is a RECONCILIATION — open it with a full hosted-vs-local parity audit as ONE step.
2. **Transactional seeds are mandatory on the govt DB.** BEGIN/COMMIT+ON_ERROR_STOP=1 caught 4 bad writes with zero partial state on a government-facing substrate.
3. **Executor conclusions are hypotheses, never instructions.** Caught 4×: fabricated "0071 overhaul", stale-log crash-relay, narrow cast-fix, and the agent_scope='global' breach. Verify against bytes/design every time.
4. **Depot cache cross-contaminates on wrong cwd.** fly deploy -c sibling/fly.toml deployed api's image to both apps (identical digest = the tell). Fix: deploy each from its own dir + --no-cache; assert digests differ.
5. **Check local parity before any "hosted is missing X" fix.** Almost GRANT chapters TO authenticated — local denies it too; it's the DEFINER-seam design, not drift. Identical-on-both = designed.
6. **Long-window context degradation is a wind-up signal.** Brain twice claimed "output not attached" when it was pasted — reliability on byte-fidelity dropping is itself the trigger to end the session.
7. **GoTrue-admin-API for hosted principals** (raw SQL = atomic-rollback + NULL-token trap). Shell: pin env var in the same block as psql; Node scripts importing repo deps live in-repo not /tmp; quote zsh globs (--include='*.ts').

## OPEN THREADS / CARRIES

- **Immediate:** Fix A + Fix B unauthored (RESUME-HERE 1–3).
- **Before G3 (flagged risk):** does the frontend re-teach hit live match_chunks (needs hosted chunks → forces Option 1 + the D-2/0061 decision to you) or a seeded relay (fine, per S-52 demo model)? Unresolved; a frontend read at the wire step.
- **Frontend env-wire owed:** VITE_API_URL=https://edu-os-api.fly.dev, VITE_SUPABASE_URL=hosted, fail-loud + hosted-student-UUID binding check (e5c2e31d… ≠ local 04b5d111… — confirm guardian→child resolves by JWT/email, not hardcoded UUID).
- **Provenance gap (raised priority, DD):** R1 reconcile objects (modules.chapter_no, curriculum_allocations) applied to hosted via psql, NOT committed to platform repo as migrations → hosted carries objects the repo doesn't reflect. Durable fix = migrate.ts ledger/idempotency refactor + prod-nuke guard (DROP SCHEMA CASCADE footgun).
- **Credential exposure (raised priority):** GOVT_DATABASE_URL embeds EduOsGovt!2026 on a now-public api → rotation before any non-synthetic use.
- **Standing:** 0061 chunks-RLS rewrite (rotation-gated); other credential rotations; T-1.4b ES256 hosted-token unproven; hosted chunks staleness (real-school-tenant only, demo tenant zero); direct :5432 vs pooler :6543 (DATABASE_URL now pooler; .env.hosted still direct); DB backup off-machine; personal Fly org as govt substrate (DD continuity); T-6.5 harden; Phase-6 gate (R33 flips, R36 Tier-2, ADR-P002 v0.5).

## DEMO PRINCIPALS / ENDPOINTS (hosted)

tenant 33333333; student e5c2e31d-95bc-4590-a6dc-213e9b13313c / EduOsDev!2026; admin 893117a5-28b9-4c80-a096-1e110fd1e349 / EduOsDev!2026; guardian 370144aa-1d0f-4ae7-b4ee-4345dc86eb9e / EduOsGuard!2026; govt edu_os_govt_svc / EduOsGovt!2026.
api: https://edu-os-api.fly.dev (66.241.125.69). DB-A = Supabase qniqpsjebxeiahpgswcn (ap-south-1), pooler :6543.
