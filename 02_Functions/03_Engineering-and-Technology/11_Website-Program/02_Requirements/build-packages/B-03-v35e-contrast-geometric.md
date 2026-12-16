# B-03 v3.5e — contrast as a geometric guarantee

Replaces pixel sampling (v3.5c) and the overlap bound (v3.5d) with a rule that cannot be
disproved by any image, any grade, any scroll position or any width. Arena 2 is right that 11
sampled positions do not prove a pixel union; this removes the need to prove anything.

## 1. The insight

Contrast fails only where the background is *bright*. If the scrim is opaque enough at the
type's rectangle, the worst possible background — pure white — still passes. Then the image
stops being a variable and the check becomes geometric: **is the type inside the zone where
the scrim is at least that opaque?**

Worst case is a pure-white image behind the scrim. Composite luminance and resulting contrast:

| scrim α | bg L (over white) | rice 1.00 | rice .86 | rice .80 | rice .74 |
|---|---|---|---|---|---|
| 0.82 | 0.1825 | 3.78 ✗ | 3.39 ✗ | 3.23 ✗ | 3.06 ✗ |
| 0.86 | 0.1426 | 4.57 | 4.07 ✗ | 3.85 ✗ | 3.64 ✗ |
| 0.88 | 0.1227 | 5.09 | 4.52 | 4.28 ✗ | 4.03 ✗ |
| **0.90** | 0.1027 | **5.76** | **5.09** | **4.81** | 4.52 |
| 0.92 | 0.0828 | 6.62 | 5.84 | 5.50 | 5.16 |
| 0.94 | 0.0628 | 7.79 | 6.84 | 6.44 | 6.03 |

**α ≥ 0.90 guarantees ≥ 4.5:1 for every text weight we use (1.00, .86, .80) against any
image.** At α = 0.88 secondary text fails; at 0.86 even full-opacity text barely passes.

## 2. The rule

> Type sits only where the scrim is ≥ 0.90. Everything outside that zone is image.

That is checkable with a ruler, not a photometer.

## 3. Gradient stops — re-cut so the type column is guaranteed

```css
/* desktop/tablet: type in columns 1–5 (≤ 46% of the band) */
.veil-l .veil-scrim{
  background:linear-gradient(100deg,
    rgba(18,7,10,.95) 0%,
    rgba(18,7,10,.92) 30%,
    rgba(18,7,10,.90) 46%,     /* the guarantee ends here */
    rgba(18,7,10,.52) 66%,
    rgba(18,7,10,.26) 100%);
}
/* mobile: type spans the full width, so the floor holds across the frame */
@media (max-width:1080px){
  .veil-l .veil-scrim{background:linear-gradient(170deg,
    rgba(18,7,10,.95) 0%,
    rgba(18,7,10,.92) 55%,
    rgba(18,7,10,.90) 100%);}
}
```
`veil-b` (bottom-anchored, used where type sits at the base) takes the same shape rotated:
`.96 0% → .92 30% → .90 55% → .60 100%` measured from the bottom.

The right-hand side stays open (.52 → .26), so the image still breathes. The left half is
heavier than before, which is the visible cost of the guarantee — the hero will read darker
behind the type and slightly cleaner overall.

## 4. Verification — four measurements, no sampling

For each image band, at 390 / 768 / 1440 / 1920, report:

1. the type block's **right edge as a % of the band width** (`rect.right / band.width`);
2. the **gradient stop where α reaches .90** (46% desktop, 100% mobile);
3. PASS if (1) ≤ (2);
4. the computed contrast at α = .90 from the table above, quoted as the guaranteed floor.

No screenshots, no pixel dumps, no scroll positions. If a band fails the geometric test, the
fix is to narrow the type block or move the .90 stop outward — never to re-measure.

**Video:** a video frame can be any brightness, which is exactly why this replaces sampling —
the guarantee does not care what frame is playing. No timestamp sweep is required.

## 5. What this retires

- v3.5c §B3 (four widths × two states) — superseded.
- v3.5d §2–§4 (overlap bound, composited re-measure) — superseded.
- The `.80` secondary-text floor survives as a type rule, but the guarantee now holds at .86
  and .80 both.

## 6. Elevation — enumerate, don't survey

The inventory closes when the table has fourteen rows. A component that does not exist in the
build is recorded as `N/A — not built` and counts as resolved; openness is not a state.

| # | Component | default | hover | conditional |
|---|---|---|---|---|
| 1 | Bento cell | | | |
| 2 | Product card | | | |
| 3 | Note cell | | | |
| 4 | Governance card over veil | | | |
| 5 | Stat / evidence cell | | | |
| 6 | Input / select / textarea | | | |
| 7 | Accordion item | | | |
| 8 | Table row | | | |
| 9 | Dialog panel | | | |
| 10 | Empty state | | | |
| 11 | Programme pricing card | | | |
| 12 | Academy / module card | | | |
| 13 | Header bar + mega-menu | | | |
| 14 | Footer panel | | | |

## 7. Transform owners — bound the review

The composed-variable rule applies to any element that has **both** a scroll-driven transform
and a hover transform. Enumerate only those; report `component | scroll owner | hover owner |
composed?`. If a component has only one owner, it is `N/A` and needs no composition. The set
is bounded by the fourteen above — "under review" is not a status, a row is.

## 8. v3.5 closes on
1. Fourteen-row elevation table, N/A allowed.
2. Geometric contrast: four numbers per image band, PASS/FAIL.
3. Transform-owner table: rows for every dual-owner component, `N/A` for the rest.
4. Commits per item, pushed, PR open.
