# B-03 v3.5f — the picture comes back

**To:** Arena 2 · **From:** QUINT account · **Status:** approved by the Founder 2026-12-17 · supersedes the scrim half of v3.5e only
**This file is self-contained.** Part A is the change. Part B is `DESIGN.md` verbatim — build from it, do not fetch it.

---

# PART A — the change

## 1. The finding

On the built Home page the three image bands read as flat dark panels. The Founder's words: *"all the BG images were made very dark in a way that they are no longer visible and looks like plain dark BG."*

Correct, and it is arithmetic rather than opinion. `fig-01.jpg` is 1408×768 with a p99 highlight of **202/255**, a median of 20 and a shadow floor of 6 — a dark render with bright structure. Under a scrim of **α .90** composited over `rgb(18,7,10)`:

| Source | After grade | After α .90 | Reads as |
|---|---|---|---|
| 202 (brightest structure) | 150 | **31** | black |
| 20 (median) | 18 | 18 | black |
| 6 (shadow) | — | 17 | black |

The scrim itself is 18. The brightest thing in the image rendered at 31. The image was not dimmed, it was **deleted** — and deleted on the side of the band where no text sits.

Measured as retention (composite mean light ÷ graded mean light, over x > 46%):

| Render | A — v3.5e | B — this package |
|---|---|---|
| fig-01 · hero | **33%** | **91%** |
| fig-02 · method | **50%** | **93%** |
| fig-05 · limits | **42%** | **92%** |

## 2. Two causes, both ours

**Cause 1 — the .90 zone was given a box that nothing occupies.** v3.5e extended it to the far edge because "several text areas span nearly the whole band". On the built page they do not:

| Band | Type block right edge | Element to its right | .90 stop needed | v3.5e shipped |
|---|---|---|---|---|
| Hero | 45% (status row) | — | 46% | 100% |
| Method | 35% | cards begin 50% | 46% | 100% |
| Limits | 34% | ledger begins 52% | 46% | 100% |

What spans the band is `.veil-in`, a full-width grid wrapper with no text in its right half. The audit measured **the container's box**, so the scrim was made to cover a box no glyph touches.

**Cause 2 — three darkening mechanisms stacked, all global.** `brightness(.95)`, a plum multiply at `.24` over the *whole* surface, and the scrim. Only the scrim needs to be global.

## 3. What to build

**3.1 The scrim keeps its value and loses its extent.**

```css
.veil-l .veil-scrim{background:linear-gradient(100deg,
  rgba(18,7,10,.95) 0%,
  rgba(18,7,10,.92) 30%,
  rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.45) 58%,
  rgba(18,7,10,.18) 74%,
  rgba(18,7,10,.12) 100%)}

.veil-b .veil-scrim{background:linear-gradient(to top,
  rgba(18,7,10,.95) 0%,
  rgba(18,7,10,.92) 30%,
  rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.45) 58%,
  rgba(18,7,10,.18) 74%,
  rgba(18,7,10,.12) 100%)}

@media (max-width:1080px){
  .veil-l .veil-scrim,.veil-b .veil-scrim{background:linear-gradient(170deg,
    rgba(18,7,10,.95) 0%,rgba(18,7,10,.92) 55%,rgba(18,7,10,.90) 100%)}
}
```

Nothing below .90 carries text, so the guarantee is untouched: **5.76 / 5.09 / 4.81 : 1** at rice opacity 1 / .86 / .80 against a pure-white image.

**3.2 Lift the open side; stop darkening it twice.**

```css
.veil-bg img{filter:saturate(.46) contrast(1.18) brightness(1.06)}
.veil-bg::after{opacity:.12}                          /* was .24 — plum multiply */
.veil-bg::before{opacity:var(--matcha-strength,.46)}  /* matcha overlay, unchanged */
```

**3.3 Do not change** type, sizes, colours, spacing, the CTA, the cards, the odometer, the motion map, or the copy.

## 4. The ruler, restated — this is the acceptance test

