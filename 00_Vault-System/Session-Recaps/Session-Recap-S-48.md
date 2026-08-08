---
session_id: S-48
type: session-recap
date: 2026-07-01
stage: 3 (Development)
phase: 6 (Frontend) — OPEN, gate NOT run
status: draft
version: v1.0
focus: DB recovery → rostering-seam completion → R34 source-first curriculum nav (student read-surface live)
commits_this_window: 4
owner: Anand Ganesan (Founder & MD)
---

# SESSION RECAP — S-48

## RESUME-HERE
Student curriculum read-surface is live end-to-end — student@demo logs in, sees the subject shelf (Computer Science card), opens it, reads the 18 RLS-scoped chapters. Backend curriculum-sources surface + frontend R34 two-level nav both proven + committed. Primary next-window candidate (per R33 + S-47): finish the student loop — T-6.3 remaining stubs (capstone/viva/progress/leaderboard), tutor chat live-wire (S-46 flagged unwired), citation-serializer defect (open); then T-6.4 (concept-remediation/mastery-loop UI, rostering UI, minor/guardian, Tier-2 rep page); T-6.10 frontend surface; T-6.5 harden → Phase-6 gate. `resume S-48` → STEP-0 on edu-os-frontend + verify stack on the bind-alias.

## HEADS (committed this window)
- platform 3a7a1db — migrations 0064 + 0065 (rostering seam completion)
- platform 195b2cd — migration 0066 (get_curriculum_sources DEFINER seam)
- api 65a5f0c — GET /v1/curriculum/sources
- frontend 44dd7f6 — R34 source-first nav + render/hydration fixes

## DONE THIS WINDOW (mapped to R33 — NO gate flips, cadence)

### Arc 1 — DB recovery (near-total loss → full recovery)
Root cause: Supabase CLI v2.107.0 forces docker-compose project name to `supabase`, ignoring `config.toml project_id` + `COMPOSE_PROJECT_NAME`; post-lunch restart mounted empty volumes. Data never lost — stranded in `supabase_db_Edu_OS`. Recovered via bind-mount alias (`supabase_db_supabase` → `Edu_OS/_data`). Verified live: 383 chunks / 21 chapters / 12 users / 1 allocation. Verified-restorable backup created (`_backups/eduos-full-20260701-164621.sql`, pg_dumpall; restore-tested into throwaway container → exact match). Root `.gitignore` added.

### Arc 2 — credential root cause (not DB, not recovery)
Login 400s = unknown seed-set passwords; users had valid hashes, confirmed, unbanned. DEV auto-login is a mock shim (never hit real API — masked unwired state). Set shared dev password `EduOsDev!2026` on student@demo / admin@demo / student.a via GoTrue admin API (governed). Enabled the local `SUPABASE_SERVICE_ROLE_KEY` in api `.env` (was commented — the one config gap blocking admin API).

### Arc 3 — rostering-seam completion (advances T-6.6; two real defects fixed)

- **0064** — `provision_membership` couldn't move a tenant-wide member (`org_unit NULL`) into a section; `ON CONFLICT DO UPDATE` set only `status`, silently dropping `org_unit` (no-op). Added in-place UPDATE path. Closes OQ-2.
- **0065** — `provision_membership` set `memberships.org_unit_id` but never emitted the `scope_bindings` row the access chain reads (`can_read_source` → `in_scope` → `reachable_scope_mv` → `scope_bindings`); org-scoped rosters resolved to empty reachable scope → RLS blocked all curriculum. Added idempotent `scope_binding` emission.
- Rostered student@demo into Class 11-A through the governed seam (psql-as-authenticated + admin GUCs — predicate gated it). Proven: reads exactly the 18 allocated chapters; 3 non-allocated (proof-physics) correctly excluded by RLS. Moat demonstrated at source + chapter grain.

### Arc 4 — R34 source-first curriculum surface (advances T-6.3 wire + T-6.4)

- **0066** — `get_curriculum_sources()` DEFINER seam (read twin of `can_read_source`): admin reads tenant-wide, everyone else only actively-allocated reachable sources; returns `certification_status`. Dual-principal proven (student 1, admin 4).
- **api** — `GET /v1/curriculum/sources`, proven via real student JWT.
- **frontend** — subject shelf (`module.index`) → textbook route (`module.subject.$sourceId`, NEW) → chapters → existing chapter-detail; `__root` sidebar gated to opened-textbook-only; re-contracted off updated OpenAPI (typegen). Two-level nav rendering real allocated curriculum.
- **Data-render fix** — `module.index` loader wrapped `fetchChapters()` without the `{ data }` envelope apiStub expects → every load fell to empty stub ("0 chapters"). Fixed. This was the actual cause of the broken screen all along.
- **SSR hydration** — StubProvider + TutorFab deterministic init; StubCaveatBanner mount-gated. Mismatch eliminated.

