# B-24 · Release identity — one deployable tag

**Status:** issued 2026-12-21. Operator action.

## The release

**`v1.0.3` = `e80d074f438eab4083eaf6179e691998a5ee1856` = `main`.**

Verified on that exact tree: `npm ci`, build, lint, **263 tests**. Analytics fails closed, 17-route
network audit clean, Academy output three static files. Nothing else is deployable.

## The problem with the tag list

Eleven refs, one release:

| Tag | Points at | Status |
|---|---|---|
| `v1.0.3` | `e80d074` = main | **the release** |
| `handover-2026-12-14` | `81caba0` | stale, names a date the tree did not exist on — **delete** |
| `handover-2026-12-22` | `173e696` (source branch, not main) | ambiguous name for a pre-merge commit — **delete** |
| `v1.0.0` | `ebfc7ca` | never deployed, predates the analytics fix — **delete** |
| `v1.0.1` | `8a959d2` | created without our knowledge — **inventory, then delete** |
| `v1.0.2` | `180ffe1` | created without our knowledge — **inventory, then delete** |

A tag whose meaning is "do not deploy me" is a trap, not a safeguard. `v1.0.0` was recorded as
never-deploy precisely so nobody would reach for it; the safest place for it is the mirror, not the
remote.

**Ruling: after the mirror exists, the remote keeps exactly one tag — `v1.0.3`.**

## Before deleting: inventory the strays

Unknown provenance is the reason to look before deleting, and the reason not to leave them either.

```
for t in $(git tag -l); do
  printf '%s\t%s\t%s\n' "$t" "$(git rev-parse "$t^{commit}")" "$(git log -1 --format='%ad %s' --date=short "$t^{commit}")"
done
```

Plus, for each: `git merge-base --is-ancestor <sha> MAIN` — ancestor yes/no. Report the table, then
delete.

## Order

1. Mirror + bundle + `ls-remote --heads` (captures every tag and branch before anything is removed).
2. Delete the 27 merged branches.
3. Delete every tag except `v1.0.3`.
4. Confirm: `git ls-remote --tags origin` returns one line, `v1.0.3`, dereferencing to `e80d074`.
5. Clone `v1.0.3`. Confirm `git rev-parse HEAD` = `e80d074` **and** that the remote `main` is the same
   commit. Two independent confirmations that the tag is the tip.
