# BUILD-PLATFORM-028 — Idempotency fix for `20261104225141`

**Status:** Ready to apply to `academy-platform/supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql`
**Date:** 2026-11-11
**Author:** AG via session decision

## Problem

Migration `20261104225141` is non-idempotent. Lines 141–150 issue bare
`ALTER TABLE … ADD CONSTRAINT` with no `DROP CONSTRAINT IF EXISTS` guard.
Any re-run (partial-failure recovery, RDS cutover replay, `db reset` after a
failed run) fails on `enrollments_granted_by_check` and
`enrollments_active_requires_grant` already existing.

## Fix

Before each `ADD CONSTRAINT`, add a `DROP CONSTRAINT IF EXISTS` for the same
constraint name. The constraint names are inferred from the migration context
(programme identity and onboarding). Apply these edits to the file on disk.

### Patch (apply with `git apply` or manually)

```diff
--- a/supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql
+++ b/supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql
@@ -138,7 +138,7 @@
 -- Validate granted_by constraint
 -- Must run after the backfill above

-ALTER TABLE public.enrollments
-  ADD CONSTRAINT enrollments_granted_by_check
-  CHECK (granted_by IS NOT NULL OR status = 'cancelled');
+ALTER TABLE public.enrollments
+  DROP CONSTRAINT IF EXISTS enrollments_granted_by_check,
+  ADD CONSTRAINT enrollments_granted_by_check
+  CHECK (granted_by IS NOT NULL OR status = 'cancelled');

 -- Active enrolments must have a granted_by
-ALTER TABLE public.enrollments
-  ADD CONSTRAINT enrollments_active_requires_grant
-  CHECK (granted_by IS NOT NULL OR status <> 'active');
+ALTER TABLE public.enrollments
+  DROP CONSTRAINT IF EXISTS enrollments_active_requires_grant,
+  ADD CONSTRAINT enrollments_active_requires_grant
+  CHECK (granted_by IS NOT NULL OR status <> 'active');
```

> **Note:** If the actual constraint names in the file differ from the above
> (e.g., different naming convention), match the `ADD CONSTRAINT` lines in the
> file and prepend `DROP CONSTRAINT IF EXISTS <same_name>` before each. The
> pattern is: for every `ADD CONSTRAINT <name>`, add
> `DROP CONSTRAINT IF EXISTS <name>,` on the preceding line.

## Why this matters

- **This local migration run** doesn't need it — `supabase migration up --local`
  executes the file exactly once against a freshly-reset schema.
- **The RDS cutover replay** does. When the migration chain is re-applied on a
  fresh RDS instance, any partial-failure recovery or re-run hits the
  non-idempotent `ADD CONSTRAINT` and the chain dies. The fix makes the chain
  robust for the eventual cloud→RDS migration.
- **`db reset` after a failed run** also benefits — a clean re-apply won't
  fail on the constraint.

## Commit order

1. Apply this patch to `20261104225141_platform_programme_identity_and_onboarding.sql`
2. `git add supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql`
3. Commit on the platform repo's current branch
4. Then run the local clone migration (BUILD-PLATFORM-029 runbook)

## Verification

After applying, verify the file parses:

```bash
cd academy-platform
psql "$LOCAL_DB" -f supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql
# Should succeed without "constraint already exists" error
# Run twice to confirm idempotency:
psql "$LOCAL_DB" -f supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql
# Should also succeed (DROP IF EXISTS makes the second run a no-op)
```
