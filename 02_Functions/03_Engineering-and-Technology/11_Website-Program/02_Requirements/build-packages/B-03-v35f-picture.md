# B-03 v3.5f — the picture comes back

**To:** Arena 2 · **From:** QUINT account · **Status:** supersedes the scrim half of v3.5e only
**Rule being applied:** `DESIGN.md §2.1` (rewritten in this package), `§7` (components), `§8` (one writer)

---

## 1. The finding

On the built Home page the three image bands read as flat dark panels. The Founder's words: *"all the BG images were made very dark in a way that they are no longer visible and looks like plain dark BG."*

This is correct, it is our regression, and it is arithmetic rather than opinion.

`fig-01.jpg` is 1408×768 with a p99 highlight of **202/255**, a median of 20 and a shadow floor of 6. It is a dark render with bright structure — the structure is the content.

Under a scrim of **α .90** composited over `rgb(18,7,10)`:

| Source pixel | After grade | After α .90 | Reads as |
|---|---|---|---|
| 202 (brightest structure) | 150 | **31** | black |
| 20 (median) | 18 | 18 | black |
| 6 (shadow) | — | 17 | black |

The scrim itself is 18. The brightest thing in the image rendered at 31. **The image was not dimmed, it was deleted**, and it was deleted on the side of the band where no text sits.

## 2. Two causes, both ours

**Cause 1 — the scrim was given a box that nothing occupies.**
v3.5e extended the .90 zone to the far edge because "several text areas span nearly the whole band". On the built page the text blocks do not:

| Band | Type block right edge | Element to its right | .90 stop needed | v3.5e shipped |
|---|---|---|---|---|
| Hero | 45% (status row) | — | 46% | 100% |
| Method | 35% | cards begin 50% | 46% | 100% |
| Limits | 34% | ledger begins 52% | 46% | 100% |

What spans the band is `.veil-in`, a full-width grid wrapper with no text in its right half. The audit measured **the container's box**, so the scrim had to cover a box that no glyph touches. The guarantee was never violated by the 46% stop; it was violated by measuring the wrong rectangle.

**Cause 2 — three darkening mechanisms stacked, all of them global.**
The grade applied `brightness(.95)` and a full-surface plum multiply at `.24` to the *entire* image, then the scrim darkened the whole band again. Two of the three did not need to be global. The plum multiply exists to pull the render toward the palette; it does not need to run at .24 over the open half.

## 3. What to build

**3.1 The scrim stops where the text stops.** Restore the directional stop. No change to the .90 zone's value — only its extent.

```css
/* .90 runs to 46%, then the band opens */
.veil-l .veil-scrim{background:linear-gradient(100deg,
  rgba(18,7,10,.95)  0%,
  rgba(18,7,10,.92) 30%,
  rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.52) 66%,
  rgba(18,7,10,.26) 100%)}

.veil-b .veil-scrim{background:linear-gradient(to top,
  rgba(18,7,10,.95)  0%,
  rgba(18,7,10,.92) 30%,
  rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.52) 66%,
  rgba(18,7,10,.26) 100%)}

@media (max-width:1080px){
  .veil-l .veil-scrim,.veil-b .veil-scrim{background:linear-gradient(170deg,
    rgba(18,7,10,.95) 0%,rgba(18,7,10,.92) 55%,rgba(18,7,10,.90) 100%)}
}
```

**3.2 Lift the open side; stop darkening it twice.**

```css
.veil-bg img{filter:saturate(.46) contrast(1.18) brightness(1.06)}
.veil-bg::after{opacity:.12}          /* was .24 — global plum multiply */
.veil-bg::before{opacity:var(--matcha-strength,.46)}   /* matcha overlay, unchanged */
```

`brightness(1.06)` and multiply `.12` are the only grade changes on this page. `saturate(.40)→.46` and `contrast(1.14)→1.18` are small corrections so the lifted image does not go grey.

**3.3 Do not change:** type, sizes, colours, spacing, the CTA, the cards, the odometer, the motion map, the text itself.

## 4. The ruler, restated — this is the acceptance test

> **Measure the right edge of the text block — the `h1` / `h2` / `p` / ledger bounding box — not the grid container and not `.veil-in`.** The .90 stop is placed at that edge plus 10 percentage points, and never less than 46%. Where a card, ledger or diagram sits to the right of the copy, the stop lands between the text edge and that element, so the scrim never bleeds onto it.

Per band, report two numbers and a verdict:

```
band | text right edge % | .90 stop % | stop >= edge + 10 | rightmost-20% mean (0-255)
```

**Visibility floor — new, so this cannot regress silently.** Sample the rightmost 20% of the rendered band (headless screenshot, any 20-pixel band of it) and report the mean:

- **≥ 70/255 — pass.** The image is present.
- 40–70 — marginal, report it and stop.
- **< 40 — fail.** The band is a dark panel; the scrim has crept back.

Expected: current build ~31 (fail). After 3.1 + 3.2, ~140 (pass). The threshold sits in a wide gap, so it is not a fine measurement — it is a ruler with a 100-point margin.

## 5. If anyone proposes glassmorphism

The Founder raised it as an option and it is **declined**; do not implement it if it arrives second-hand.

1. `DESIGN.md §5` bans glass panels on text and B-03 v3.1 forbids `backdrop-filter` by name.
2. It does not work: a blur over a 31/255 image produces a 31/255 smear. The picture stays gone and gains a rectangle.
3. It destroys the proof. A translucent panel's effective alpha depends on what is behind it, so contrast becomes a function of the image — the exact measurement problem v3.5d/v3.5e closed. The .90 rule is provable *because* it ignores the image.
4. It reverses R1: a frosted card floating on a photograph is an image used as an object.

The picture comes back by moving the stop, not by covering the problem.

## 6. Copy gate — closed

The six method-card glosses were approved by the Founder on 2026-12-17, as written:

| # | Layer | Line |
|---|---|---|
| 01 | Identity | Who is asking, and in what role. |
| 02 | Policy | What this role is allowed to reach. |
| 03 | Retrieval | Which passages are assembled before the model speaks. |
| 04 | Evaluation | Whether the answer is supported by what was retrieved. |
| 05 | Record | What is kept, so the decision can be reconstructed. |
| 06 | Orchestrator | Which layer is asked, and in what order. |

If the build shipped without them, add them now. Home has **no unapproved strings left**. Do not reword them, and do not add a seventh.

## 7. Report

```
B-03v3.5f
1. Bands found: N   (expect 3 on Home at desktop, 6 if mobile variants are counted separately — list them)
2. Per band: text right edge %, .90 stop %, stop >= edge+10 (Y/N), rightmost-20% mean
3. Visibility floor: bands >= 70 __ / bands 40-70 __ / bands < 40 __  (expect 0 / 0 / 3 corrected)
4. Grade: confirm filter:saturate(.46) contrast(1.18) brightness(1.06), multiply .12, matcha var unchanged
5. Confirm no backdrop-filter anywhere in the repo
6. Confirm text, type, spacing and motion unchanged vs v3.5e (diff should touch the veil only)
7. Screenshots: hero, method, limits — one per band
```

Any band where the stop is below edge+10 is a FAIL even if the screenshot looks fine. A band that passes at one width and fails at another is a FAIL; report both widths.
