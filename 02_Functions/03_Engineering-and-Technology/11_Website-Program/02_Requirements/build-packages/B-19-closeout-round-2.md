# B-19 · Arena 2 closeout round 2 — five items

**Status:** issued 2026-12-21. Response to the B-18 closeout report.
**Arena 2's verdict is accepted:** no-go, T5 check 2 fails, no tag. Correct call, correctly evidenced —
this is the behaviour the handover gate is for.

## Accepted without further work

T1 route inventory (17 = 11 + 6; my "twelve" was wrong and B-15 is corrected) · T3 environment contract ·
T4 both defects · T5 rows 1, 3, 4, 5, 6, 7, 8, 9, 10 · T6 headers.

Rows 5, 6 and 7 passing is the outcome that mattered: `brochure` is inside retention, erasure and the
CRM mirror. Only check 2 is open.

---

## 1. Dedupe — the ruling (T5 check 2)

The behaviour is wrong, and the brochure exclusion is wrong separately.

**Why it matters.** A second submission row is a second lead. It enters the queue, it carries an owner,
it can be counted, and it can consume a rate allowance. A user who clicks twice has not made two
enquiries.

**The rule:**

- Dedupe key = `email + intent + variant`, where `variant` participates only where the intent has one
  (`brochure`). Every other intent keys on `email + intent`.
- A repeat inside the window returns **200 and writes no second submission row**.
- A suppressed repeat does **not** increment the 3-per-email-per-day counter. It must not: otherwise a
  double-click spends a third of the day's allowance.
- Record the suppression in the audit/rate table as `duplicate_suppressed` with intent and timestamp.
  Repeat interest stays visible; the submission store stays clean.
- **`brochure` is included in dedupe.** It was excluded deliberately, and the reason for the exclusion
  doesn't hold: what must always be fresh is the *token*, not the row.
- **Token minting is independent of dedupe.** Every 200 — including a suppressed duplicate — returns a
  freshly minted single-use token. A spent token never blocks a legitimate re-request, and a suppressed
  duplicate still downloads.
- **Cross-variant is not a duplicate.** The same email asking for the individual brochure and then the
  organisation one has made two distinct requests: two rows, two tokens.

**Re-run after the change:** row 2, and rows 5, 6, 7 and 9 — retention, erasure and the CRM mirror must
still see `brochure` after the dedupe path changes, and row 9 must show a suppressed duplicate not
consuming quota.

## 2. Redirects land on a retired target

Your inventory sends these to `/about#architecture`:

```
/platform/mindfleet        → 301 → /about#architecture
/platform/architecture     → 301 → /about#architecture
/mindfleet/edu-os          → 301 → /about#architecture
/mindfleet/distributor-os  → 301 → /about#architecture
```

`/about#architecture` was the target until 2026-12-14, when MindFleet became its own page. The approved
map is:

```
/platform/mindfleet        → 301 → /mindfleet      (that page is 200 in your own inventory)
/platform/architecture     → 301 → /mindfleet
/mindfleet/edu-os          → 301 → /campus
/mindfleet/distributor-os  → 301 → /distribution
```

Re-check the whole redirect table against the approved map and report any other redirect that resolves
to a retired anchor or a page that no longer carries the content. Four 301s that land on a heading which
moved is exactly the kind of thing a crawl finds after cutover and nobody can explain.

## 3. `GET /api/contact` must not be 200

A write endpoint answering GET with an HTML page is a false success — to a scanner, to a monitor, to
anyone testing whether the funnel is up. Return **405** with `Allow: POST`. Same for `/api/brochure`
if GET on the wrong path falls through.

## 4. The tree must be clean at handover

4,105 untracked files is a working directory, not a handover. Either commit ignore rules that cover
them, or remove them. Report `git status --short` with no output.

A tagged handover that carries four thousand untracked files is a handover where nobody can tell the
release from the debris.

## 5. Then tag

After 1–4: re-run the full suite, tag `handover-2026-12-22` (or the date you finish), push, and report
the SHA, the test count, the build result, and the empty `git status`.

Not in this package: production database, secrets, ingress, host checks, DNS. Those are B-17, on the
operator's machine, after the tag.
