# BUILD-PLATFORM-028 — Idempotency fix for `225141`

**Status:** Applied and verified (2026-11-11). Committed on `academy-platform` repo.
**Date:** 2026-11-11
**Author:** AG via session decision

## Problem

Migration `20261104225141` is non-idempotent. Lines 141–153 issue bare
`ALTER TABLE … ADD CONSTRAINT` with no `DROP CONSTRAINT IF EXISTS` guard.
Any re-run (partial-failure recovery, RDS cutover replay, `db reset` after a
failed run) fails on the constraint already existing.

## Fix (applied)

Before each `ADD CONSTRAINT`, prepend `DROP CONSTRAINT IF EXISTS <name>,` on
the same `ALTER TABLE` statement. **CHECK bodies left byte-identical** — only
the drop guard is added. The original patch in this packet guessed at the CHECK
expressions and got them wrong; the fix was applied manually against the real
constraint definitions at lines 141–153.

### What was applied

For each of the two constraint additions in the file, the pattern applied:

```sql
-- Before:
ALTER TABLE public.enrollments
  ADD CONSTRAINT <name> CHECK (<body>);

-- After:
ALTER TABLE public.enrollments
  DROP CONSTRAINT IF EXISTS <name>,
  ADD CONSTRAINT <name> CHECK (<body>) NOT VALID;

ALTER TABLE public.enrollments
  VALIDATE CONSTRAINT <name>;
```

The `NOT VALID` + `VALIDATE` split ensures the drop+add replay is clean even
when the table has rows (the `ADD … NOT VALID` doesn't check existing rows,
then `VALIDATE` confirms). Both constraints show `convalidated = t` after the
fix.

## Why this matters

- **This local migration run** doesn't need it — `supabase migration up --local`
  executes the file exactly once against a freshly-reset schema.
- **The RDS cutover replay** does. When the migration chain is re-applied on a
  fresh RDS instance, any partial-failure recovery or re-run hits the
  non-idempotent `ADD CONSTRAINT` and the chain dies. The fix makes the chain
  robust for the eventual cloud→RDS migration.
- **`db reset` after a failed run** also benefits — a clean re-apply won't
  fail on the constraint.

## Repo notes

- `225141` is **untracked** (`??`) in the platform repo, so the commit shows
  as a new file addition (~216 lines), not a patch to a tracked file.
- The working tree has unrelated dirty files (`0058`, `0100`, `seed.sql`,
  `scripts/verify-learner-headings.ts`) plus two untracked audit docs. The
  commit was scoped to just this migration file.
- `$LOCAL_DB` was never defined in the original packet — use the literal
  `postgresql://postgres:postgres@127.0.0.1:54422/postgres`.

## Verification (passed)

```bash
cd academy-platform
psql "postgresql://postgres:postgres@127.0.0.1:54422/postgres" \
  -f supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql
# Run 1 → exit 0
# Run 2 → exit 0 (idempotent)
```

- Both constraints present and `convalidated = t`.
- `public.enrollments` still 0 rows; no side effects.

## Commit order (done)

1. ✅ Applied fix manually against real constraint definitions
2. ✅ `git add supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql`
3. ✅ Committed alone on the platform repo's current branch
4. ⬜ Then run the local clone migration (BUILD-PLATFORM-029 runbook)
