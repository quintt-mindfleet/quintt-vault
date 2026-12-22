# B-22 · v1.0.0 — merge to main, then consolidate branches

**Status:** issued 2026-12-21. Operator/Arena 2 action. Repository: `quintt-ai/quintt` (private).

## Order — do not reorder

1. **Tag first, merge second, verify third, delete last.** A branch deleted before `main` is verified
   is a fix with no other copy.
2. Merge the stable branch → `main` with a **merge commit** (`--no-ff`), so the release point is
   visible in history rather than buried in a fast-forward.
3. **Verify on `main`, not on the source branch:** `npm ci && npm run build && npm test` — 261 passing,
   build green, and the Academy placeholder build still emits only page, stylesheet and background.
4. **Record every branch and SHA before deleting anything:**
   `git ls-remote --heads origin > Docs/archive/branches-<date>.txt`, commit to `main`. Any deleted
   branch is then restorable forever with `git branch <name> <sha>`. This costs one file and removes
   the irreversible part of the operation.
5. **List what is not merged:** `git branch -r --no-merged main`. Those branches carry work that exists
   nowhere else. Do not delete them; report them.
6. **Tag the release:** annotated `v1.0.0` on the merge commit, pushed. `handover-<date>` may stay as
   well; `v1.0.0` is the name the deployment will use.
7. **Delete only merged branches**, in one pass, and report the count before and after.
8. **Verify:** `git ls-remote --heads origin` returns `main` plus only the branches deliberately kept.

## Why the archive file matters

Deleting a merged branch loses nothing but its name. Deleting an unmerged one loses commits. The
inventory file is what makes step 7 safe without reading all 36 branch histories by hand — and it is
also the answer to "what was that branch from March" six months from now.

## What this does not fix

Arena 2 creates a branch per session. The count will climb again; this is a per-release tidy, not a
one-time operation. Clean at each release, not annually.

## Operator settings to check once

- `main` is the default branch.
- Branch protection on `main`: no force push, no direct delete, PR required.
- `v1.0.0` exists on the remote and points at the commit that was deployed.

---

## Outcome 2026-12-21

- Stable branch `173e696`, PR #26, merged `--no-ff` → `main` = `ebfc7ca`.
- Clean archive of `main` verified: `npm ci`, build, **261 tests**, Academy build exactly three files.
- Annotated `v1.0.0` on `ebfc7ca`. `handover-2026-12-22` retained.
- Branches: 35 before, 35 after. Arena 2's session cannot delete branches.
- 27 merged, eligible for deletion. **7 unmerged, kept.**

### Two follow-ups before deletion

1. **The inventory predates the merge.** `Docs/archive/branches-2026-12-22.txt` was written before
   `ebfc7ca` existed. It is a useful historical snapshot but not the deletion record. Re-generate it
   immediately before deleting, so the archived SHAs are the ones that actually disappear.
2. **The seven unmerged branches need a verdict each**, not indefinite preservation. In particular
   `vercel/install-vercel-web-analytics-i-m38bco` and `vercel/install-and-configure-vercel-s-k3dmz7`
   name a third-party analytics installation. The standing rule is no third-party tracking on the
   public site, ever. Confirm whether any analytics package, script or build step reached `main` —
   dependency tree and built output both.

### Deletion is an operator action

The Founder's credentials, not Arena 2's. Delete merged branches only, after re-snapshotting.
