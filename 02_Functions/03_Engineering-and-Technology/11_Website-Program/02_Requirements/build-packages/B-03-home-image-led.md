# B-03 — Home, image-led editorial system (supersedes B-01/B-02 visual layer)

- package: B-03 of the build sequence · **supersedes the visual layer of B-01 and B-02** (chrome look, type, palette usage, section styling). B-02's copy decisions and section order survive.
- repo: `quintt-ai/quintt` · current branch has B-02's implementation (PR #26, unmerged). Work on that branch; do not merge to `main` yourself.
- approved reference: `wireframes/plate-03-image.html` (the Founder approved this screen as the target).
- status: ISSUED — **two-gate package. STOP at Gate 1.**

---

## 0. The change in one paragraph

The site stops being a dark plum field with hairline code-art and becomes an **image-led editorial system**: large concept renders on near-black, a serif display face, small dense body text, floating chrome, and figures that carry printed captions. Ratio: **65% image, 25% type, 15% chrome**. Motion is scroll-linked throughout. Copy does not change — every approved string from the previous Home package stays exactly as it was.

---

## 1. Hard constraints

1. **No new runtime dependencies except fonts.** Allowed to install: `@fontsource/instrument-serif`, `@fontsource/inter` (repo already uses `@fontsource/*`). `gsap` + `ScrollTrigger` are already installed and are the motion engine. No Three.js, no three-fiber, no Rive, no Motion/framer-motion, no new animation library.
2. **No stock photography, no scraped images, no external image URLs.** Every image is generated in this package and committed to `public/media/home/`.
3. **No scene imagery** — no people, faces, hands, offices, desks with humans, product UI mock-ups, or anything that could be mistaken for a photograph of a real event. Only concept renders (§3).
4. **Do not touch:** `vercel.json`, `vite.config.ts` Nitro/deploy settings, `.github/workflows/ci.yml`, `scripts/public-routes.mjs`, `scripts/generate-sitemap.mjs`, Supabase config/functions/migrations, `.env*`.
5. **Reduced motion is a release gate.** Every animated element resolves to its final state under `prefers-reduced-motion: reduce` — visible, positioned, no transition.
6. **No content behind motion.** Nothing may be `opacity: 0` in the SSR HTML until JS runs; if JS never runs, every section must still be fully readable (the existing `scripting: none` guard must cover the new components).
7. **Performance:** home route LCP ≤ 2.5s on 4G throttle; hero image preloaded; every other image lazy; total image weight on Home ≤ 900 KB across all breakpoints.
8. Keep `npm run lint`, `npm test`, `npm run build` green.

---

## 2. The system (this is the whole design vocabulary — nothing outside it)

**Palette**

| Token | Value | Use |
|---|---|---|
| `--paper` | `#EDE7DE` | page background |
| `--white` | `#FBF7F1` | cards, sheets |
| `--plum` | `#3D1219` | ink, dark panels, footer |
| `--ink` | `#2A1519` | headings on paper |
| `--body` | `#4E3B3A` | body copy on paper |
| `--line` | `rgba(61,18,25,.14)` | hairlines |
| `--matcha` | `#95CA41` | **signal only** — chips, focus, one accent per screen. Never a background wash, never body text |

**Type**

| Role | Face | Size / behaviour |
|---|---|---|
| Display (h1) | **Instrument Serif 400** | `clamp(42px, 6.4vw, 96px)`, `line-height: .96`, `letter-spacing: -.012em`, `max-width: 16ch`; italic allowed for the closing phrase of the h1 only |
| Section (h2) | Instrument Serif 400 | `clamp(32px, 4.2vw, 60px)`, `line-height: 1.02` |
| Lede | Inter 400 | `clamp(15px, 1.25vw, 17px)`, `line-height: 1.62`, `max-width: 46ch` |
| Body | Inter 400 | 15.5px / 1.65 |
| Card title | Inter 600 | 18px, `-.01em` |
| Label / caption / numeral | IBM Plex Mono 400 | 9.5–10.5px, `letter-spacing: .17–.24em`, uppercase |

