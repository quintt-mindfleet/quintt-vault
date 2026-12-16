# B-03 v3.5 — brand application pass

Applies to **every page**, not only Home. Supersedes the surfaces, image grade and CTA rules in v3/v3.4.
Self-contained: `DESIGN.md` amendments are carried in full at §2. Nothing is pulled from another repo.

---

## 0. Five changes

| # | Change | Scope |
|---|---|---|
| 1 | Rice becomes `#F7E9D7`; `#EDE7DE` is retired | all CSS |
| 2 | Cards lose their white fill — hairline only | all card/bento/cell surfaces |
| 3 | Official logo placed unmodified on an adaptive plate | header, footer, any dark context |
| 4 | Matcha enters the imagery, applied in CSS per section | the three Home bands, and every page image |
| 5 | Footer carries five social links as text | footer |
| 6 | Primary CTA takes a 3px matcha underscore | every primary button |

**Hard rules.** The logo file is never edited, recoloured, cropped, flattened or redrawn. Matcha is never body text (`1.63:1` on rice). No icon tiles in the footer. No new spacing values.

---

## 1. Assets

1. Place the supplied file unmodified at **`public/brand/logo-quint.png`**. Do not resize the source, do not convert to WebP, do not strip its alpha, do not run it through any optimiser that changes pixels.
2. Serve it at display size via CSS (`width/height` in CSS, `width`/`height` attributes for layout stability).
3. `<img alt="Quintuple">` in the header; `alt=""` where a wordmark sits beside it.
4. If a PNG of a different aspect arrives later, honour `object-fit: contain` inside the plate — never stretch.
5. **One file, one treatment.** There is no "light version" and no "dark version". The plate provides contrast.

---

## 2. `DESIGN.md` amendments — replace these sections verbatim

### §1.5 Surfaces (replaces the existing §1.5)

```md
### 1.5 Surfaces
Radius: 12px cells and image frames, 6px buttons, 0 bands.
Palette — three values, no more:
  plum   #3D1219   (dark fields, primary button fill, body ink on light)
  rice   #F7E9D7   (the single light surface, and light text on plum)
  matcha #95CA41   (signal only: live dots, primary-button underscore, image grade)
`#EDE7DE` and `#FBF7F1` are retired. `#EDE7DE` was not the approved rice; `#FBF7F1` was a
fourth neutral painted on cards. Both must disappear from the codebase.
Cards have no fill: `background: transparent` with `1px solid rgba(61,18,25,.18)` on rice,
`rgba(247,233,215,.16)` on plum. Depth comes from the hairline, never from a lighter box.
Text on rice: ink #2A1519 (14.42:1), body #4E3B3A (8.75:1).
Text on plum: rice #F7E9D7 (13.54:1), secondary rice at 72% (7.0:1).
matcha on rice is 1.63:1 — it is never text and never an outline for text.
Focus ring: 0 0 0 2px #F7E9D7, 0 0 0 4px #3D1219.
```

### §2.2 Image grade (new section, after §2.1)

```md
### 2.2 Image grade — matcha in the picture
One recipe for every image on the site. Strength is a per-section multiplier, never a new
recipe; the whole set shifts together.
  img          filter: saturate(.40) contrast(1.14) brightness(.95)
  plum layer   background #3D1219, mix-blend-mode: multiply, opacity .24
  matcha layer background #95CA41, mix-blend-mode: overlay,  opacity var(--matcha-strength)
Strength by section: hero .46 · method .34 · limits .22 · product/security pages .34.
Never above .46: past that the photograph becomes a green photograph rather than an
institutional image carrying a green light. Never below .22 on a page that shows the brand;
at .22 the cast is present but subordinate.
The grade is CSS on the container. It is never baked into the exported files, so changing
one number changes the set.
```

### §7 Logo (new section)

```md
## 7. Logo
The mark is official artwork: a metallic ivory knot on transparency. It is never edited.
1. Every placement sits it on a plate: a rounded square, radius 9px, sized 1.28× the mark,
   filled `var(--logo-bg)`.
2. `--logo-bg` is set per context — plum on rice, rice on plum, `rgba(20,8,12,.72)` over an
   image. Never a fixed colour, never black, never matcha.