> Measure the right edge of the **text block** — the `h1` / `h2` / `p` / ledger bounding box — never the grid container and never `.veil-in`. Place the .90 stop at that edge + 10 points, and never below 46%. Where a card, ledger or diagram sits to the right of the copy, the stop lands between the text edge and that element.

Per band, report four numbers and a verdict:

```
band | text right edge % | .90 stop % | stop >= edge+10 (Y/N) | retention % (open zone)
```

**Retention floor — new.** In the open zone (x > stop), take the rendered composite's mean luminance and divide by the graded image's mean luminance. Both from the same band.

- **≥ 75% — pass.** Expected: 91 / 93 / 92 on the three Home renders.
- 60–75% — report and stop.
- **< 60% — fail.** The scrim has crept back over the picture.

A band that passes at one width and fails at another is a FAIL; report both.

## 5. If anyone proposes glassmorphism

The Founder raised it as an option and it is **declined**. Do not implement it if it arrives second-hand.

1. `DESIGN.md §5` bans glass panels on text; B-03 v3.1 forbids `backdrop-filter` by name.
2. It does not work — a blur over a 31/255 image produces a 31/255 smear. The picture stays gone and gains a rectangle.
3. It destroys the proof. A translucent panel's effective alpha depends on what is behind it, so contrast becomes a function of the image — the exact measurement problem v3.5d/v3.5e closed. The .90 rule is provable *because* it ignores the image.
4. It reverses R1: a frosted card on a photograph is an image used as an object.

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

If the build shipped without them, add them now. **Home has no unapproved strings left.** Do not reword them and do not add a seventh.

## 7. Report

```
B-03v3.5f
1. Bands found: N  (list them; count desktop and mobile separately if the scrim differs)
2. Per band: text right edge %, .90 stop %, stop >= edge+10, retention %
3. Retention: bands >= 75% __ / 60-75% __ / < 60% __   (expect 3 / 0 / 0)
4. Grade: confirm saturate(.46) contrast(1.18) brightness(1.06), multiply .12, matcha var unchanged
5. Confirm no backdrop-filter anywhere in the repo
6. Diff check: only veil CSS and grade values changed — no type, spacing, colour, copy or motion
7. Screenshots: hero, method, limits — one per band
```

---

# PART B — `DESIGN.md` verbatim

Build against this text, not against your memory of it. It supersedes every earlier quote of §2.1.

<!-- BEGIN DESIGN.md -->

# DESIGN.md — Quintuple site system

This file is normative. If code disagrees with it, the code is wrong.
Commit verbatim at repo root.

---

## 0. The direction

**World:** a room where the record is kept — paper, plum, ruled hairlines, one lamp.
**Moments:** the full-bleed image bands, and the numbers. Everything else stays quiet.
**Signature:** hairlines that run one step past the grid.
**Never:** uppercase tracked labels, pill badges above a headline, mid-dot metadata strings, image thumbnails, one layout system for a whole page.
**Template test:** substitute a competitor's name. If the page still works, it is not ours.

---

## 1. The spine — four constants

Nothing in the codebase may invent a value outside these.

### 1.1 Grid
`max-width: 1348px` · `12 columns` · `gap: 16px` · page padding `16px`.
Every system — full-bleed, band, split, bento, dark band — snaps to these columns.

### 1.2 Spacing scale
`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128`
Exposed as `--s1…--s10`. Section padding `96` (`--s9`) desktop, `64` on tablet. Cell/card padding `24` (`--s5`). Gutter `16` (`--s4`).
**No literal padding values.** A `padding: 26px` anywhere is a defect.

### 1.3 Type roles — three per section, no more
| Role | Spec |
|---|---|
| `d1` display | Instrument Serif 400, `clamp(40px,5vw,68px)/.97`, `-.02em` |
| `d2` section | Instrument Serif 400, `clamp(28px,3.2vw,42px)/1.03`, `-.014em` |
| `d3` card | Instrument Serif 400, `clamp(21px,1.9vw,26px)/1.14`, `-.006em` |
| `lead` | Inter 400 `17px/1.6`, max 48ch |
| `b` body | Inter 400 `15px/1.62` |
| `meta` | Inter 500 `12px/1.4`, sentence case, 55% ink |

