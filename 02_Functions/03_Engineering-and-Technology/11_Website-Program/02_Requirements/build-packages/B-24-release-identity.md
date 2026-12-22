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

---

## Revision 2026-12-21 — the "strays" are history, and the real hazard is the Releases page

Tag inventory, all six ancestors of `main` = `e80d074`:

| Tag | Commit | Date | Subject |
|---|---|---|---|
| `handover-2026-12-14` | `81caba0` | 2026-12-21 | Complete B-19 contact dedupe and website handover |
| `handover-2026-12-22` | `173e696` | 2026-12-21 | Preserve Academy launch and archive branch handover |
| `v1.0.0` | `ebfc7ca` | 2026-12-22 | Merge PR #26 |
| `v1.0.1` | `8a959d2` | 2026-11-10 | Merge PR #10 — cookie-interface accessibility, favicon |
| `v1.0.2` | `180ffe1` | 2026-11-10 | Merge PR #11 — legal-page layout, 404 styling |
| `v1.0.3` | `e80d074` | 2026-12-22 | Merge PR #27 |

`v1.0.1` and `v1.0.2` are real prior milestones, not strays. **The earlier ruling to delete them is
withdrawn**: they are ancestors of the release, correctly named, and deleting them would erase the only
labels on real history while saving nothing.

### The actual hazard: GitHub advertises `v1.0.2` as "Latest"

A Releases page marked "Latest" on `v1.0.2` publishes November's tree as the current download — source
archives included. That is a wrong-artefact hazard far larger than an extra tag: it is what a person
downloads when they are not reading this document.

### Revised ruling

1. **Keep** `v1.0.0`, `v1.0.1`, `v1.0.2`, `v1.0.3`.
2. **Delete the two `handover-*` tags.** They duplicate information, use a non-standard form, and one of
   them points at a pre-merge commit. `v1.0.3` is the release name.
3. **Publish `v1.0.3` as a GitHub Release and mark it Latest.** Release notes must state plainly:
   *v1.0.0–v1.0.2 are pre-production iterations; v1.0.3 is the first production release.*
4. **Mark `v1.0.0`, `v1.0.1`, `v1.0.2` as pre-release** so no page can present them as current.
5. Version numbers do not order chronologically (`v1.0.0` is dated after `v1.0.2`). This is a labelling
   wart, not a deploy hazard; fix it in words in the release notes rather than by renumbering again.

### The inventory report

Written to `Docs/archive/release-tag-inventory-v1.0.3.md` in Arena 2's repo but not pushed. It does not
warrant its own PR cycle. **It is superseded by the table above, which is committed to this vault** —
the record of record. Arena 2 may include the file with its next change.

### Commands (operator)

```
git push origin :refs/tags/handover-2026-12-14 :refs/tags/handover-2026-12-22
gh release create v1.0.3 --title "Website v1.0.3 — first production release" --notes-file notes.md --latest
gh release edit v1.0.0 --prerelease
gh release edit v1.0.1 --prerelease
gh release edit v1.0.2 --prerelease
gh release list
```

`gh release list` must show `v1.0.3` as Latest and no other tag as current.

---

## Closed 2026-12-21

- `v1.0.3` published as a GitHub Release, marked **Latest**.
- `v1.0.0`, `v1.0.1`, `v1.0.2` marked **Pre-release**.
- `handover-2026-12-14` and `handover-2026-12-22` **deleted** from the remote.
- Remote now presents exactly one current release: `v1.0.3` = `e80d074` = `main`.

**The release is `v1.0.3`. Nothing else on the remote is deployable.**
