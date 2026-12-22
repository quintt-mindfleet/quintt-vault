# B-21 · Handover acceptance — conditional, and the notify-action ruling

**Status:** issued 2026-12-21. Response to the B-19 closeout (commit `81caba0`, tag `handover-2026-12-14`)
and the Academy placeholder report.

## 1. Accepted

- Commit `81caba0`, 261 tests across 45 files, Node build, TypeScript, lint all pass.
- `git status --short` empty.
- Dedupe revised and passing: concurrent repeats, fresh brochure tokens, cross-variant, quota.
- SMTP crash-recovery passes.
- Method matrix as amended in B-19 §3.
- Six legacy redirects resolve to current pages, none to a retired anchor.
- Placeholder: standalone output containing only page, stylesheet and background. Contrast measured
  7.01:1 action text, 12.21:1 heading. 10/10 Enrol placements on the canonical host with the correct
  new-tab attributes.

Good work, and the two self-reports — the notify friction and the audit findings — are the right kind
of report: problems named before someone else finds them.

## 2. The tag names a date the tree did not exist on

`handover-2026-12-14` is eight days before the release. A tag is the name the operator pulls and the
name future archaeology starts from; a release artefact must not misstate its own date.

- Create `handover-2026-12-22` (or the actual date you finish) on the same commit.
- Delete `handover-2026-12-14` locally **and** on the remote.
- Confirm with `git ls-remote --tags` — exactly one handover tag, pointing at the final commit.
- If the commit changes for any reason below, the tag moves with it.

## 3. The placeholder — scoped down 2026-12-21

**Founder correction:** the page has a 72-hour life. Its only job is that Enrol does not land on a dead
URL. It has been specified far beyond that job, and most of the specification is withdrawn.

**Stands, because it is already done or is one line:**

- one sentence, "opening this week", no date
- zero input elements, zero disabled controls
- `noindex`
- measured contrast (7.01:1 / 12.21:1 — done, no further work)
- its own build output containing only that page
- the action links to `https://www.quintt.co.in/contact?intent=enrol`

**Withdrawn:**

- ~~relaxing `industry` / `role` for `enrol`~~ — the placeholder links to the existing form, unchanged.
  No dev work, no migration question, no ruling. **Carried to after launch** as a separate item: an
  individual enrolling in AG has no industry to give, which is friction on the revenue path. It is not
  a 72-hour page's problem and it does not block this deploy.
- ~~self-canonical / noindex-flip ceremony~~ — the page is replaced by the platform, not migrated.
- ~~further accessibility, copy or layout iteration~~ — it is a signpost.

## 4. Two items, then green

| # | Item | Evidence |
|---|---|---|
| 1 | Re-tag with the correct date; delete the wrong tag locally and remotely | `git ls-remote --tags` output |
| 2 | Name the three development-tool audit findings, each marked production dependency tree yes/no | the three, and the answer each |

## 5. Then re-tag

Re-run the suite if item 1 changes the commit; move the tag; push; report the SHA. The operator pulls
**once**, from that tag.