**Serif is display only.** Body, meta, buttons, nav and labels are Inter.
**Mono is numerals only** (`₹10,000`, `180+`, `01`–`06`) — it is a signature, not a label style.
Italic only on an `h1`'s closing phrase. No other italics.

### 1.4 Seam
Systems change only at a `64px` paper gap (`--s8`). A full-bleed band never butts directly against a bento edge.

### 1.5 Surfaces
Radius: `12px` cells and image frames, `6px` buttons, `0` bands.
Palette: paper `#EDE7DE` · white `#FBF7F1` · plum `#3D1219` · plum-deep `#2C1016` · ink `#2A1519` · body `#4E3B3A` · line `rgba(61,18,25,.14)` · rice `#EDE7DE` · matcha `#95CA41` (signal only: live dots, one CTA moment per page).

### 1.6 Signature rule
`.oh` — a hairline that overhangs the content edge by one step (`right: calc(var(--s5) * -1)`). Used on ruled paragraph rows, band dividers and card footers. It is the only decorative device in the system.

### 1.7 Nested grids — the collapse rule
A 12-column grid may only contain **direct children that declare a span**. A child that
declares nothing falls into column 1, which is 1/12 of the page (~110px), and its own
`7fr 5fr` then resolves inside that track: headings wrap one word per line, paragraphs
wrap at eight characters.
- Any wrapper placed inside a 12-column grid must declare `grid-column: 1 / -1` (or an
  explicit span) — never nothing.
- Every grid child gets `min-width: 0`, so an unbreakable word can never force a track
  to min-content.
- A layout rule that looks like a spacing or alignment problem on a narrow column is
  almost always this. Check track width before touching type or padding.

---

## 2. R1 — imagery is a place, never an object

1. Every **generated** image is a **full-bleed section background**. No image cards, tiles, thumbnails, bento image cells, or "featured image" blocks. Ever. The only images that are not full-bleed are real photographs of named people, under §2.2.
2. **Maximum three image bands per page**, and never two adjacent.
3. Every image band uses the **veil** pattern (§2.1): overscanned 118%, directional scrim, content on the same 12-column grid.
4. Type over an image sits only where the scrim is **α ≥ 0.90** — a geometric rule, checked with a ruler, not a photometer (§2.1). Max two columns of text per band.
5. No captions with plate numbers. A short sentence only if the image carries a specific claim.
6. Alt text describes the metaphor in plain words, never the file name.
7. Never a stock, scraped or externally sourced image. No people, faces, hands, text, logos or UI in any *render*. Real photographs of the founders are governed by §2.2.

### 2.1 The veil

**The contrast guarantee.** A fixed scrim over a moving image cannot be proven by sampling
pixels: endpoints do not bound intermediate luminance, and any set of samples misses the
pixels it did not see. So the guarantee is geometric.

> Type is placed only where the scrim is **α ≥ 0.90**. Against a pure-white image that yields
> **5.76 / 5.09 / 4.81 : 1** at rice opacity 1 / .86 / .80. Nothing below .90 may carry text.

**The ruler measures the text, not the container.** Take the right edge of the `h1`/`h2`/`p`/ledger
bounding box — never `.veil-in`, which is a full-width grid wrapper with no text in its right half.
Set the .90 stop at that edge plus 10 points, never below 46%. v3.5e measured the container and had
to hold .90 across the whole band; that erased the image (§2.1.1).

Verification is three numbers per band: text right edge %, .90 stop %, and the **retention** of the
open zone (x > stop). Stop ≥ edge + 10, and retention ≥ **75%** — the composite's mean light divided
by the graded image's mean light, both measured over the open zone. It is a ratio, so a deliberately
dark render passes and a scrimmed one cannot. On the three Home renders, the full-band .90 scrim kept
33 / 50 / 42%; the shipping stop keeps 91 / 93 / 92%.

