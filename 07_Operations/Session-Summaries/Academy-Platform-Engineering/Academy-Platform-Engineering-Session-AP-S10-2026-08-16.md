## AP-S10  Academy Platform Engineering Session  2026-08-16

**Session ID:** AP-S10
**Date:** 2026-08-16
**Role:** Engineering / ctopod

### Headline Outcome

Curriculum-empty (blocker #1, tracked since AP-S7) is **closed in production**, not just DEV.

Production now has:

- **Modules:** 2 (Tier 1, Tier 2)
- **Lessons:** 25 (Tier 1: 10, Tier 2: 15)

Verified via:

- Direct SQL on production (`modules` / `lessons` counts, tier breakdown, tenant scope).
- Real UI render in DEV (Playwright), 4 lessons including both Tier 2 S14/S15 CROSS-pillar cases, with content and frontmatter intact. Production is seeded from the DEV export, so content and schema are now byte-identical for these rows.

### Recap Discrepancy Caught at Session Open

The AP-S9 recap text supplied at AP-S10 open claimed Tier 2 seeding was blocked (13/15 guides "never authored").

Vault ground truth:

- **AP-S8 tracker v1.6 §7** and **Tech-PMO register v1.28** already recorded all 25 sessions built / seeded / verified in DEV at AP-S9 close.
- Verified via `git log` against quintt-vault before AP-S10 work:
  - Repo: `/Users/ag/AG Folder/Quintuple/Quintuple KB`
  - HEAD == `origin/main` (`ce69810`) at AP-S10 start.

The pasted recap was **stale/incorrect**; the vault was correct and required no correction. The discrepancy-detection process worked as intended: STEP-0 verified vault HEAD and the tracker/register before acting on the recap, and caught the mismatch early.

### Finding 1: Migration 0036 Was Untracked in Both Environments

Migration:

- File: `academy-platform/supabase/migrations/0036_lessons_frontmatter.sql`
- Purpose: add `public.lessons.frontmatter jsonb` — lesson-level delivery metadata:
  - Shape: `{"pillar": "...", "tier": N, "total_minutes": N, "segments": [{"title": "...", "minutes": N}, ...]}`.

State at AP-S10 STEP-0:

- **DEV:** `lessons.frontmatter` column physically present, but **no** row for `version = '0036'` in `supabase_migrations.schema_migrations`.
- **PROD:** `lessons` table did **not** have `frontmatter`; `supabase_migrations.schema_migrations` showed 0021–0035 applied, no 0036.

Interpretation:

- `0036` was applied to DEV via raw SQL outside the CLI-tracked flow at some point during AP-S9-P12.
- The migration file was added after the fact to formalise it, but never actually run via `supabase migration up` or `supabase db push`.
- The gap was not visible until AP-S10 directly diffed DEV vs PROD schema and compared `supabase_migrations.schema_migrations` with actual table definitions.

Fix:

- **DEV:** `supabase migration repair --status applied 0036 --local`, then `SELECT version, name FROM supabase_migrations.schema_migrations WHERE version = '0036';` → `0036 | lessons_frontmatter`.
- **PROD:** `supabase db push` applying `0036_lessons_frontmatter.sql` (additive, nullable column; PRODUCTION `lessons` table empty before run).

Both environments now track and expose `lessons.frontmatter` correctly.

**Process implication:** DEV's `supabase_migrations.schema_migrations` cannot be treated as ground truth for "what migrations have been applied" without independent schema verification, same category of gap as AP-S8's stale-remote finding. Future direct/raw SQL against DEV should be repaired in-session via `supabase migration repair` + tracked push, not left untracked.

### Finding 2: `pg_dump` Output Is Not Directly Pushable via `supabase db push`

Two failed push attempts before a clean one:

1. **Raw `pg_dump` output:**
   - `pg_dump --data-only --inserts --column-inserts --table=public.modules --table=public.lessons` pushed via `supabase db push`.
   - Failed on `\restrict <token>` — a psql meta-command emitted by `pg_dump 18.4` for transactional safety, not valid SQL under `db push`.
   - Migration failed atomically at statement 0, zero rows touched.

2. **Naive `grep "^INSERT INTO"` filter:**
   - Attempted to strip preamble and footer by selecting only lines starting with `INSERT INTO`.
   - Lessons `content` fields contain embedded newlines (markdown); each multi-line `INSERT` was truncated to its first line.
   - Would have failed loudly on unterminated strings or risked malformed partial data; caught in review before push and never executed against PROD.

3. **Final approach — precise line-range extraction:**
   - Observed first `INSERT INTO public.modules` at line 26 and dump footer marker `-- PostgreSQL database dump complete` at line 9678.
   - Extracted `sed -n '26,9677p' /tmp/curriculum-export-raw.sql > /tmp/curriculum-inserts-only.sql`.
   - Verified integrity with `grep -c "^INSERT INTO"` == `grep -c ");$"` == 27 and manual head/tail inspection.
   - Rebuilt `0037_production_curriculum_seed.sql` from this inserts-only slice; `supabase db push` then applied cleanly.

**Process implication:** data-export-to-migration workflows, especially with multi-line content, should use verified line-range extraction or statement-aware tooling, not pattern-only `grep`, when source content may contain embedded newlines.

### Production Curriculum Seeding Outcome

Migration `0037_production_curriculum_seed.sql` now applied to production:

- `supabase_migrations.schema_migrations` entry: `0037 | production_curriculum_seed`.
- Production `modules` / `lessons`:
  - `SELECT count(*) FROM modules;` → 2
  - `SELECT count(*) FROM lessons;` → 25
  - Tier breakdown:
    - `Tier 1 | 10`
    - `Tier 2 | 15`
  - S14 frontmatter pillar:
    - `SELECT id, title, frontmatter->>'pillar' FROM lessons WHERE id = '5b1432be-c6ff-4f09-810b-bcdeabbd06cd';` → `pillar = 'CROSS'`.
  - Modules per tenant:
    - `SELECT tenant_id, count(*) FROM modules GROUP BY tenant_id;` → only `33333333-3333-4333-8333-333333333333` with 2 modules.

Curriculum seeding blocker is now closed in production: Tier 1 and Tier 2 curriculum is live, tenant-scoped, with frontmatter preserved.

### Cleanup Performed

- Created local GoTrue test user `s10discovery@mindfleet.test` (tenant `33333333-3333-4333-8333-333333333333`) for lesson-player rendering verification.
- Verified 4 lessons in DEV via Playwright:
  - Tier 2 S14, S15 (CROSS-pillar process lessons).
  - Tier 1 S01, S09 (prior template-placeholder fix sites).
- Deleted the auth user via GoTrue admin API (`DELETE /auth/v1/admin/users/14eb5911-5b87-4263-ab20-f81ef1beedb9`).
- Note: 4 `progress` rows for that `student_id` remain in DEV (GoTrue delete does not cascade into `public.progress`), low-priority cleanup.

**Process note:** creating the test user was a write during a nominal "read-only" discovery packet; isolated to local DEV auth, flagged explicitly here.

### Standing Items Carried Forward

- ~~Live Razorpay key restoration + live-mode webhook~~  closed prior to AP-S10 (live keys + webhook confirmed live on production, `rzp_live_...` prefix verified via prod secrets check). No longer a standing item.
- PROPOSAL packet to Strategy for `01_Canonical/Identity/AG-Persona-Prompt-v2.md:150` stale MYLK-live line  overdue since AP-S9-P11.
- V3.2.1-Delivery:178 reconciliation  still open.
- FE-E5/E6 governance UI on `/tutor`  still mock-only.
- SPEC-DM-001 4.2 RLS-helper spec/DB mismatch  PROPOSAL-flagged, not yet routed.
- Frontend lesson-player CROSS-pillar rendering now confirmed clean in DEV via UI tests; production content is seeded from DEV export, so schema/content are identical for seeded rows.

### Register Update (for cross-post)

- Blocker #3 (curriculum seeding): In Progress → **CLOSED**.