Install fonts via `@fontsource`, self-hosted, `font-display: swap`. **Atkinson Hyperlegible stays on the six legal/utility pages only** (`/privacy /terms /refunds /cookies /grievance /accessibility`) — do not remove the package.

**Chrome (replaces the current header/footer site-wide)**

- Header: **fixed**, `top: 16px`, `inset-inline: 20px`, max-width 1320px, `background: rgba(251,247,241,.90)`, `backdrop-filter: blur(12px)`, radius 9px, padding `10px 10px 10px 18px`, soft shadow. Contents, left→right: wordmark `quintuple` in Instrument Serif 22px with a 9px plum dot; a 2-line micro-label `GOVERNANCE-FIRST / AI INFRASTRUCTURE` in mono 8.5px with a hairline separator; four nav items (Home · Academy · Products · Company) at 12.5px, hover = 6% plum tint; `Enrol` as a **small dark button** (radius 5px, 11px×19px padding) — **no matcha pill**.
- Header is solid from the start (the floating bar works over both dark heroes and paper pages). Do not re-implement the old transparent-over-hero mode.
- Footer: dark `#241114` panel, radius 10px, inset in the page with 28px gutters; serif wordmark; three mono-headed link columns; base row with copyright and legal links.
- Page progress: 2px bar at the very top, plum on 10% plum track.

**Figures — the rule that makes renders read as institution**

Every image lives in a `.fig` wrapper:

```css
.fig img { filter: saturate(.60) contrast(1.07) brightness(.92); }
.fig::after { background: var(--plum); mix-blend-mode: multiply; opacity: .14; }
```

Every figure carries a printed caption in the bottom gradient: mono 9.5px, `.17em`, rice at 62%, format `FIG. 0N — <METAPHOR IN CAPS>`, with the plate number bolded. Captions are **mandatory**, and they are the alt text's sibling (see §5).

**Motion vocabulary (GSAP ScrollTrigger; exact values)**

| Behaviour | Spec |
|---|---|
| Headline entrance | words rise out of a per-word mask: `y: 112% → 0`, 950ms, `cubic-bezier(.16,.84,.44,1)`, stagger 40ms, once |
| Block reveal | `opacity 0→1`, `y: 20px→0`, 800ms same ease, stagger in 90ms steps by DOM order, once |
| Hero image | scale `1.06 → 1.12` and `y: 0 → 4%` scrubbed across the first viewport |
| Figure parallax | `y` at factor `0.05–0.10` of distance from viewport centre; images are pre-overscanned (`height: 118%`, `margin-top: -9%`) so no gap appears |
| Band quote | pinned for one viewport height, quote opacity `0.35 → 1` scrubbed over the pin |
| Count-up | 1100ms, cubic ease-out, register-backed numbers only, ends on the exact value |
| Hover | buttons lift 2px, 300ms; links tint only. Nothing else moves on hover |

Nothing loops. Nothing bounces. No blur-in, no scale-in on text, no parallax above 0.10.

---

## 3. Image production — **GATE 1**

### 3.1 If you cannot generate images

If this environment has **no image-generation tool**, do not improvise and do not substitute stock, gradients or placeholders. Instead: post the four prompt blocks below in your report, mark Gate 1 as BLOCKED, and stop. The Founder will supply files.

### 3.2 What to generate

Four slots, **two candidates each** (composition variants, identical meaning), 8 images total.

| Slot | Metaphor | The sentence it serves | Aspect | Section |
|---|---|---|---|---|
| A | The filter | *AI infrastructure your institution can defend* | 16:9 | Hero |
| B | The archive | *the answer is a record rather than a reconstruction* | 21:9 | Why-now band |
| C | The field | *Governance built outside the model* | 4:3 | Method |
| D | The threshold | *What we cannot show you yet* | 4:3 | Limits |