### 2.1.1 Why α is a value and an extent, not just a value

At α .90 only a tenth of the image survives compositing. `fig-01`'s brightest structure is 202/255;
under .90 over `rgb(18,7,10)` it renders at **31** — against a scrim of 18. The image is not dimmed,
it is deleted. Three mechanisms were stacked and all three were global: `brightness(.95)`, a
full-surface plum multiply at .24, and the scrim. Only the scrim needs to be global.

So: the scrim carries the contrast and stops where the text stops. The grade lifts the open side
rather than dulling it. `backdrop-filter` and glass panels are never the answer — they blur a
31/255 image into a 31/255 smear, they un-prove the contrast (a panel's effective alpha depends on
what is behind it), and they turn the image back into an object.

```css
.veil{position:relative;overflow:hidden;isolation:isolate}
.veil-bg{position:absolute;inset:0;z-index:0}
.veil-bg img{width:100%;height:118%;margin-top:-9%;object-fit:cover;filter:var(--grade-hero)}
.veil-bg::after{content:"";position:absolute;inset:0;background:var(--plum);
  mix-blend-mode:multiply;opacity:.12}
.veil-bg::before{content:"";position:absolute;inset:0;background:var(--matcha);
  mix-blend-mode:overlay;opacity:var(--grade-matcha,.46)}
.veil-scrim{position:absolute;inset:0;z-index:1;pointer-events:none}
/* .90 zone runs to 46% so any text block that spans the band is still covered */
.veil-l .veil-scrim{background:linear-gradient(100deg,
  rgba(18,7,10,.95) 0%,rgba(18,7,10,.92) 30%,rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.45) 58%,rgba(18,7,10,.18) 74%,rgba(18,7,10,.12) 100%)}
.veil-b .veil-scrim{background:linear-gradient(to top,
  rgba(18,7,10,.95) 0%,rgba(18,7,10,.92) 30%,rgba(18,7,10,.90) 46%,
  rgba(18,7,10,.45) 58%,rgba(18,7,10,.18) 74%,rgba(18,7,10,.12) 100%)}
.veil-in{position:relative;z-index:2;max-width:1348px;margin:0 auto;padding:0 16px;width:100%}
```

Below 1080px the scrim is a single directional gradient that stays at or above .90 across the
whole band (`170deg: .95 → .92 55% → .90 100%`), and the band loses its fixed `min-height`.
It stays full-bleed.

The **image grade** is one recipe, four strengths, CSS only:

```css
--grade-hero:    saturate(.46) contrast(1.18) brightness(1.06);  /* matcha .46 */
--grade-method:  saturate(.46) contrast(1.18) brightness(1.06);  /* matcha .34 */
--grade-calm:    saturate(.46) contrast(1.18) brightness(1.06);  /* matcha .22 */
/* the plum multiply is .12, not .24 — it tints the palette, it does not darken the picture */
```

---

### 2.2 Portrait exemption — founders only

Generated imagery is never a portrait (R1.7). **Real photographs of named people are the one
exception, and only on About.**

- One portrait per founder, in its own column inside a split section. Never full-bleed, never
  a background, never a card, never a bento cell, never cropped into a banner or a band.
- Max 40% of the section width. Natural grade: no matcha wash, no duotone, no plum multiply.
  A face is not a surface we tint.
- Square corners, one portrait per person, no hover effect, no overlay text.
- Alt text is the person's name and role.
- If a portrait is not available, the section is text-only. Never a placeholder silhouette,
  never a generated face, never a stand-in.

---

## 3. Six systems — one per section, never mixed inside a section

| System | Use when | Never |
|---|---|---|
| **Full-bleed image** | one decisive claim, one action | putting two messages in it |
| **Divided band** | evidence, numbers, status | wrapping the items in cards |
| **Split 7/5** | an argument beside its supporting detail | equal 50/50 columns |
| **Bento** | 4–6 comparable objects | an image cell, or more than 6 objects |
| **Dark full-bleed** | confrontation: limits, security, warnings | using it for ordinary content |
| **Sticky rail + column** | long reading with a fixed anchor | more than one rail per page |

