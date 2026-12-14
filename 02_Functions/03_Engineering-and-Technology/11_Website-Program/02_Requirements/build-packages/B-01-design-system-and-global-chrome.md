# B-01 — Design system + global chrome

- package: B-01 of B-01…B-14
- repo: `quintt-ai/quintt` · branch: work on the session branch, open a PR, do not merge to `main` yourself
- status: ISSUED 2026-12-15 — awaiting implementation report
- governs: every later package (B-02…B-14) inherits these tokens, primitives and chrome. Nothing here is page-specific.

---

## 0. What this is

You are working on the production website of **Quintuple Technology** (quintt.co.in) — governance-first AI infrastructure. Stack in the repo: React 18 + TypeScript + Vite 7 + TanStack Start/Router (file-based routes) + Tailwind CSS v3, with global tokens in `src/index.css`, GSAP + ScrollTrigger already wired, `MainLayout.tsx` providing Header/Footer, and 16 routes already live.

This package builds **the design system and the global chrome only**. No page bodies. When it lands, every page in the repo should already render inside the new chrome, and the four code-art primitives must be ready to be dropped into page sections by later packages.

The site's visual language is a **cinematic hybrid**: deep plum ↔ rice-white chapter alternation, a single matcha accent, editorial type, and **code-art only** — every visual is CSS/SVG. There is no photography, no stock, no AI-generated imagery anywhere on this site, with one standing exception (two founder portraits, supplied later, not your concern in this package).

---

## 1. Hard constraints (non-negotiable)

1. **Code-art only.** No `<img>`, no video, no external art assets, no base64 photos, no icon fonts. Visuals = inline SVG + CSS gradients + filters. Icons may come from `lucide-react` (already installed).
2. **Palette law.** Only these colours may appear on new surfaces:
   - plum `#3D1219` (ink / dark chapter)
   - rice `#F7E9D7` (canvas / light chapter)
   - matcha `#95CA41` (single accent — CTAs, chips, count-ups, glow)
   - neutrals derived with `color-mix(in oklab, …)` between the above, plus white/black at low alpha **only** inside art layers.
   No blue, no purple, no amber, no rainbow tints on any new component. Legacy tokens in `index.css` (amethyst/verdant/topaz/crimson/blue, `--void`, `--navy`, `--platinum-*`) are still consumed by old pages: **leave the declarations in place, mark them deprecated in a comment, and use none of them in new code.**
3. **No new npm dependencies.** Available and to be used: `gsap` + `ScrollTrigger` (already registered), Radix primitives (accordion, dialog, navigation-menu, tooltip), `lucide-react`, `sonner`. `framer-motion` exists in `package.json` but is unused — **do not start using it** and do not remove it.
4. **Motion is gated.** Every animation must check `motionAllowed()` from `src/lib/motion.ts` (or the equivalent media query in CSS) and must render a **complete, static, readable frame** under `prefers-reduced-motion: reduce`. No infinite animation may survive that preference.
5. **Reuse, don't fork.** `src/lib/motionHelpers.ts` and `useSectionMotion.ts` are the motion system. Extend them if you must; do not build a parallel animation utility.
6. **Keep CI green.** `npm run lint`, `npm test`, `npm run build` must all pass at the end. `npm run build` generates the sitemap and must not warn about new missing assets.
7. **Do not touch:** `vercel.json`, `vite.config.ts` Nitro/deploy settings, `.github/workflows/ci.yml`, `scripts/public-routes.mjs`, `scripts/generate-sitemap.mjs`, Supabase config/functions/migrations, `.env*`. Deployment target is decided later (AWS); this package changes no build or hosting behaviour.
8. **Do not add routes.** `/mindfleet` arrives in B-09. Chrome must not link to a route that does not exist yet.
9. **Anti-split rule** (visual): full-bleed backgrounds, text overlaying art — never "text in the left column, picture in the right".
10. **Radii 2–3px, hairlines 1px, no drop shadows.** The repo intentionally sets `boxShadow: none` in the Tailwind theme. Depth comes from hairlines and glow only.
11. **Contrast AA.** Matcha is a fill/accent colour, not body text on rice. On rice, matcha appears only as fill with plum text on top, or as a ≥3:1 graphic element. Body copy uses `--ink` / `--ink-muted`.