### 3.3 Shared prompt prefix (prepend to every prompt)

```
Cinematic architectural render, no people, no faces, no hands, no text, no logos, no UI.
Real materials with visible depth and weight: frosted or cast glass, brushed steel, honed dark stone,
taut fine thread, dust, thin atmospheric haze.
Light: one soft key, deep shadow elsewhere, one small warm bounce.
Palette: near-black charcoal with a deep plum-brown undertone (#1A0E12 to #3D1219); pale warm-white
highlights; at most the faintest green cast; no second hue; everything else desaturated.
Camera: medium format, 85mm, shallow depth of field, high dynamic range, fine natural grain,
restrained editorial grade. Quiet, engineered, expensive, institutional — a technical plate, not a
sci-fi illustration.
Avoid: neon, cyan or purple-blue colour, saturated gradients, lens flare, glowing orbs, holograms,
circuit-board patterns, sparks, particle confetti, HDR halos, oversharpening, plastic CGI sheen,
symmetrical product-shot lighting, movie-poster drama, any text or watermark.
```

### 3.4 Slot prompts

**A1 — The filter (hero, 16:9)**
```
A solitary installation in a vast empty near-black gallery. In the RIGHT half stands a tall
rectangular pane of thick cast glass — visibly deep, like a block of ice, faint milky striations
inside — held in a heavy dark brushed-steel frame on a polished charcoal stone floor with a dim
reflection. Through the dark air on the LEFT, about fourteen fine restless filaments of pale
warm-white light converge and pass into the glass; on the right a SINGLE filament emerges alone,
thin, slightly sagging, ending a short distance from the frame. The LEFT THIRD of the frame is
empty near-black space in deep shadow, reserved for text. The key light rakes from behind the
glass, as a lamp behind frosted glass.
```

**A2 — The filter, second composition (hero, 16:9)**
```
The same idea at a steeper three-quarter angle: the cast-glass pane seen from 40 degrees so its cut
edge catches a thin line of light; the tangle of filaments enters low from the left and bends
upward into the glass; the single exiting filament crosses the lower right and stops. The upper
left third is empty near-black, in shadow, reserved for text.
```

**B1 — The archive (why-now, 21:9)**
```
A dark room of identical square stone columns receding in a strict grid, every face closed and
shadowed except ONE, which is lit from within and slightly ajar, revealing pale light and the edge
of a flat surface inside. Low camera, wide frame, strong perspective.
```

**B2 — The archive, second composition (why-now, 21:9)**
```
A long wall of identical dark ledgers standing shoulder to shoulder on a stone shelf, seen
edge-on; every spine is unlit and uniform except one, pulled a few centimetres out, with pale light
bleeding from the gap. Shallow depth of field, the lit gap in the right third, the left two thirds
in shadow and available for text.
```

**C1 — The field (method, 4:3)**
```
A dark monolithic wall of honed stone; in front of it a sparse three-dimensional field of small
spheres suspended at different depths on near-invisible vertical threads — some matte black, some
polished steel, a few softly lit. A handful of taut filaments connect them; most connections stay
dark. Ordered coordination, not a diagram: human scale, precise spacing, focus falling off behind.
```

**C2 — The field, second composition (method, 4:3)**
```
A machined dark plinth holding vertical steel rods of different heights, connected by extremely
fine taut wires; nearly all the wires are unlit and barely visible, two are catching pale light.
One rod is slightly taller than the rest and sits alone. Seen from a low side angle on a dark stone
floor, deep shadow behind.
```

**D1 — The threshold (limits, 4:3)**
```
A tall rectangular steel doorway set flush into a dark board-formed concrete wall, seen straight
on and slightly off-centre. The opening is closed by a slab of thick milky glass; pale warm-white
light spills out around the whole frame and across the polished concrete floor, but nothing can be
seen through the panel.
```