A page uses at least three different systems. A page using one system throughout is a defect.

### 3.1 Cards over a veil
Allowed only when the cards are the *content* of an image section (e.g. the governance
layers over the field image), never to decorate text.
Recipe: `background: rgba(30,12,17,.84)` · `border: 1px solid rgba(237,231,222,.16)` ·
`border-radius: 12px` · `padding: 16px 16px 20px` · hover border `rgba(237,231,222,.34)`.
**No `backdrop-filter`** — frosted glass is the trend-swap the banned list forbids. The
card is a machined panel, near-opaque, with a hairline edge.
Layout: the image section becomes a split — copy in columns 1–5, cards in columns 7–12,
two abreast. Two supporting cards (`Upstream`, `Downstream`) sit under the copy.

---

## 4. Motion contract — mandatory, on every section

**Rule M1.** Every section declares at least one *scroll-linked* behaviour. A section that only appears is incomplete.

**Rule M2.** Every scroll-linked behaviour is a **pure function of scroll position** (`p`), so it reverses when the user scrolls up. A class toggle on entry is banned. `toggleActions` must never be `"play none none none"`.

**Rule M3.** Three primitives only:
| Primitive | Use |
|---|---|
| **scrub** | continuous, position-linked: parallax, masks, draws, keyed opacity |
| **toggle-reverse** | enter/exit transitions that should resolve |
| **play-once** | **odometer numerals only** — see §4.1. A number rolling backwards reads as a bug |

**Rule M4.** Budget: at most **two** scroll-linked effects per viewport; no continuous or idle animation; hover motion only on interactive elements.

**Rule M5.** One owner per property. A load timeline and a scrub never animate the same property on the same element.

**Rule M6.** No two sections on a page share the same primary behaviour.

**Rule M7.** Under `prefers-reduced-motion: reduce` every scrub is skipped, every element sits at its end state, sticky/pin becomes `position: static`. Nothing is left mid-transition.

**Rule M8.** Nothing depends on JS to be readable. A `js` class on `<html>` scopes all motion CSS; without JS the page is final-state visible.

### 4.1 Odometer numerals
Numbers roll, they do not fade or count.
- Each digit is a 1em window over a column of `0–9`; the column translates to `-Nem`.
- Duration `1.15s`, easing `cubic-bezier(.16,.84,.44,1)`, `70ms` stagger per digit,
  left to right. Prefix (`₹`) and suffix (`+`) are static.
- **Forward only.** No reverse, ever — this is the one exception to M2.
- It may **replay only after the element has left the viewport entirely**. It never
  replays on a small upward scroll.
- Reduced motion: set the final transform with no transition.
- No JS: the final number must already be in the HTML.
- Accessibility: the digits are `aria-hidden`; a visually hidden text node carries the
  real value (`180+`). A screen reader must never receive a column of 0–9.

**Rule M9.** Only `transform` and `opacity` animate, plus `clip-path` for wipes. `will-change` on at most four elements. `ScrollTrigger.refresh()` after fonts and image decode.

---

## 5. Banned tells (audit list)

Uppercase tracked labels · pill badges above a headline · mid-dot metadata strings · plate numbers and captions · chapter numerals (`04 /`) · drop shadows on cards · gradient text · glass panels on text · emoji · more than one accent colour per screen · centring a composition to hide an empty column · an empty grid cell · any literal spacing value · a competitor's name fitting the layout.

---

## 6. Definition of done for any page

1. At least three of the six systems, each justified by its content.
2. Every section carries a declared motion behaviour in its build package's motion map.
3. Scroll down then up: everything reverses except count-ups.
4. Reduced motion: everything resolves instantly, nothing hides.
5. Imagery: full-bleed only, ≤3 bands, never adjacent. Only About carries portraits (§2.2).
6. No literal spacing values; no uppercase labels; no pills above headlines.
7. Substituting a competitor's name breaks the page.
8. Every component is one from §7. A page does not invent a second card, a second button or a
   second footer.

