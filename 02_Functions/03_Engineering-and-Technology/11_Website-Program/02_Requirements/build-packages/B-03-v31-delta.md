# B-03 v3.1 — delta to the shipped v3

Three changes: one defect fix, one system addition, one substitution. Reference implementation: `wireframes/plate-07-method-cards.html`.
`DESIGN.md` gains §1.7, §3.1 and §4.1 — pull the new version before starting.

---

## 1. DEFECT — collapsed grid tracks in S3 and S7

**Symptom.** "One model will not do everything." breaks one word per line; the ruled paragraphs wrap at eight characters; the section occupies the left ~350px of a 1568px viewport with the rest empty.

**Cause.** The split is a direct child of a 12-column grid and declares no `grid-column`. It lands in column 1 — 1/12 of the page. Its own `7fr 5fr` then resolves inside a ~110px track, and because grid children default to `min-width: auto`, the tract never grows past the longest word.

**Fix (all three parts, or it recurs):**
```css
/* 1. any wrapper inside a 12-col grid spans the full width */
.hv-grid > .split,
.hv-grid > .band-grid,
.hv-grid > .bento { grid-column: 1 / -1; }

/* 2. no grid child may be sized by its content */
.hv-grid > *, .split > *, .bento > *, .band-grid > * { min-width: 0; }

/* 3. the split itself */
.split { display: grid; grid-template-columns: 7fr 5fr; gap: 48px; align-items: start; }
.split > * { min-width: 0; }
```

**Measurable acceptance test** — report the four numbers, not an opinion:
```js
// at 1440px wide, with the section in view
document.querySelector('#why-now h2').getBoundingClientRect().width      // ≥ 420
document.querySelector('#why-now .ruled').getBoundingClientRect().width  // ≥ 380
document.querySelector('#action h2').getBoundingClientRect().width       // ≥ 420
document.querySelector('#products .bento').getBoundingClientRect().width // ≥ 1280
```
Then fix the same pattern anywhere else it exists: grep every `grid-template-columns: repeat(12` and confirm each direct child declares a span. **Report that count** (children found / children with a span).

## 2. CHANGE — S2 numerals become an odometer

Replace the count-up with a rolling odometer (DESIGN.md §4.1).

```html
<div>
  <span class="num odo" data-odo="180" data-suffix="+" aria-hidden="true">
    <span class="sr-only">180+</span>
  </span>
  <span class="b">hours of recorded teaching, reviewed before release</span>
</div>
```
- 1em window per digit over a `0–9` column; translate to `-Nem`; `1.15s`, `cubic-bezier(.16,.84,.44,1)`, `70ms` stagger.
- Prefix `₹` and suffix `+` static. `10,000` keeps its comma as a static glyph.
- Forward only. Replays **only** after the element has left the viewport entirely; a small upward scroll must not reset it.
- Reduced motion: final transform, no transition. No JS: final number already in the HTML.
- Screen readers receive one text value, never ten stacked digits.

Keep tabular figures so the four columns do not jitter.

## 3. CHANGE — S4 method becomes a split over the image, with layer cards

The six layers and the upstream/downstream pair stop being a ruled list. The section now reads as a split on the veil: **copy left (columns 1–5), cards right (columns 7–12), two abreast.**

| Element | Spec |
|---|---|
| Copy | `d2` max 13ch + lead max 36ch, columns 1–5, vertically centred |
| Layer cards | 6 cards, 2×3, gap 12; numeral (mono 10.5) + name (Inter 600 16) + one line (12.5px, 62% rice) |
| Card surface | `rgba(30,12,17,.84)`, `1px solid rgba(237,231,222,.16)`, radius 12, padding `16px 16px 20px` |
| Hover | border → `rgba(237,231,222,.34)`. No lift, no shadow |
| Upstream / Downstream | two wide cards under the copy: label (11.5px, 50%) + title (Inter 600 13.5px) |
| Forbidden | `backdrop-filter` (frosted glass is a banned trend-swap) |
| Mobile | cards stack under the copy; the band keeps a heavy scrim and stays full-bleed |

**Card lines — APPROVED by the Founder 2026-12-17, as written.** Insert verbatim. Do not reword, do not add a seventh, do not shorten the citation line:
| # | Layer | Line |
|---|---|---|
| 01 | Identity | Who is asking, and in what role. |
| 02 | Policy | What this role is allowed to reach. |
| 03 | Retrieval | Which passages are assembled before the model speaks. |
| 04 | Evaluation | Whether the answer is supported by what was retrieved. |
| 05 | Record | What is kept, so the decision can be reconstructed. |
| 06 | Orchestrator | Which layer is asked, and in what order. |

The three approved method paragraphs stay in the section — do not delete them; place them as the lead block above the cards or keep the single lead and move the paragraphs to a `details` disclosure. **Do not invent a fourth.**

---

## 4. Report additions

```
B-03v3.1
1. Track widths: the four measured numbers above
2. Grid audit: N children of 12-col grids / M declaring a span (must be equal)
3. Odometer: duration/stagger/easing, reset condition, SR text, reduced-motion, no-JS
4. Method: card grid columns, card surface values, confirmation no backdrop-filter
5. Hero status row + price line: confirm dot+word, no pills
6. Diff summary; lint/test/build tails
```