3. Sizes: 72px plate in the footer and large placements, 44px header, 32px compact header.
4. No border on the plate, no shadow, no gradient. The plate is a colour, nothing else.
5. Wordmark: `quintuple` in Instrument Serif beside the plate. No `TECHNOLOGY` subline —
   tracked capitals are banned and at 8px it is illegible.
```

---

## 3. Card and cell surfaces

Every surface that currently paints `--white` or `#FBF7F1` becomes transparent with a hairline:

| Context | Border | Fill |
|---|---|---|
| Card / bento cell on rice | `1px solid rgba(61,18,25,.18)` | none |
| Card on plum | `1px solid rgba(247,233,215,.16)` | none |
| Dashed "note" cell | `1px dashed rgba(61,18,25,.28)` | none |
| Inputs / selects | `1px solid rgba(61,18,25,.22)` | `rgba(247,233,215,.5)` |
| Code / mono blocks | `1px solid rgba(61,18,25,.14)` | none |

Remove every `background: white`, `background: var(--white)`, `#FBF7F1`, `#fff` used as a card fill. `background: #fff` on a button hover may stay only where the button itself is rice.

---

## 4. Logo implementation

```html
<a class="brand" href="/">
  <span class="logo-plate" style="--logo-bg: var(--plum)">
    <img src="/brand/logo-quint.png" width="44" height="44" alt="Quintuple">
  </span>
  <span class="brand-word">quintuple</span>
</a>
```
```css
.logo-plate{
  display:inline-grid;place-items:center;flex:0 0 auto;
  width:var(--logo-size,44px);height:var(--logo-size,44px);
  border-radius:9px;background:var(--logo-bg,var(--plum));overflow:hidden;
}
.logo-plate img{width:72%;height:72%;object-fit:contain}
.brand{display:inline-flex;align-items:center;gap:10px}
.brand-word{font-family:var(--serif);font-size:22px;letter-spacing:-.01em;color:var(--plum)}
```
| Context | `--logo-size` | `--logo-bg` |
|---|---|---|
| Header on rice | 44px (32px below 768) | `var(--plum)` |
| Footer on plum | 44px | `var(--rice)` |
| Over an image | 44px | `rgba(20,8,12,.72)` |
| Mobile header | 32px | `var(--plum)` |

Delete the existing logo treatment, including any dark tile, background image or border, and the `TECHNOLOGY` subline.

---

## 5. Image grade implementation

```css
.veil-bg img{filter: saturate(.40) contrast(1.14) brightness(.95)}
.veil-tint{position:absolute;inset:0;background:var(--plum);mix-blend-mode:multiply;opacity:.24}
.veil-matcha{position:absolute;inset:0;background:var(--matcha);mix-blend-mode:overlay;
  opacity:var(--matcha-strength,.34)}
.veil-l{--matcha-strength:.46}   /* hero */
.veil-m{--matcha-strength:.34}   /* method, product pages */
.veil-d{--matcha-strength:.22}   /* limits, security */
```
Order of layers inside `.veil-bg`, bottom to top: `img` → `.veil-tint` → `.veil-matcha` → `.veil-scrim` → content.
`isolation: isolate` on `.veil` is required or the overlay leaks into the scrim.
Contrast is re-checked after the grade: scraped text-over-image must stay ≥ 4.5:1.

---

## 6. CTA

```css
.btn-primary{
  background:var(--plum);color:var(--rice);border:1px solid var(--plum);
  box-shadow:inset 0 -3px 0 0 var(--matcha);       /* the accent */
  border-radius:6px;padding:12px 20px;font-size:14px;font-weight:500;
}
.on-dark .btn-primary{
  background:var(--rice);color:var(--plum);border-color:var(--rice);
  box-shadow:inset 0 -3px 0 0 var(--matcha);
}
.btn-primary:hover{background:#4A1720}
.on-dark .btn-primary:hover{background:#fff}
.btn-secondary{
  background:transparent;color:var(--plum);border:1px solid rgba(61,18,25,.24);
}
.on-dark .btn-secondary{color:var(--rice);border-color:rgba(247,233,215,.34)}
```
- The underscore is 3px and part of the button, not a separate element.
- Matcha never fills a button.
- One primary per viewport; the header buttons stay plum fill **without** the underscore (the header is chrome, not an action statement).
- Focus ring per §1.5 survives on both variants.

