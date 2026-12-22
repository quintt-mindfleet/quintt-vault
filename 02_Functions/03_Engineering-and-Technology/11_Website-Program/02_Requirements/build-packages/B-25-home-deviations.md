# B-25 · RETRACTED — the three deviations were the old tree

**Status: WITHDRAWN 2026-12-21, same day. Do not act on this package.**

The screenshot was taken from the operator's working copy at `e1de10d` — the tree from **before** PR #26
merged. `git fetch` had updated `origin/main` to `e80d074` but the local branch was never
fast-forwarded. The running site was the old website, correctly.

On the actual release tree the header is correct: `Home · Academy · Products · Company`, right cluster
`Brochure + Enrol`, and the dek reads *"when the decision was made."*

**All three deviations below are false for `v1.0.3`. Nothing is to be fixed.**

The one durable lesson: the fetch output line `e1de10d..e80d074 main -> origin/main` states that the
local branch was at `e1de10d`. A fetch is not an update. `git rev-parse --short HEAD` is the only proof
of what is running, and it was the one line asked for and not returned.

---
## Withdrawn content, kept for the record

## First: the dark hero is correct

B-03 closed 2026-12-17 with full-bleed imagery, scrim `.90`, surfaces `#1E0C11` (near-black plum), grade
`saturate(.46) contrast(1.18) brightness(1.06)`. The near-black hero with rice text is the approved
design, not the old site. Do not "fix" it.

## Deviation 1 — the nav has a retired item and is missing a live one

**Observed:** `Products · Platform · Company` + Enrol.

**Approved** (IA v1.3, Founder 2026-12-14, "mega-menu taxonomy"):

| Top-level | Contents |
|---|---|
| Home | the logo, no dropdown |
| **Academy** | Academy overview · Programme — simple dropdown |
| **Products** | Campus · Distribution · Studio · MindFleet *(labelled moonshot · FY27)* — mega menu |
| **Company** | About · Security · Contact — simple dropdown |

Two defects:

1. **`Platform` should not exist at all.** The spec is explicit: *"No `/platform/*` links anywhere —
   every reference resolves to `/mindfleet`."* Both `/platform/*` routes are 301s to `/mindfleet`, so a
   `Platform` nav entry is a redirect for a human and a dead end for a crawl.
2. **`Academy` is missing.** It is a top-level dropdown and the one thing the site sells. Its absence
   from the primary nav is the most consequential of the three.

## Deviation 2 — the Brochure pair is half missing

**Approved:** right cluster = **Enrol (primary) + Brochure (secondary)**, fixed topbar pair; sign-in
utility ghost, not a nav item.

**Observed:** Enrol only.

Brochure is the funnel's only lead magnet on every page (`§3b`), and the download path was built for it.
A topbar without it removes the secondary action sitewide.

## Deviation 3 — the dek is the pre-approval string

**Approved (narrative §1b, Founder 2026-12-14):**
> Every answer cited, every access controlled, every decision reconstructable by someone who was not in
> the room when **the decision** was made.

**Observed:**
> …when **it** was made.

The observed string is the **old live dek** quoted in narrative §1 as verified against the live site on
2026-12-11. The rebuild carried the old dek forward under a new H1.

## What this means

`v1.0.3` is not the launch build. The defects are on the primary page and above the fold. They are
small, but they are the three things every visitor sees.

**Not established from a screenshot:** whether the rebuilt home is being served at all, or whether the
header component was never rewired. The discriminator is in the build, not the picture — see the order
sent to Arena 2.

---

## Appendix — the branch that was running

The operator's local `main` was at `017d27b`, six commits ahead of `e1de10d` and never pushed:

| Commit | Subject |
|---|---|
| `f6916a3` | Ship approved Academy brochures and stabilize the test environment |
| `09077b1` | Avoid cold-import timeout in the analytics test |
| `9fca731` | Bundle the brochure-request dependency for deployment |
| `8974608` | Refresh social sharing cards and metadata |
| `2a41994` | Bundle the contact-submit dependency and correct brochure schema evidence |
| `017d27b` | Fix production Contact endpoint fallback and verify built client |

This is the **pre-rebuild site plus deployment fixes**. It is not disposable: three of the six address
bundling and endpoint behaviour in deployed environments, which is exactly the class of problem still
open against `v1.0.3` (are the brochure PDFs inside the serverless bundle?).

**Preserved as `backup/local-main-017d27b` before any reset.** If the release tree already carries
equivalent behaviour, the branch is archival. If it does not, those patches are the head start.
