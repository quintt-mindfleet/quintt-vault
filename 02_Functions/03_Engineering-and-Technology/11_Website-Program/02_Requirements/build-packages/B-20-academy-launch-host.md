# B-20 · Academy launch host, placeholder, and the site-first sequence

**Status:** decisions recorded 2026-12-21. Founder-ruled. **Supersedes the Enrol destination in every
earlier document.**

## 1. The four decisions

| Decision | Ruling |
|---|---|
| Canonical Academy hostname | **`www.academy.quintt.co.in`** |
| Placeholder states a date | **No.** "Opening this week." |
| What ships first | **Website first**, with the placeholder live at the Academy host before cutover |
| Placeholder's single action | **"Tell me when it opens"** → an existing contact intent |

## 2. Consequences that are now fixed

### 2.1 Two permanent redirects

```
academy.quintt.co.in   → 301 → https://www.academy.quintt.co.in
learn.quintt.co.in     → 301 → https://www.academy.quintt.co.in
```

Both survive launch. `learn.quintt.co.in` appears in material already sent to institutions, so its
redirect is an obligation, not a convenience. Neither redirect is optional and neither is temporary.

### 2.2 The certificate cannot be a wildcard

`*.quintt.co.in` covers exactly one level. It does **not** cover `www.academy.quintt.co.in`. The
certificate must carry explicit SANs:

```
www.academy.quintt.co.in
academy.quintt.co.in      (answers the redirect over HTTPS)
learn.quintt.co.in        (answers the redirect over HTTPS)
```

If CloudFront terminates TLS, the certificate must exist in **us-east-1** regardless of application
region. A cert issued in ap-south-1 will not attach.

**Why this matters now:** without those SANs, the Enrol button lands on a browser warning. A security
warning at the moment of purchase is worse than a 404 — the visitor concludes the site is unsafe.

### 2.3 Enrol destination changes everywhere

From `https://learn.quintt.co.in` to **`https://www.academy.quintt.co.in`**, in:

- B-01 §global chrome (topbar Enrol)
- `website-ia-restructure-and-navigation-spec-v1.0.md` (nav cluster, "unchanged" row)
- `website-wireframe-and-layout-spec-v1.0.md` (hero ruling, sign-in placement)
- `website-site-architecture-and-page-specs-v1.1.md` (§4.1, §4.2b primary CTAs, redirect table)
- `website-media-asset-spec-v1.0.md` (`instance` field)

Rendered site: every Enrol control, `target="_blank"`, `rel="noopener noreferrer"`.

### 2.4 The LIVE chip cannot survive site-first sequencing

`/academy` carries a **LIVE chip (C5)** and real screenshots. If the site ships before the platform,
that chip asserts something the Enrol button immediately contradicts one click later.

**Proposed:** chip reads `OPENING THIS WEEK` until the Academy host serves the platform, then flips to
`LIVE` at launch. Claim register C5 marked *pending until Academy host serves the platform*.

One token, flipped on launch day. **Awaiting Founder confirmation of the exact chip wording.**

## 3. The placeholder page — specification

- Zero input elements. Zero disabled controls. It must not resemble a form that does not work.
- One sentence: what is opening, "this week". No date, no countdown, no apology, no roadmap.
- One action: **Tell me when it opens** → `https://www.quintt.co.in/contact?intent=enrol`
  - **`enrol` is an existing intent.** No new intent key. A new key escapes retention, erasure and the
    CRM mirror — the defect B-19 exists to close. `enrol` routes to founder/programme, p3, 540 min,
    which is correct for a pre-launch interest.
  - If `enrol` requires fields that do not apply before launch, use `talk` and say so — do not create
    a new intent.
- `noindex` + self-canonical until launch. Flipped at launch in the same change that swaps the artefact.
- Its own build output containing **only** that page. The site's API surface does not travel to a host
  that has no database.
- Contrast: measured on the rendered overlay, body ≥ 4.5:1, large ≥ 3:1. The supplied background is
  photography; assume it needs a scrim until a measurement says otherwise.
- No third-party scripts, ever — no fonts from a CDN, no analytics, no widgets.
- Keyboard: focus visible on the single action, order matches visual order.

## 4. Operations this week, in this order

1. Request the certificate with the three SANs, region-correct for the terminator.
2. Create DNS: `www.academy` → the host; `academy` and `learn` → redirect targets.
3. Deploy the placeholder artefact to that host. Verify `https://www.academy.quintt.co.in` returns
   200 with a valid certificate and no warning.
4. Verify all three hosts behave: `www.academy` 200, `academy` 301, `learn` 301.
5. Only then cut over the main website.

**"Opening this week" is a claim with a 7-day life.** When it stops being true, the sentence changes
the same day. That obligation belongs on the launch checklist, not in someone's memory.

## 5. Added to the pre-cutover gate (B-17)

| # | Gate | Blocks |
|---|---|---|
| 7 | `https://www.academy.quintt.co.in` → 200, valid cert, no warning | site cutover |
| 8 | `academy.quintt.co.in` and `learn.quintt.co.in` → 301 → the canonical host | site cutover |
| 9 | Every Enrol control on the built site resolves to the canonical host | site cutover |

An Enrol button that points nowhere is the one broken link on the site that costs revenue. It gates
cutover whether or not the platform has launched.