---

## 2. Token layer

`src/index.css` already defines the palette and semantic tokens. **Verify and extend — do not rename what exists** (other pages depend on `--canvas`, `--panel`, `--ink`, `--ink-muted`, `--hairline`, `--accent`, `--inverse`, `--on-inverse`, …).

Add these (same file, same `:root` block or a clearly marked new block):

- **Chapter rhythm**
  - `--chapter-plum: #3D1219` · `--chapter-rice: #F7E9D7`
  - `--chapter-pad-desktop: 120px` · `--chapter-pad-tablet: 96px` · `--chapter-pad-mobile: 72px`
  - `--chapter-gap: 0` (chapters butt directly; transitions are their own element)
- **Art layer tokens**
  - `--weave-line-strong: color-mix(in oklab, #F7E9D7 10%, transparent)`
  - `--weave-line-soft: color-mix(in oklab, #F7E9D7 7%, transparent)`
  - `--thread: color-mix(in oklab, #95CA41 85%, transparent)`
  - `--slat: color-mix(in oklab, #F7E9D7 13%, transparent)`
  - `--glow-sm: 0 0 46px 14px rgba(160,200,140,.28)` · `--glow-lg: 0 0 120px 40px rgba(149,202,65,.10)`
  - `--vignette-plum: radial-gradient(ellipse at 50% 50%, transparent 30%, rgba(10,4,7,.55) 100%)`
  - `--grain-opacity: .16`
  - `--weave-speed: 1` (multiplier consumed by the weave animations)
- **Focus**
  - `--focus-ring: 0 0 0 2px #F7E9D7, 0 0 0 4px #95CA41` (used on both chapters; visible on plum and rice)
- **Chrome**
  - `--header-h: 64px` · `--header-h-mobile: 56px`
  - `--kaniyan-safe: 72px` (bottom-right reserved zone; nothing else may occupy it on mobile)

**Type:** keep the existing triple — Bricolage Grotesque (display), Atkinson Hyperlegible Next (body), IBM Plex Mono (mono) — and the existing named scale (`display/h1/h2/h3/h4/lead/body/small/eyebrow`). Do not add fonts, do not re-scale. Mono is for kickers, chips, numerals, captions and meta only.

---

## 3. Code-art primitives (the core of this package)

Four samples were reviewed and approved as the site's visual language. Rebuild three of them (plus shared primitives) as **reusable React components in `src/components/art/`**, each with its own CSS file imported by the component. Values below are the approved sample values — keep them exact.

All components: `aria-hidden="true"`, `pointer-events: none`, absolutely positioned inside a `position: relative` parent, inherit a `className` prop for placement, and are **pure CSS/SVG with no per-frame React state**.

### 3.1 `<WeaveField />` — the identity field (S2, breathing weave)

The default plum-chapter background. Two counter-panning line fields plus matcha threads.

- Container: `inset: -60px` (bleed), `overflow: hidden` on the parent.
- Layer A: `repeating-linear-gradient(58deg, transparent 0 44px, var(--weave-line-strong) 44px 45px)`, `animation: panA 38s linear infinite`, `to { translate(90px, 52px) }`.
- Layer B: `repeating-linear-gradient(-58deg, transparent 0 44px, var(--weave-line-soft) 44px 45px)`, `animation: panB 46s linear infinite`, `to { translate(-90px, 52px) }`.
- Threads: 2px vertical, `linear-gradient(180deg, transparent, var(--thread), transparent)`, `left: 38%` and `71%`, `filter: blur(.4px)`, `thread 9s ease-in-out infinite` (second thread `animation-delay: 4.5s`, opacity .6), keyframes `0%,100% { translateY(-30%); opacity:.25 } 50% { translateY(30%); opacity:.9 }`.
- Vignette overlay: `--vignette-plum`.
- Props: `density?: "full" | "band" | "faint"` (opacity 1 / .6 / .35), `threads?: 0 | 1 | 2`, `speed?: number` (multiplies durations via `--weave-speed`), `grain?: boolean` (adds `<GrainLayer />`).
- Reduced motion: all `animation: none`; the static frame must still look intentional (the two fields at their offset, threads at mid opacity).