**D2 — The threshold, second composition (limits, 4:3)**
```
A row of identical steel doors in a dark concrete corridor, all closed and unlit except one at the
far end, where pale light bleeds out from under the door and along its edges. Strong receding
perspective, everything else in shadow.
```

### 3.5 Generation rules

- Highest resolution the tool offers, then **downscale** — never upscale.
- Save raw candidates as `review/fig-A1.jpg` … `review/fig-D2.jpg` (JPG quality 92, sRGB).
- Reject and regenerate if: any text appears, any cyan/purple bloom, the glass looks like plastic, or a filament runs to the frame edge (slot A).
- Add `review/` to `.gitignore`.

### 3.6 Gate 1 deliverable: a review page

Create `review/figures.html` — **local only, not shipped, not a route** (Vite serves repo-root files in dev). For each slot: the two candidates side by side at equal size, labelled `A1` / `A2` etc., with the caption text that will appear beneath it, and a one-line meaning. Dark background, no styling beyond a grid.

Then **STOP**. Report the paths and wait for the Founder to name one candidate per slot.

---

## 4. Integration — **GATE 2** (only after the Founder picks)

### 4.1 Assets

For each chosen image produce WebP at 960 / 1600 / 2560 widths into `public/media/home/`:
`fig-01-960.webp` … `fig-04-2560.webp`. Each ≤ 220 KB at 1600. Never ship the raw JPG.

Render with `<picture>`/`srcset` + `sizes`, `width`/`height` set to prevent CLS, `decoding="async"`.
Hero: `<link rel="preload" as="image" imagesrcset=… >` in the route head. All others: `loading="lazy"`.

### 4.2 Section-by-section layout (exact)

**S1 · Hero** — `.hero` `min-height: 100svh`, image absolutely filling the section (`object-fit: cover`), scrim `linear-gradient(100deg, rgba(16,7,10,.92) 0%, rgba(16,7,10,.74) 38%, rgba(16,7,10,.28) 66%, rgba(16,7,10,.55) 100%)`. Content block: max-width 1320, `padding: 0 28px 96px`, aligned bottom-left.
Order: mono eyebrow `QUINTUPLE TECHNOLOGY · CHENNAI` → H1 (serif, rice, 16ch) with the closing phrase italic → lede (46ch, rice 74%) → **one** button (`Enrol`, pale, → `/academy/programme`). Bottom caption bar: left `FIG. 01 — CAPABILITY PASSING THROUGH THE GOVERNANCE LAYER`, right `SCROLL ↓`.
**No secondary CTA. No "See the proof". No `/proof` link anywhere.**

**S2 · Why-now band** — full-bleed image band, `height: min(78vh, 640px)`, image overscanned `inset: -10% 0`, `height: 120%`, darkened to `brightness(.62)`; the four approved paragraphs sit in a paper sheet *below* the band, not on it; the vision line is the last element of the sheet, set in serif 32–40px. The band's pinned quote is `When the answer is challenged, the record simply holds.` (mono eyebrow above it, rice).

**S3 · Method** — two columns `1.05fr / .95fr`, gap 56: left = h2 + lede + six small plates (hairline-bordered white cards, mono numerals `01`–`05` + `QUINT`); right = figure C (height 520px, radius 10px, caption `FIG. 03 — ORDERED COORDINATION`). Below: the approved GEO definition block in mono inside a hairline box.

**S4 · Products** — no image. Paper background, h2, kicker, Academy flagship band as a **plum panel** with rice text (no fake screenshot — CAPTURE-1 does not exist), three equal cards (Campus/PILOT, Distribution/ONE CUSTOMER, Studio/ENGAGING) with `On request →` to `/contact?intent=…`, and the MindFleet substrate line.

**S5 · Limits** — reversed two-column (`image | type`): figure D, 4:3, height 520px, caption `FIG. 04 — BRIGHTNESS WITHOUT AN INTERIOR`; right = h2, the four rows (`PRODUCTION` `OUTCOME DATA` `COVERAGE` `ASSURANCE`, live verbatim bodies from the repo), the closing procurement line, and the plum anti-persona panel.