---

## 7. The component register — what Home established

Home is the reference build. Every later page uses these components and **invents none of
its own.** A page that needs something new proposes it here first, so the register stays the
single source.

| Component | Where it lives | Rule |
|---|---|---|
| **Card (elevation L1)** | any card, any page | `#FCF3E6`, border `rgba(61,18,25,.09)`, radius 16, pad 32 (24 on stat cells), shadow `0 1px 1px rgba(61,18,25,.03), 0 10px 28px -12px rgba(61,18,25,.13), inset 0 1px 0 rgba(255,255,255,.75)`, hover `--lift:-2px`. Dark surface: rice film 6%, border `rgba(247,233,215,.13)`, top highlight .07. **One elevation site-wide** — nothing else is elevated |
| **Card title** | card top | Instrument Serif `d3`. Never Inter, never uppercase, never tracked |
| **Primary CTA** | one per page | plum fill + `inset 0 -3px 0 0 var(--matcha)`; rice fill on dark. Header buttons carry no inset. Matcha is never a button fill |
| **Input** | forms | `#FCF3E6`, border `rgba(61,18,25,.12)`, radius 10, no shadow |
| **Logo plate** | header, footer, over images | the unmodified PNG (SHA `df830b5…a314`) on a `--logo-bg` plate, radius 9px at 1.28× padding, rendered 72 / 44 / 32px. `--logo-bg`: plum on rice · rice on plum · `rgba(20,8,12,.72)` over an image. The artwork is never recoloured, re-cut or redrawn |
| **Image band** | ≤3 per page | §2.1. Full-bleed, veil, grade, α ≥ .90 under type |
| **Status row** | hero | sentence case, no bullets, no pills: `Academy live` · `Campus pilot` · `Distribution, one customer` · `Studio engaging` |
| **Ledger row** | limits, any list of rows | hairline `rgba(247,233,215,.2)`, label column 120px + 1fr, no table borders, no zebra |
| **Odometer numerals** | any number that counts | §4.1. Digits roll; never a fade, never a count-up |
| **Footer** | every page | five social links as **text**, never five tiles. No elevation |
| **Divided band** | values, specs | hairline rules, no boxes, no fills |

**Type roles stay three per section** (§1.3): a display line, a body, a meta. Four is a defect.

**Motion ledger** — seven sections, seven different behaviours, none repeated: S1 scale · S2 band
lines · S3 pin · S4 counter-parallax · S5 bento stagger · S6 zoom-out + row y-stagger · S7 wipe.
A new page may reuse a behaviour but not adjacent to itself, and never on the whole page.

**Page plan.** Before any page is built, its package states: the systems per section, the motion
per section, which §7 components are used, and every string with its register ID. No plan, no build.

---

## 8. One property, one writer

Three defects in one week had the same shape: two systems writing the same thing.

| Property | Writers that collided | Outcome |
|---|---|---|
| `grid-column` | page grid + section wrapper | track collapsed to 110px, headings one word per line |
| `transform` | scroll scrub + `:hover` | hover silently overwrote the scrub |
| scrim alpha | per-band grade + contrast fix | two sources of truth for the same number |

**The rule.** Any property may have exactly one writer. A second system that needs to influence
it composes through a custom property instead of writing it:

```css
.card{ --scroll-y:0px; --lift:0px; transform:translate3d(0,calc(var(--scroll-y) + var(--lift)),0) }
.card:hover{ --lift:-2px }
```
```js
el.style.setProperty('--scroll-y', `${y}px`)   // never el.style.transform = …
```

The same applies to gaps, spacing and colour: if two rules set the same value, one of them is
wrong and the other is about to be surprised. Before adding a rule, ask which existing writer
owns that property.

<!-- END DESIGN.md -->