### 3.2 `<Constellation />` — orchestration (S3)

- Background: `radial-gradient(ellipse at 50% 42%, #241A22 0%, #150F14 70%)`.
- Inline SVG, `viewBox` scaled to container, `preserveAspectRatio="xMidYMid slice"`.
- Edges: `stroke: color-mix(in oklab, #95CA41 35%, transparent)`, `stroke-width: 1.2`, `stroke-dasharray: 6 10`, `animation: flow 4.5s linear infinite` with `to { stroke-dashoffset: -64 }`.
- Warm edges: same but `stroke: color-mix(in oklab, #F7E9D7 30%, transparent)`, duration 7s.
- Nodes: `fill: #F7E9D7`; hub node `fill: #95CA41` with a pulse (`.55 → 1`, 3.6s ease-in-out) and a halo circle (`fill:none`, `stroke: color-mix(in oklab, #95CA41 50%, transparent)`, `r: 6 → 26`, `opacity: .9 → 0`, 3.6s ease-out infinite).
- **Deterministic layout**: a hard-coded coordinate table (one hub, 7–11 nodes, 9–14 edges) — no `Math.random()` at render, or hydration will mismatch. Expose `density?: "light" | "full"` to choose between two tables.
- Props: `variant?: "orchestration" | "bare"` (`bare` = no hub halo, for section backdrops).

### 3.3 `<DawnBand />` — chapter transition (S4)

A 180–260px strip that carries the eye from a plum chapter into a rice one (or back).

