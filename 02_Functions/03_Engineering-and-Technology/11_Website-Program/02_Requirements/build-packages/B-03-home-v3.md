# B-03 v3 — Home, hybrid systems with a mandatory motion map

- **Supersedes B-03 v2 in full.** v2's editorial layout is rejected and must be removed, not adjusted.
- **Prerequisite:** commit `DESIGN.md` (Part A) at repo root **before** touching the Home route. Every rule below cites it.
- repo `quintt-ai/quintt`, existing branch (PR #26). Do not merge to `main`.
- reference implementation: `wireframes/plate-06-fullbleed.html`.
- **One gate.** Images already exist; do not regenerate them.

---

## 1. Why v3

v2 shipped a single layout system (editorial) for the whole page, with uppercase labels and plate captions, and imagery placed in columns and tiles. The Founder's ruling:

> "apply what ever suit best for each section. do not have one system. have multiple system as per the section requirement… wherever the images should come, it should always be the full bleed and appears as a bg for that section. not a small card or tile shaped… ensure that the motion and animations are always part of essentially included."

Three rules follow, all now in `DESIGN.md`: **§3 six systems, one per section** · **§2 R1 imagery full-bleed only** · **§4 motion mandatory on every section**.

## 2. What to delete from v2

| Delete | Where |
|---|---|
| uppercase tracked labels (`LIVE NOW`, `04 /`, `IN BUILD`) | `HomePage.css`, `HomeProducts.tsx`, all home sections |
| plate captions (`FIG. 0N — …`) | `HomeHero`, `HomeMethod`, `HomeLimits` |
| chip/pill row above the H1 | `HomeHero.tsx` |
| image in a column or tile | `HomeMethod` (520px figure), `HomeProducts` (if any), `HomeLimits` |
| any literal padding value (`26px`, `30px`, `44px`, `112px`) | `HomePage.css` |
| the "sheet" container system | `HomePage.css` |

Keep: `PageTemplate`, the content module `src/content/pages/home.ts` (copy is frozen), route anchors, chrome.

## 3. Assets — reuse, do not regenerate

Existing files in `public/media/home/` map as follows. Rename to semantic names so the layout can't drift again:

| Existing | Becomes | Role | Source concept |
|---|---|---|---|
| `fig-01-{960,1600,2560}.webp` | `sec-hero-*.webp` | S1 hero | A1 — filter (filaments through cast glass) |
| `fig-03-*` | `sec-method-*.webp` | S4 method | C1 — field (ordered nodes, most dark) |
| `fig-04-*` | `sec-limits-*.webp` | S6 limits | D1 — threshold (closed door, light behind) |
| `fig-02-*` | `_unused-archive-*` | **not used on Home** | B1 — archive, reserved for Campus |

Keep the 960/1600/2560 webp sets and the existing `srcset`/`sizes`/`width`/`height`. Preload only `sec-hero-1600.webp`. Never upscale. Grade stays in CSS (`filter`) — never baked into files.

---

## 4. Home — seven sections, four systems, three image bands

| # | Section | System | Image | Motion (see §5) |
|---|---|---|---|---|
| S1 | Hero | full-bleed + veil-left | hero | **M-hero**: bg scrub + H1 mask on load + content exit scrub |
| S2 | Evidence | divided band | — | **M-band**: divider `scaleX` scrubbed + numerals count-up |
| S3 | Why-now | split 7/5 | — | **M-split**: paragraph opacity keyed to position |
| S4 | Method | full-bleed + veil-left | method | **M-method**: bg parallax (opposite sign) + plates stagger in x |
| S5 | Products | bento, content only | — | **M-bento**: cells travel at graded rates |
| S6 | Limits | full-bleed dark + veil-bottom | limits | **M-limits**: bg scale scrubbed + columns enter in x |
| S7 | Action | split 7/5 | — | **M-close**: clip-path wipe from baseline |

Order of systems: **bleed → band → split → bleed → bento → bleed → split**. Seams: `64px` paper gap between non-adjacent systems; image bands are separated from each other by at least one non-image section (S4 and S6 are separated by S5).

### Section detail

**S1 Hero.** `min-height: 92svh`, `align-items:flex-end`, content `padding-bottom:96`. H1 `d1` at `clamp(40px,5.4vw,74px)`, max 16ch, copy verbatim. Lede max 42ch. **One** CTA (`Enrol` → `/academy/programme`) and nothing beside it — **no price line in the hero** (Founder, 2026-12-16). Price appears once on Home, in the evidence band. Status row at the bottom: four items, sentence case (`Academy live`), `5px` matcha dot, `12.5px`, no uppercase, no letter-spacing, no pills, no boxes. **No kicker above the H1** — the wordmark in the header is the brand statement; `QUINTUPLE TECHNOLOGY` as an eyebrow is a banned tracked label. The hero CTA is `background: var(--rice); color: var(--plum)`. Matcha is never a button fill.

**S2 Evidence band.** Four columns divided by `1px` hairlines, no cards. Numerals in mono `34px`; label `13.5px` at 62% ink. First column has no left border.

**S3 Why-now.** `7fr 5fr`, gap `48`, `align-items:start`. Left is a **sticky rail**: `position:sticky; top:96px; align-self:start` — it holds while the detail column passes, then releases at the section end (DESIGN.md §3, sticky rail). Right: four ruled rows, each `padding:24px 0` with `.oh` hairline overhang, body 15px max 56ch. No italic display in this section. Sticky requires no `overflow:hidden`, `transform`, `filter`, `will-change` or `contain:paint` on any ancestor — a transformed ancestor silently kills the pin.

**S4 Method.** `min-height:82svh`, veil-left, content `grid-column: 1 / span 6`. `d2` "Governance built outside the model." + lead + six plates in a 2-column list: mono `01`–`06` + Inter 500 14px label (Identity, Policy, Retrieval, Evaluation, Record, Orchestrator), each row with a `1px` `rgba(237,231,222,.18)` top border. Right six columns stay **empty of type** — the image is the content there.

**S5 Products.** `d2` "Where it runs today." above the grid. Bento, `grid-auto-rows: minmax(132px, auto)`, gap 16:
| Cell | Span | Content |
|---|---|---|
| Academy | 6 cols × 2 rows, dark | `d3`, live dot, body 15px max 40ch, `Enrol →` |
| MindFleet | 6 cols | `d3` + `meta` "The substrate", body max 54ch, link |
| Campus | 3 cols | `d3`, one line, `meta` "Pilot" at the foot |
| Distribution | 3 cols | `d3`, one line, `meta` "One customer" |
| Studio | 3 cols | `d3`, one line, `meta` "Engaging" |
| Note | 6 cols, dashed border, transparent | register sentence, verbatim: "Two of the six institutional functions are live." + link to `#limits` |

No image cell. Every row of the grid is full.

**S6 Limits.** veil-bottom, `min-height:78svh`, head `grid-column:1 / span 7`, then four columns divided by hairlines: Production / Outcome data / Coverage / Assurance, each `meta` + Inter 600 13px title + 13.5px body at 72% rice.

**S7 Action.** `7fr 5fr`, gap 48. Left: `d2` "Start with the work that fits." + lead + two buttons (primary `Enrol`, ghost `Talk to us`). Right: ruled side column (`border-left`, `padding-left:48`) with `meta` + body + link. Dark footer panel below as already built.

---

## 5. Motion map — mandatory

Every row below must exist in code and be reported. `p` is this element's progress through the viewport: `p = clamp((vh − rect.top) / (vh + rect.height), 0, 1)`.

| ID | Section | Property | Range | Primitive | Owner |
|---|---|---|---|---|---|
| M-hero-a | S1 | bg `translateY` + `scale` | `−3.5%→+3.5%`, `1.03→1.08` | scrub `0.4` | scrub |
| M-hero-b | S1 | H1 line masks `yPercent` | `112→0`, stagger 0.08 | load timeline `900ms` | load (once) |
| M-hero-c | S1 | copy `y` + `opacity` | `0→−40px`, `1→0.2` | scrub `0.4` | scrub (different element than a/b) |
| M-band-a | S2 | divider `scaleX` | `0→1` | scrub (by `p`) | scrub |
| M-band-b | S2 | numerals | `0→value` | play-once | load-on-enter |
| M-split | S3 | paragraph `opacity` | `0.42→1` | scrub | scrub |
| M-method-a | S4 | bg `translateY` + `scale` | `+4%→−4%`, `1.02→1.06` | scrub | scrub |
| M-method-b | S4 | plate `x` | `−16px→0`, stagger 0.05 | scrub | scrub |
| M-bento | S5 | cell `y` | +26 / +14 / 0 px by column | scrub | scrub |
| M-limits-a | S6 | bg `scale` | `1.10→1.02` | scrub | scrub |
| M-limits-b | S6 | column `x` | `+24px→0`, stagger 0.06 | scrub | scrub |
| M-close | S7 | block `clip-path` | `inset(0 0 100% 0)→inset(0 0 0 0)` | scrub | scrub |

Checks enforced by review:
- **No two sections share a primary behaviour.** Hero scales and lifts, method counter-parallaxes, limits zooms out, band draws, split brightens, bento ascends, close wipes. Seven behaviours, seven sections.
- **Reversal:** scrolling up runs every scrub backwards. Only `M-band-b` is one-way, and only because it is a numeral.
- **Budget (M4):** at most two scroll effects visible in any viewport. S1 is the exception while the hero is on screen: M-hero-a and M-hero-c are on different elements and never both at full amplitude — acceptable, state it in the report.
- **Reduced motion (M7):** all scrubs skipped; `p` forced to its end value; counts set to the final number; nothing hidden.
- **No JS (M8):** `.js` scoping means the page is fully visible and final-state.

Implementation sketch:
```ts
const p = (el: Element) => {
  const r = el.getBoundingClientRect();
  return Math.min(1, Math.max(0, (innerHeight - r.top) / (innerHeight + r.height)));
};
// one rAF loop per page, not per section
gsap.ticker.add(() => {
  if (reduced) return;
  heroMediaRef.current.style.transform = `translate3d(0,${(p(heroRef.current) - .5) * 7}%,0) scale(${1.03 + p(heroRef.current) * .05})`;
  // …one line per M-row, all pure functions of p
});
```
ScrollTrigger is acceptable for the same effects (`scrub: 0.4`); what is banned is toggling classes on entry. Whichever is used, `ScrollTrigger.refresh()` runs after fonts and image decode, and every trigger is killed on unmount.

---

## 6. Cleanup

Delete the v2 Home composition and its CSS, not just the styles: `HomePage.css` "sheet" rules, any uppercase/mono label classes, `FIG.` caption markup, the `data-par` tile implementations. Keep other pages compiling — grep for shared classes before deleting.

---

## 7. Acceptance checklist

1. `DESIGN.md` committed at repo root, byte-for-byte from Part A.
2. No literal spacing value anywhere in Home CSS — grep for `padding:\s*\d+px` and report hits (only `0` is allowed).
3. Uppercase tracked labels: zero. Grep `text-transform: uppercase` in home CSS → none.
4. Zero pill/badge elements above a headline; status is dot + word.
5. **Imagery full-bleed only:** three `<img>` in the Home route, each inside `.veil-bg`, each 100vw, none inside a card or a column. No thumbnail anywhere.
6. Image bands ≤3 and never adjacent — report their section order.
7. Every section has a declared motion row in the report and code for it exists.
8. **Reversal test:** scroll down, then up, through all seven sections. Report, per section, what reversed. Anything static on the way up is a FAIL.
9. ScrollTrigger/GSAP config pasted: `scrub` values, and grep proves no `"play none none none"`, no `once: true` outside `M-band-b`.
10. Reduced motion: emulated, verified, stated. Nothing hidden, nothing mid-transition.
11. JS disabled: page readable, final state, no `opacity:0`.
12. Copy fidelity: every approved string verbatim; anchors intact; no `/proof`.
13. 390 / 768 / 1440 / 1920: no horizontal scroll, veil scrim heavy enough on mobile, bento stacks 12→6, splits stack.
14. Assets renamed per §3; `_unused-archive-*` not referenced on Home; preload only the hero.
15. `git diff --stat`: no deploy/CI/sitemap/Supabase/`.env` changes.
16. PR open on the branch, not merged, titled `B-03 v3: hybrid systems, full-bleed imagery, mandatory motion`.
17. `npm run lint`, `npm test`, `npm run build` tails attached.

## 8. Report format

```
B-03v3 REPORT
1. DESIGN.md committed? hash of the file
2. Systems per section (table) + justification
3. Image bands: section order, file names, total weight
4. Motion map: every M-row, with the code line that implements it
5. Reversal test: section by section, what reversed when scrolling up
6. Greps: literal padding, uppercase, pills, play-none-none-none, once:true
7. Reduced motion + no-JS verification
8. Responsive: 390/768/1440/1920
9. Checklist 1–17: PASS/FAIL + evidence
10. Deviations
11. What B-04 (About) inherits
```