**S6 · Action + evidence** — numbers strip (4 cells: `180+ hours`, `25 guided sessions`, `5 modules`, `₹10,000`, count-up), then the closing block: h2, the live line, provocation, two buttons (`Enrol` → `/academy/programme`, `Talk to us` → `/contact`), then the dark footer panel.

### 4.3 Copy

Every string stays verbatim from the approved Home copy. Do not re-punctuate, shorten, or improve. Section order and anchors `#why-now #method #products #limits #action` survive.

### 4.4 Cleanup

Delete the B-02 home section components and CSS that the new implementation replaces (grep first; keep `PageTemplate` for other routes). Remove now-unused `WeaveField`/`Constellation`/`DawnBand` **from the Home route only** — leave the components in the repo, other pages may still import them. Do not delete `art/` files.

---

## 5. Accessibility

- One `<h1>`; heading order intact; every `<img>` has meaningful alt describing the *figure*, not the file.
- Captions are real text (not baked into the image).
- `prefers-reduced-motion`: all reveals instant, parallax and pin disabled, hero image static.
- Focus ring ≥3:1 on both paper and plum; text on image never below 4.5:1 — check the hero headline over the scrim at 1440 and 390.
- Buttons ≥44px tall on mobile.

---

## 6. Acceptance checklist

**Gate 1**
1. Eight candidate images exist in `review/`; `review/` is gitignored; `review/figures.html` shows all four slots, 2-up, with captions.
2. No candidate contains text, logos, people, cyan or purple bloom, or a plastic-looking glass (list any you regenerated and why).
3. Report states which image tool was used and at what native resolution.

**Gate 2**
4. `npm run lint`, `npm test`, `npm run build` pass — paste tails.
5. Fonts installed via `@fontsource`; no Google Fonts `<link>`; no new runtime dependencies. `package.json` diff shown.
6. Hero: full-bleed figure, scrim, serif H1 at `clamp(42px,6.4vw,96px)`, one CTA, caption `FIG. 01`, progress bar. Grep proves no `/proof` and no "See the proof".
7. All four figures carry `FIG. 0N — …` captions in mono; all are WebP with 960/1600/2560 srcset; hero preloaded; others lazy; total Home image weight reported (target ≤900 KB).
8. Grade applied in CSS (`saturate(.60) contrast(1.07) brightness(.92)` + 14% plum multiply) — not baked into the files.
9. Motion: word-mask headlines, 20px reveals with 90ms stagger, hero image scrub, figure parallax ≤0.10, one pinned band, count-ups on the four numbers only. Paste the ScrollTrigger config.
10. Reduced motion: everything resolves; nothing is invisible; parallax and pin disabled. State how verified.
11. JS blocked: entire page readable, all sections visible (no `opacity:0` traps).
12. Copy fidelity table: each approved string present, verbatim, with source.
13. Chrome: floating bar with serif wordmark, micro-label, 4 nav items, small dark Enrol; dark footer panel. No matcha pill anywhere.
14. Responsive at 390 / 768 / 1440 / 1920: no horizontal scroll; hero headline legible over image; two-column sections stack; captions stay attached to their figures.
15. `git diff --stat` confirms no changes to deploy config, CI, sitemap scripts, Supabase, `.env*`.
16. PR opened on the existing branch, not merged, titled `B-03: Home image-led`.

---

## 7. Report format

```
B-03 REPORT — GATE 1
1. Image tool used / native resolution / aspect control (y/n)
2. Candidates: paths + one line each on what differs
3. Regenerated and why
4. Blocked? (if no image tool)

B-03 REPORT — GATE 2 (after picks)
5. Chosen files per slot + final WebP sizes
6. lint / test / build tails + package.json diff
7. Motion config pasted
8. Checklist 4–16: PASS/FAIL + evidence
9. Deviations
10. What B-04 (About) inherits
```