---

## 7. Footer socials

1. Recover the real URLs from the existing footer in this repo:
```bash
grep -rniE "facebook|instagram|youtube|twitter|x\.com|linkedin" src/ | grep -oE "https?://[^\"' )]+" | sort -u
```
2. Render five text links, in this order: **LinkedIn · Facebook · Instagram · X · YouTube**, under the wordmark block, above the bottom rule.
3. Style: 13px Inter 500, `rgba(247,233,215,.82)`, `border-bottom: 1px solid rgba(247,233,215,.22)`, hover rice + full-opacity border, `gap: 24px`, `flex-wrap: wrap`.
4. `target="_blank" rel="noopener noreferrer"` on all five; `aria-label` naming the platform.
5. **No icon tiles, no boxes, no brand glyphs, no emoji.**
6. Any existing icon row is deleted, not hidden.
7. Report the five resolved URLs verbatim in the report. If a channel has no URL in the repo, say so and render nothing for it — do not invent a handle.

---

## 8. Accessibility re-check (report the measured values)

| Pair | Minimum | Expected |
|---|---|---|
| ink `#2A1519` on rice `#F7E9D7` | 4.5 | 14.42 |
| body `#4E3B3A` on rice | 4.5 | 8.75 |
| rice on plum | 4.5 | 13.54 |
| rice 72% on plum | 4.5 | 7.0 |
| matcha on plum | 4.5 | 8.32 |
| **matcha on rice** | — | **1.63 — never text, never outline** |
| text over graded image | 4.5 | measure and report |

---

## 9. Acceptance checklist

1. `grep -rn "EDE7DE" src/` → **zero**. `grep -rni "FBF7F1" src/` → zero.
2. Every card/bento cell: `background: transparent` (or no background), hairline border present. Grep for `background:` inside card components and report each hit with its justification.
3. Logo: file present at `public/brand/logo-quint.png`, byte-identical to the supplied file (report `sha256sum`); **no** other logo variant committed; no `TECHNOLOGY` subline; no tile/border/background-image on the plate besides `--logo-bg`.
4. Plate measured in all four contexts: report computed `background` and rendered size for header, footer, mobile header, over-image.
5. Image grade: `--matcha-strength` resolves to `.46 / .34 / .22` in the three Home bands; report the computed opacity on each `.veil-matcha`.
6. `isolation: isolate` present on `.veil`; report the computed value.
7. Primary buttons: report computed `box-shadow` on a rice-context and a plum-context primary. Header buttons must **not** carry the underscore.
8. Footer: five links, five distinct `href`s, all `target=_blank rel=noopener`, no `<svg>`, no icon font. Paste the five URLs.
9. Contrast table from §8, measured, not assumed.
10. No `text-transform: uppercase` anywhere in shared CSS.
11. Reversal test unchanged and re-run: scrolling up through all seven Home sections reverses every scrubbed effect except the odometer.
12. 390 / 768 / 1440 / 1920: no horizontal overflow; logo plate 32px at 390; hairline cards do not collapse.
13. lint / test / build tails; diff summary; no deploy, CI, sitemap, Supabase or `.env` changes.
14. PR open, not merged.

---

## 10. Report format

```
B-03v3.5 REPORT
1. sha256 of the committed logo + confirmation it is byte-identical
2. Palette greps: EDE7DE / FBF7F1 / white-as-fill — each count
3. Card surface audit: every `background:` on a card, value + justification
4. Logo plate: computed background + size in four contexts
5. Image grade: computed matcha opacity per band + isolation value
6. CTA: computed box-shadow, rice and plum contexts; header buttons excluded
7. Footer: five URLs verbatim, target/rel confirmed
8. Contrast: the §8 table with measured values
9. Home reversal re-test, section by section
10. Responsive 390/768/1440/1920
11. Checklist 1–14: PASS/FAIL + evidence
12. Deviations
```