## PHASE-6 STATUS (read from R33, unchanged — cadence)
10 rows. Build-complete: T-6.2, T-6.6 (now defect-complete via 0064/0065), T-6.7, T-6.8, T-6.10-backend. Advanced this window: T-6.3 (student read-surface live), T-6.4 (curriculum nav built — remediation/rostering-UI/minor-guardian/Tier-2 still owed). Partial: T-6.1, T-6.9 (hosted half gated). Not started: T-6.5. 0/10 gate-closed (correct — gate not run).

## TIER-1 LESSONS (→ R36 at Phase-6 gate; zero packet cost here)
1. **Recovery is credential-divergence, not data-loss.** A DB that mounts empty ≠ wiped; check for stranded volumes before declaring loss. The failure wasn't the shutdown — it was the absence of a portable backup.
2. **A mock dev-login masked an unwired real API for multiple sessions** — "it worked before" was the mock, not the system. Mock shims that never hit the real path hide integration state.
3. **apiStub contract gotcha** — the wrapper checks `res.data`; a fetcher returning `{ chapters }` (no `.data`) silently falls to stub. `as any` hid the shape mismatch from tsc. Wrap fetchers in `{ data }`.
4. **The seam couldn't do the thing → fix the seam, not raw-write the table.** `provision_membership`'s org-scoped incompleteness (0064/0065) was fixed fix-forward, governance boundary untouched — never a raw `UPDATE memberships/scope_bindings` (rejected ~6× this window; the recurring executor anti-pattern).
5. **Executor repeatedly proposed raw governed-table writes as "simpler"** — every time, the governed path (DEFINER seam) was correct. Ease is not correctness on a governance product.
6. **BRAIN NOTE (owned):** I began an unrequested recap synthesis before end session; AG flagged, I stopped. Same Tier-1 process failure recorded in S-44. Reinforced: recap synthesis is the end session trigger ONLY.

## CARRIES / REGISTER GAPS (new this window)
- "Reassign existing member" API route — no HTTP route rosters an existing user (roster route always mints new); done tonight via psql-as-authenticated. ADR-P005 OQ-2 — owed as proper API surface.
- Source-scoped chapters — `/v1/curriculum/chapters` is source-blind (single-source works; breaks at 2+ allocated sources). Multi-source hardening + kills CHAPTER_TITLES/S-39 (`public.chapter_title(int)` seam).
- OpenAPI manual-sync fragility — frontend `openapi.yaml` is a hand-copied snapshot of api's; drifted silently. Needs a sync-openapi script.
- SSR-vs-SPA architecture — auth guard bails on server (`typeof window` → return), so protected pages SSR logged-out. Not causing visible breakage; Phase-6-hardening decision.
- Proof-physics debris — 3 junk `curriculum_sources` (chapter_no 99) in Tenant A; clutters admin shelf; purge before real demo.
- Bind-alias not persisted — naive `supabase stop/start` can still mount empty; backup makes it non-fatal but the proper volume-copy fix is deferred.

## OWED (not done this window)
- `_dev/dev-credentials.md` (gitignored) — record `EduOsDev!2026` + user list. Still owed.
- `_backups/*.sql` off-machine copy — backup shouldn't live only inside what it backs up.

## UNPUSHED / UNCOMMITTED
- Committed this window (local): platform 3a7a1db, 195b2cd; api 65a5f0c; frontend 44dd7f6.
- Still uncommitted: frontend 1a3910c (header strip, from earlier tonight — committed-not-pushed per compaction note; verify).
- Prior-carry unpushed (verify next window): platform f476639/4e33cbe/1615f1c; api b410087.

## R33 / R36
NO status flips (not at gate — cadence). Lessons captured above (Tier-1), consolidate to R36 at Phase-6 gate. No vault amendment owed — 0064/0065/0066 are build-conformance to already-locked design (ADR-P005 org-scoped rostering, R34 source→chapter nav), not new design.
