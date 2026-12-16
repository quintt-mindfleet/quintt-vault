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

1. Every image is a **full-bleed section background**. No image cards, tiles, thumbnails, bento image cells, or "featured image" blocks. Ever.
2. **Maximum three image bands per page**, and never two adjacent.
3. Every image band uses the **veil** pattern (§2.1): overscanned 118%, directional scrim, content on the same 12-column grid.
4. Type over an image sits only on the scrimmed side. Max two columns of text per band.
5. No captions with plate numbers. A short sentence only if the image carries a specific claim.
6. Alt text describes the metaphor in plain words, never the file name.
7. Never a stock, scraped or externally sourced image. No people, faces, hands, text, logos or UI in any render.

### 2.1 The veil
```css
.veil{position:relative;overflow:hidden;isolation:isolate}
.veil-bg{position:absolute;inset:0;z-index:0}
.veil-bg img{width:100%;height:118%;margin-top:-9%;object-fit:cover;
  filter:saturate(.62) contrast(1.06) brightness(.9)}
.veil-bg::after{content:"";position:absolute;inset:0;background:var(--plum);
  mix-blend-mode:multiply;opacity:.16}
.veil-scrim{position:absolute;inset:0;z-index:1;pointer-events:none}
/* type side heavy, calm side open */
.veil-l .veil-scrim{background:linear-gradient(100deg,rgba(18,7,10,.95) 0%,rgba(18,7,10,.86) 34%,rgba(18,7,10,.46) 62%,rgba(18,7,10,.24) 100%)}
.veil-b .veil-scrim{background:linear-gradient(to top,rgba(18,7,10,.96) 0%,rgba(18,7,10,.82) 38%,rgba(18,7,10,.42) 72%,rgba(18,7,10,.30) 100%)}
.veil-in{position:relative;z-index:2;max-width:1348px;margin:0 auto;padding:0 16px;width:100%}
```
On viewports below 1080px the scrim becomes a single heavy directional gradient and the band loses its fixed `min-height`. It stays full-bleed.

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
5. Imagery: full-bleed only, ≤3 bands, never adjacent.
6. No literal spacing values; no uppercase labels; no pills above headlines.
7. Substituting a competitor's name breaks the page.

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