- Background: `linear-gradient(180deg, #1A0B10 0%, #3D1219 55%, #4A1E22 100%)`.
- Slats: `repeating-linear-gradient(97deg, transparent 0 46px, var(--slat) 46px 62px)`, positioned `top:-20%; bottom:-20%; left:-30%; width:160%`, `filter: blur(.6px)`, `animation: slats 26s ease-in-out infinite alternate`, `from { translateX(-40px) } to { translateX(40px) }`.
- Glow line: 1px, `top: 58%`, `linear-gradient(90deg, transparent, color-mix(in oklab,#95CA41 70%, transparent), transparent)`, `glowline 8s ease-in-out infinite` (`.25 → .9`).
- Vignette: `radial-gradient(ellipse at 50% 55%, transparent 35%, rgba(10,4,7,.6) 100%)`.
- Optional chapter numeral: large outlined type at `right: 6%`, `-webkit-text-stroke: 1px color-mix(in oklab,#F7E9D7 22%, transparent)`, `color: transparent`. **Type face: Bricolage Grotesque, normal style** (the sample used Georgia italic — replace it; Georgia is not in this site's stack).
- Props: `numeral?: string`, `flip?: boolean` (mirrors gradient/slats vertically for rice→plum).

### 3.4 Shared: `<GrainLayer />` and glow

- `<GrainLayer opacity?>`: `inset: 0`, `pointer-events: none`, `opacity: var(--grain-opacity)`, `mix-blend-mode: overlay`, `background-image` = the inline `data:image/svg+xml` `feTurbulence` (fractalNoise, baseFrequency .9, numOctaves 2, 160×160) — same encoded SVG as the sample. Ships as a single shared constant so it is not duplicated in the bundle.
- `<Glow />`: a breathing box-shadow primitive using `--glow-sm`/`--glow-lg`, keyframes over 7s. It exists for the Campus desk monitor in B-06; build it, don't use it yet.

**Placement contract:** art components fill their parent. They must never be placed inside a `text-center` container as if they were content, and never above interactive controls (`z-index` stays below the content layer; content gets `position: relative; z-index: 1`).

### 3.5 `<Chapter />` and `<ChapterTransition />` — the scroll rhythm

`<Chapter tone="plum" | "rice" id? label?>` renders:
- `<section data-chapter={tone} className="chapter chapter--{tone}">` full-bleed, vertical padding from the chapter-pad tokens, `position: relative`, `overflow: hidden` (so the weave bleed clips).
- On `plum`: background `--chapter-plum`, text `--on-inverse`, muted `--on-inverse-muted`, hairline `--hairline-inverse`, and **`<WeaveField density="faint" />` by default** (opt out with `weave={false}`).
- On `rice`: background `--chapter-rice`, text `--ink`, muted `--ink-muted`, hairline `--hairline`, no default art.
- Inner `<div className="chapter__inner">` capped at `max-width: 75rem` with the site's horizontal gutters (reuse the existing container class if one exists — check `PageTemplate`/sections before adding a new one).
- `<ChapterTransition numeral? flip?>` = `<DawnBand />` with `margin-block: 0` and no extra padding.

**Scroll rhythm rule:** consecutive chapters must alternate tone. Loading two plum chapters back to back requires an explicit transition element between them. This is the "Monochrome" template's rhythm applied to our palette.

---

## 4. Global chrome

The repo has `Header`, `Footer`, `MegaMenu`, `MobileNav` and `MainLayout` already. **Evolve them in place** (same file paths if possible, new components under `src/components/chrome/` if the existing ones are too entangled). `MainLayout` must keep working as the single wrapper for all routes.

### 4.1 Header (topbar)

Structure, left to right:

1. **Logo** (existing asset, recolours per chapter) → `/`
2. **Primary nav — 4 top-level items maximum:**
   | Label | Behaviour | Target |
   |---|---|---|
   | `Home` | plain link | `/` |
   | `Academy` | dropdown — 2 items: `Academy overview` `/academy` · `Programme` `/academy/programme` | `/academy` |
   | `Products` | **mega menu** — 4 cards (below) | — (button) |
   | `Company` | dropdown — 3 items: `About` `/about` · `Security` `/security` · `Contact` `/contact` | — (button) |
3. **Right cluster:** `Enrol` (primary, matcha fill, plum text) → `https://learn.quintt.co.in` in a new tab with `rel="noopener noreferrer"`; `Brochure` (secondary, ghost with hairline) → opens a Radix dialog (see 4.2).

**Mega menu — `Products`**, 4 cards in a 2×2 grid (desktop panel ~720px wide, anchored under the trigger), each card: page name, one line, status chip, whole card is the link.

| Card | One line (verbatim from approved copy) | Chip |
|---|---|---|
| `Campus` → `/campus` | "Governance-first infrastructure with AI identities inside it." | `PILOT` |
| `Distribution` → `/distribution` | "The showcase of what Quintuple has done using IaaGS." | `PRODUCTION-READY · NO LIVE TENANT` |
| `Studio` → `/studio` | "Custom-built applications and IT services, on IaaGS." | `ENGAGING` |
| `MindFleet` → `/mindfleet` | "A complete organisation of AI — interaction, orchestration, execution." | `LAUNCHING FY27` |

⚠️ **MindFleet card target:** the route does not exist yet. Ship the card **without a link** (`<div>`, `aria-disabled`, cursor default, the chip reads `LAUNCHING FY27`) and add a `TODO(B-09)` comment to convert it to `/mindfleet`. Nothing in the chrome may 404.

Cards use hairlines, 2px radius, no shadows; hover = hairline turns matcha and the weave in the panel brightens slightly (transform/opacity only).

**Behaviour:**
- Radix `navigation-menu` (installed) for correctness: hover opens on desktop, click opens on touch, `Esc` closes, arrow keys move, focus returns to trigger.
- Panel: plum surface (`#3D1219` at 98%) with a **faint weave** behind the cards; open/close = opacity + 8px translateY, 180ms, no bounce.
- Header tone follows the chapter beneath it: read `data-chapter` from the section currently under the header (IntersectionObserver + a `scroll` fallback, throttled with `requestAnimationFrame`) and flip text/hairline/logo between rice-mode and plum-mode. On rice chapters the header is rice at 92% with `backdrop-filter: blur(10px)`; on plum chapters, plum at 92%. Hairline border appears after 24px of scroll.
- Height `--header-h` (desktop) / `--header-h-mobile`. Sticky, never hides on scroll (accessibility over cleverness).
- `aria-current="page"` on the active top-level item.
- Skip link as the first focusable element: `Skip to content` → `#main`.

**Mobile (<768px):** logo + `Enrol` + hamburger. Drawer from the right, full height, plum, with the same 4 categories as accordions (Products expands to the 4 cards stacked). Traps focus, locks body scroll, closes on `Esc` and on route navigation, returns focus to the hamburger. Accordion headers are buttons with `aria-expanded`.

### 4.2 Brochure dialog

Radix `dialog`, titled `Brochures`. Two rows, each a PDF link from `public/brochures/` (enumerate the actual filenames in the repo; label each with its programme name — `AG` and `FDE` — plus a mono caption "PDF · opens in a new tab"). Update `TODO(B-05)` so final brochure naming lands with the Programme package. No form, no email capture, no download gating in this package.

### 4.3 Footer

Three zones, plum chapter, `WeaveField density="faint"` behind:

1. **MindFleet pinch** (compact, hairline-bordered panel — not a full section):
   - kicker `MINDFLEET · THE MOONSHOT` · line "Everything we built was leading here." · chip `LAUNCHING FY27` · single CTA `See the preview today.` → `/studio` (approved target; **not** `/mindfleet`).
2. **Link grid** — four columns, mono column headers:
   - `ACADEMY`: Academy `/academy` · Programme `/academy/programme`
   - `PRODUCTS`: Campus `/campus` · Distribution `/distribution` · Studio `/studio` · MindFleet → **text only, not a link** (`LAUNCHING FY27`)
   - `COMPANY`: About `/about` · Security `/security` · Contact `/contact` · Careers `/careers`
   - `LEGAL`: Privacy `/privacy` · Terms `/terms` · Refunds `/refunds` · Cookies `/cookies` · Grievance `/grievance` · Accessibility `/accessibility`
3. **Base row:** category one-liner "Quintuple builds AI infrastructure institutions can govern from outside the model, and the Academy proves that infrastructure with real learners every week." · `legal@quintt.co.in` · registered office + copyright **kept exactly as they exist in the current `Footer.tsx`** (do not invent an address) · cookie preferences control (existing `CookiePreferences` — keep it wired).

Links: rice at 72% idle, rice at 100% + matcha underline on hover/focus. Never matcha body text on plum at small sizes below 4.5:1 — check it.

### 4.4 Kaniyan slot

Kaniyan is the site assistant. It is **not** shipped in this package, but its geometry must be reserved now:

- Add `--kaniyan-safe: 72px` and a documented `<KaniyanLauncher />` **stub** in `src/components/chrome/` that returns `null` and is **not mounted**. Comment its future contract: fixed bottom-right, 48px, plum fill with a matcha dot, opens a panel; on mobile the launcher must never overlap a primary CTA (that is why the safe zone exists).
- Add a CSS rule reserving `padding-bottom: var(--kaniyan-safe)` on the last chapter of the page at `<768px` so a future launcher cannot cover the closing CTA.
- Do not ship a dead button, do not ship a fake chat panel.

---

## 5. Accessibility and motion gates

- Skip link, one `<header>`, one `<nav aria-label="Primary">`, `<main id="main">` in `MainLayout`, one `<footer>`.
- Focus visible everywhere via `--focus-ring`; never remove outlines without replacing them.
- Hit targets ≥44×44px on mobile.
- `aria-expanded` / `aria-controls` on all disclosure triggers; `Esc` closes every overlay; focus is restored to the trigger.
- Reduced motion: `@media (prefers-reduced-motion: reduce)` inside every art CSS file sets `animation: none` and settles each element at a composed static position. Menus open/close with no transition. Header tone changes instantly.
- No animation on `width`, `height`, `top`, `left`. Transform/opacity/filter only. No `will-change` left on permanently.
- Colour is never the only signal (chips carry text; links carry underline on hover/focus).

---

## 6. Files expected

Create:
- `src/components/art/WeaveField.tsx` + `.css`
- `src/components/art/Constellation.tsx` + `.css`
- `src/components/art/DawnBand.tsx` + `.css`
- `src/components/art/GrainLayer.tsx` (+ shared grain constant)
- `src/components/art/Glow.tsx`
- `src/components/art/Chapter.tsx` + `.css` (Chapter + ChapterTransition)
- `src/components/chrome/SiteHeader.tsx`, `SiteFooter.tsx`, `MegaMenu.tsx`, `MobileNav.tsx`, `BrochureDialog.tsx`, `KaniyanLauncher.tsx` (stub) — or evolve the existing files in `src/components/layout/` and `src/components/ui/`, whichever keeps imports clean.

Modify:
- `src/index.css` — new tokens, chapter classes, reduced-motion rules, deprecation comment on legacy tints.
- `src/layouts/MainLayout.tsx` — mount the new header/footer, add `<main id="main">`.
- `src/content/navigation.ts` — the 4-item taxonomy with the mega-menu card data (one place, typed).

Delete only files that become genuinely unreferenced (grep first). Do not remove page sections.

---

## 7. Acceptance checklist (report against each number)

1. `npm run lint`, `npm test`, `npm run build` all pass; paste the tail of each output.
2. Header shows exactly 4 top-level items: Home · Academy · Products · Company, plus Enrol + Brochure.
3. Keyboard-only path works: skip link → nav → dropdown → mega menu → Enrol → Brochure dialog → footer, with visible focus at every step; `Esc` closes; focus returns.
4. Touch path works: tapping (not hovering) opens the mega menu; drawer accordions expand/collapse.
5. Mega menu shows 4 cards with the exact one-liners and chips in §4.1; **MindFleet is not a link** and nothing 404s.
6. No photography, `<img>`, or external art anywhere in the new chrome; every visual is CSS/SVG.
7. Grep shows no new usage of legacy tint tokens (`amethyst|verdant|topaz|crimson|blue-raw|--void|--navy`) outside the deprecated block.
8. With `prefers-reduced-motion: reduce` forced: weave/slats/dashes/halo are static and the layout still reads as designed; menus open instantly. State how you verified (devtools emulation or a temporary override).
9. Header tone flips correctly over rice and plum chapters on at least two existing pages (e.g. `/about` and `/security`).
10. All 16 existing routes still render (list them and confirm 200s from the dev server).
11. No horizontal scrollbar at 360px, 768px, 1024px, 1440px, 1920px; drawer is usable at 360px.
12. Contrast: body/muted text on both chapters ≥4.5:1, chips and focus ring ≥3:1 — report the measured values.
13. `<Chapter>` / `<ChapterTransition>` compile and are **ready but unused** — do not add a demo/scratch route. In the report, describe exactly how B-02 will render a chapter pair (which props, which tone order).
14. Bundle impact reported (built JS/CSS size before vs after).
15. No changes to `vercel.json`, `vite.config.ts`, CI, sitemap scripts, Supabase, or `.env*` — confirm with `git diff --stat`.
16. PR opened against the repo's default branch with a summary of what changed and what B-02 inherits; **not merged** by you.

---

## 8. Report format (relay this back verbatim)

```
B-01 REPORT
1. Files created / modified / deleted (paths)
2. Commands: lint / test / build — pass-fail + last 15 lines each
3. Screenshots or dev-server evidence: (list pages opened and what you saw)
4. Checklist 1–16: numbered, each PASS/FAIL with one line of evidence
5. Deviations from this package: (each, with reason)
6. Anything you could not do: (and why)
7. What B-02 (Home) can now assume exists
```
