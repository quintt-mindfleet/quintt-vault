# B-25 · Home page — three deviations found in the running build

**Status:** issued 2026-12-21. Found by comparing the running `main` build (`e80d074`) against the
approved record. The header, not the hero, is wrong.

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
