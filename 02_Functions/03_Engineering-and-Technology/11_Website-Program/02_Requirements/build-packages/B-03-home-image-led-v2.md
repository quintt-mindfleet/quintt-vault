# B-03 v2 — Home, image-led editorial system
## Reversible motion · alternating layout rhythm · per-section treatments

- **Supersedes B-03 v1 in full, and the visual layer of B-01/B-02.** Copy and section order survive; the visual system, layout rhythm and motion model are replaced.
- repo: `quintt-ai/quintt`, existing branch (B-02 / PR #26). Do not merge to `main` yourself.
- approved reference: `wireframes/plate-03-image.html`.
- **Two gates. STOP at Gate 1.**

---

## 0. What changed from v1

| v1 had | v2 requires |
|---|---|
| One reveal applied to every section | **A distinct, named treatment per section** (§5) — no section may reuse another's treatment |
| Motion that plays once on entry | **Reversible motion** — every effect is a function of scroll position (§4) |
| Stack of full-width bands | **Alternating layout rhythm** — full-bleed → inset sheet → two-column → band → inset (§3) |
| 65/25/15 ratio stated | Same ratio, now enforced by the rhythm rules |

---

## 1. Constraints (unchanged)

1. No new runtime dependencies except `@fontsource/instrument-serif` and `@fontsource/inter`. GSAP + ScrollTrigger is the engine. No Three.js, Rive, Motion/framer-motion, Lenis, or AOS.
2. No stock/scraped/external images. Every image is generated here.
3. No scene imagery: no people, faces, hands, offices with humans, product UI mock-ups.
4. Do not touch `vercel.json`, `vite.config.ts`, CI, sitemap scripts, Supabase, `.env*`.
5. Reduced motion is a release gate.
6. Nothing may depend on JS to be readable. Add a `js` class in an inline `<head>` script; all motion CSS is scoped under `.js`. Without JS, every element is in its final, visible state.
7. LCP ≤ 2.5s on 4G; Home image weight ≤ 900 KB total; hero preloaded; all other images lazy.
8. `npm run lint`, `npm test`, `npm run build` green.

---

## 2. System

**Palette:** `--paper #EDE7DE` · `--white #FBF7F1` · `--plum #3D1219` · `--ink #2A1519` · `--body #4E3B3A` · `--line rgba(61,18,25,.14)` · `--matcha #95CA41` (**signal only** — chip, focus, one accent per screen; never a wash, never body text).

**Type:** Display **Instrument Serif 400** `clamp(42px,6.4vw,96px)/.96/-.012em/16ch`, italic only for an h1's closing phrase · H2 Instrument Serif `clamp(32px,4.2vw,60px)/1.02` · Lede Inter `clamp(15px,1.25vw,17px)/1.62/46ch` · Body Inter 15.5/1.65 · Card title Inter 600 18px · Labels/captions/numerals IBM Plex Mono 9.5–10.5px `.17–.24em` uppercase. Self-host via `@fontsource`, `font-display: swap`. Atkinson Hyperlegible stays on the six legal pages only.

**Chrome:** fixed floating bar — `top:16px`, `inset-inline:20px`, max 1320, `rgba(251,247,241,.90)`, `blur(12px)`, radius 9, padding `10px 10px 10px 18px`, soft shadow. Wordmark `quintuple` Instrument Serif 22px + 9px plum dot · 2-line mono micro-label `GOVERNANCE-FIRST / AI INFRASTRUCTURE` · 4 nav items 12.5px · `Enrol` as a **small dark button** (no matcha pill). Footer: dark `#241114` panel, radius 10, inset 28px, serif wordmark, three mono-headed columns, legal base row. 2px page progress bar.

**Figures:** `.fig img { filter: saturate(.60) contrast(1.07) brightness(.92) }` + `.fig::after { background: var(--plum); mix-blend-mode: multiply; opacity: .14 }`. Every figure carries a caption: mono 9.5px `.17em`, rice 62%, `FIG. 0N — <METAPHOR IN CAPS>`, plate number bolded. Captions are real text.

---

## 3. Layout rhythm (new — this is what stops the page reading flat)

A long page must change **width**, not only tone. The page alternates between three containers, and no two adjacent sections may use the same one:

| Container | Spec | Feel |
|---|---|---|
| **Bleed** | full viewport width, image edge to edge, content inside a 1320px inner grid | cinematic |
| **Sheet** | 1320px max, `--white` or `--paper` card, radius 10, `padding: 64px 56px`, floating on `--paper` | institutional |
| **Split** | 1320px, two columns `1.05fr / .95fr`, gap 56, one side always a figure | editorial |

Home rhythm: **Bleed (hero) → Sheet (why-now) → Split (method) → Sheet (products) → Split reversed (limits) → Sheet (action) → Bleed-adjacent footer panel.**

Vertical rhythm: section padding `112px` desktop / `76px` tablet / `64px` mobile; sheet-to-sheet gaps `16px`; never more than one full-bleed element per two sections.

---

## 4. Motion model — reversible (standing rule, all pages, forever)

**The rule:** scroll position is the only input. Every effect is a pure function of an element's progress through the viewport (`p`: 0 entering bottom → 1 leaving top). Because `p` is a position, reversal is automatic.

**Three primitives, and nothing else:**

| Primitive | GSAP | Use |
|---|---|---|
| **Scrub** | `scrub: 0.4` (or `true`) | continuous effects that track the finger: parallax, masks, draws, sticky stages, opacity keyed to position |
| **Toggle-reverse** | `toggleActions: "play none none reverse"` | enter/exit transitions that should resolve rather than track |
| **Play-once** | default, no reverse | **count-ups only.** A number counting backwards reads as a bug |

**Ownership:** each animated element has exactly one owner — either a load timeline or a scroll scrub, never both on the same property.

**Banned:** `toggleActions: "play none none none"` (the one-way default), `once: true` on anything except count-ups, and `IntersectionObserver + classList` for anything that should reverse.

**Accessibility:** under `prefers-reduced-motion: reduce`, all scrubs are skipped and every element sits at its end state; sticky/pin wrappers become `position: static`; nothing is left mid-transition.

**Verification (required in the report):** scroll down the whole page, then scroll back up. Every effect must reverse. State which sections you checked and how.

---

## 5. Motion vocabulary — ten named treatments

Each section receives **one** treatment. Within a section, different components may carry different sub-behaviours (headline / body / card / figure / divider), as specified. **No two sections on a page may share the same primary treatment.**

| # | Treatment | Primary behaviour | Component behaviours |
|---|---|---|---|
| **T1 Aperture** | hero image scales `1.06 → 1.12` and drifts `y 0 → 4%` scrubbed across the first viewport; content lifts `y 0 → -60px` and fades to `0.15` as it exits | headline: line masks scrubbed `y 112% → 0`, stagger 0.08 of `p`; lede: opacity keyed `p .12 → .30`; CTA: toggle-reverse, 500ms |
| **T2 Reading light** | each paragraph's opacity tracks its own position `0.35 → 1`, keyed — text brightens as it reaches reading depth, dims as it leaves | headings: line masks scrubbed; dividers: `scaleX` drawn by `p` |
| **T3 Left rail pins** | left column `position: sticky` while right column scrolls; rail's label swaps per step | plates: stagger in `x -24px → 0` by `p` (not `y`); figure: parallax 0.05; caption hairline: draws |
| **T4 Ascending cards** | cards translate at graded rates (`0.02 / 0.04 / 0.06`) so the row tilts in depth | card top edge: hairline draws left→right; card body: toggle-reverse 600ms |
| **T5 Ledger** | rows enter from `x +40px → 0` on `p`, stagger 0.05; row rules draw left→right | inset panel: `clip-path` expands from top edge as the block enters; body copy: opacity keyed |
| **T6 Wipe** | block revealed by `clip-path: inset(0 0 100% 0 → 0)` keyed to `p` | children: toggle-reverse 400ms after the wipe passes 60% |
| **T7 Draw** | SVG paths / hairlines: `stroke-dashoffset` or `scaleX` scrubbed by `p` | labels fade in as their stroke completes |
| **T8 Pinned band** | full-bleed band pins for one viewport; the quote's opacity goes `0.35 → 1` and back | band image: subtle scale `1.02 → 1.06` scrubbed; caption: fixed, does not move |
| **T9 Crossfade stack** | for layered content: layers crossfade within a pinned frame as `p` advances | layer labels: toggle-reverse; never more than three layers |
| **T10 Settle** | type block enters with `clip-path` from the baseline plus a 6px lift; nothing scales, nothing bounces | buttons: toggle-reverse 300ms; numerals: count-up (play-once) |

**Assignment rules:** at most one **pinned** treatment per page (T8 or T9); at most one **sticky rail** (T3); headline masks (T1/T2) may appear twice at most; T10 is the fallback for any block that has no stronger idea — and it should be rare.

---

## 6. Home — section-by-section

| Section | Container | Treatment | Image | Notes |
|---|---|---|---|---|
| **S1 Hero** | Bleed | **T1 Aperture** | A (filter) | `min-height:100svh`; scrim `linear-gradient(100deg,rgba(16,7,10,.92),.74 38%,.28 66%,.55)`; content bottom-left, `padding: 0 28px 96px`; eyebrow → H1 (16ch, closing phrase italic) → lede (46ch) → **one** CTA (`Enrol` → `/academy/programme`); caption `FIG. 01 — CAPABILITY PASSING THROUGH THE GOVERNANCE LAYER` |
| **S2 Why-now** | Bleed band + Sheet below | **T8 Pinned band** (the page's single pin) | B (archive) | band `min(78vh,640px)`, image overscanned, `brightness(.62)`, quote pinned & scrubbed; the four approved paragraphs live in the sheet **below**, not on the image; vision line last in the sheet, serif 32–40px |
| **S3 Method** | Split | **T3 Left rail pins** + T7 for the diagram | C (field) | left: h2 + lede; right: figure 520px + caption `FIG. 03 — ORDERED COORDINATION`; below: six hairline plates `01`–`05` + `QUINT`; GEO block in mono inside a hairline box |
| **S4 Products** | Sheet | **T4 Ascending cards** | none | Academy flagship as a plum panel with rice text (**no fake screenshot**); three cards Campus/PILOT, Distribution/ONE CUSTOMER, Studio/ENGAGING with `On request →` → `/contact?intent=…`; MindFleet substrate line |
| **S5 Limits** | Split reversed | **T5 Ledger** | D (threshold) | figure 520px, caption `FIG. 04 — BRIGHTNESS WITHOUT AN INTERIOR`; rows `PRODUCTION` `OUTCOME DATA` `COVERAGE` `ASSURANCE` with live verbatim bodies; closing procurement line; plum anti-persona panel (clip-expand) |
| **S6 Action + evidence** | Sheet | **T10 Settle** + count-ups | none | numbers strip (180+ hours · 25 guided sessions · 5 modules · ₹10,000); h2, live line, provocation, two buttons (`Enrol`, `Talk to us` → `/contact`); dark footer panel below |

Copy: **every string verbatim** from the approved Home copy. Anchors `#why-now #method #products #limits #action` survive. No `/proof`, no "See the proof".

---

## 7. Gate 1 — image production

Four slots × **two compositions** = 8 candidates.

**Shared prefix for every prompt:**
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

**A1 — the filter (hero, 16:9):** A solitary installation in a vast empty near-black gallery. In the RIGHT half a tall rectangular pane of thick cast glass — visibly deep, like a block of ice, faint milky striations — in a heavy dark brushed-steel frame on a polished charcoal stone floor with a dim reflection. Through the dark air on the LEFT about fourteen fine restless filaments of pale warm-white light converge and pass into the glass; on the right a SINGLE filament emerges alone, thin, slightly sagging, ending a short distance from the frame. The LEFT THIRD is empty near-black space in deep shadow, reserved for text. Key light rakes from behind the glass, as a lamp behind frosted glass.

**A2 — the filter, second composition (16:9):** The same idea at a steeper three-quarter angle: the cast-glass pane seen from 40 degrees so its cut edge catches a thin line of light; filaments enter low from the left and bend upward into the glass; the single exiting filament crosses the lower right and stops. The upper left third is empty near-black, in shadow, reserved for text.

**B1 — the archive (21:9):** A dark room of identical square stone columns receding in a strict grid, every face closed and shadowed except ONE, lit from within and slightly ajar, revealing pale light and the edge of a flat surface inside. Low camera, wide frame, strong perspective.

**B2 — the archive, second composition (21:9):** A long wall of identical dark ledgers standing shoulder to shoulder on a stone shelf, seen edge-on; every spine unlit and uniform except one, pulled a few centimetres out, pale light bleeding from the gap. Shallow depth of field, the lit gap in the right third, the left two thirds in shadow for text.

**C1 — the field (4:3):** A dark monolithic wall of honed stone; in front of it a sparse three-dimensional field of small spheres suspended at different depths on near-invisible vertical threads — some matte black, some polished steel, a few softly lit. A handful of taut filaments connect them; most connections stay dark. Ordered coordination, not a diagram: human scale, precise spacing, focus falling off behind.

**C2 — the field, second composition (4:3):** A machined dark plinth holding vertical steel rods of different heights, connected by extremely fine taut wires; nearly all unlit and barely visible, two catching pale light. One rod is slightly taller than the rest and sits alone. Low side angle on a dark stone floor, deep shadow behind.

**D1 — the threshold (4:3):** A tall rectangular steel doorway set flush into a dark board-formed concrete wall, seen straight on and slightly off-centre. The opening is closed by a slab of thick milky glass; pale warm-white light spills around the whole frame and across the polished concrete floor, but nothing can be seen through the panel.

**D2 — the threshold, second composition (4:3):** A row of identical steel doors in a dark concrete corridor, all closed and unlit except one at the far end, pale light bleeding from under the door and along its edges. Strong receding perspective, everything else in shadow.

**Rules:** highest native resolution then downscale (never upscale); save as `review/fig-A1.jpg` … `review/fig-D2.jpg` (JPG q92, sRGB); add `review/` to `.gitignore`; regenerate if any text appears, any cyan/purple bloom, glass looks plastic, or (slot A) a filament runs to the frame edge. If no image tool exists: **report Gate 1 BLOCKED with the prompts, do not substitute anything.**

**Gate 1 deliverable:** `review/figures.html` — local only, not a route: each slot's two candidates side by side at equal size, labelled, with the caption that will appear beneath them and a one-line meaning. Then **STOP**.

---

## 8. Gate 2 — integration

**Assets:** chosen image per slot → WebP 960/1600/2560 in `public/media/home/` (`fig-01-960.webp` … `fig-04-2560.webp`), ≤220 KB at 1600, never the raw JPG. `<picture>`/`srcset` + `sizes`, explicit `width`/`height`, `decoding="async"`. Hero image preloaded via `<link rel="preload" as="image" imagesrcset=…>`; all others `loading="lazy"`.

**GSAP implementation notes:**
- Register `ScrollTrigger` once at module scope; use a single `gsap.context()` per section and clean up on unmount.
- Hero: load timeline owns the eyebrow/H1/lede (line masks via `SplitText` if `gsap/SplitText` resolves in 3.15, otherwise manual line spans); the scroll scrub owns the image transform and the content exit — separate properties, separate owners.
- Every scrub: `scrub: 0.4`, `invalidateOnRefresh: true`, `start: "top bottom"`, `end: "bottom top"`.
- `ScrollTrigger.refresh()` after fonts load and after images decode.
- Sticky rails use CSS `position: sticky`, not `pin: true` — cheaper and reverses natively.
- Kill all triggers and inline styles under `prefers-reduced-motion: reduce`.

**Cleanup:** delete the B-02 Home sections/CSS the new implementation replaces (grep first; keep `PageTemplate`). Remove `WeaveField`/`Constellation`/`DawnBand` usage from the Home route only; leave the files for other pages.

---

## 9. Acceptance checklist

**Gate 1:** 1 · 8 candidates in gitignored `review/`, 2-up page with captions · 2 · no text/logos/people/cyan bloom/plastic glass — list regenerations · 3 · tool + native resolution stated.

**Gate 2:**
4 · lint / test / build tails.
5 · fonts via `@fontsource`, no Google `<link>`, no new runtime deps, `package.json` diff.
6 · **Reversal test:** scroll down then up through all six sections; every effect reverses. Name the sections checked and state what reversed.
7 · Six distinct treatments assigned per §6; report the treatment per section and confirm no primary treatment repeats.
8 · Layout rhythm: Bleed → Sheet → Split → Sheet → Split → Sheet; report each section's container and measured padding.
9 · Motion primitives: paste the ScrollTrigger config showing `scrub` and `toggleActions` values; grep proves no `toggleActions: "play none none none"` and no `once: true` outside count-ups.
10 · Reduced motion: scrubs skipped, sticky static, everything at end state. State how verified.
11 · JS blocked: page fully readable, no `opacity:0` traps.
12 · Hero exactly as specified; grep proves no `/proof`, no "See the proof".
13 · All four figures: caption present, WebP srcset, hero preload, others lazy; total Home image weight reported.
14 · Grade in CSS, not baked into files.
15 · Copy fidelity table: every approved string verbatim + source.
16 · 390 / 768 / 1440 / 1920: no horizontal scroll, hero legible over image, splits stack, captions attached.
17 · `git diff --stat` shows no deploy/CI/sitemap/Supabase/`.env` changes.
18 · PR open on the branch, not merged, `B-03: Home image-led (v2)`.

---

## 10. Report format

```
B-03v2 REPORT — GATE 1
1. Image tool / native resolution / aspect control
2. Candidates: paths + one line each on what differs
3. Regenerated and why
4. Blocked? (no image tool)

B-03v2 REPORT — GATE 2
5. Chosen file per slot + final WebP sizes + total weight
6. Treatment per section (table) + confirmation none repeats
7. Container per section (Bleed/Sheet/Split) + paddings
8. ScrollTrigger config pasted (scrub + toggleActions values)
9. Reversal test: what you scrolled, what reversed
10. Reduced-motion + no-JS verification
11. Checklist 4–18: PASS/FAIL + evidence
12. Deviations
13. What B-04 (About) inherits
```
