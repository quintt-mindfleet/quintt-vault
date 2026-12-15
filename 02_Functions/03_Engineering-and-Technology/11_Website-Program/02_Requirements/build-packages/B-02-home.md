# B-02 — Home page (`/`)

- package: B-02 of B-01…B-14
- depends on: B-01 (merged PR #26 — chrome, tokens, `Chapter`/`ChapterTransition`, `WeaveField`, `Constellation`, `DawnBand`, `GrainLayer`, `Glow`)
- status: ISSUED 2026-12-15 — awaiting implementation report
- goal: the reference implementation of the whole site. Every later page copies the section discipline, motion timing and honesty formatting established here.

---

## 0. Scope

Rebuild `/` as six full-bleed chapters in a **plum → plum(scene) → rice → rice → rice → plum** rhythm. All copy below is **approved and verbatim** — do not rewrite, shorten, re-punctuate, or "improve" a single sentence. Where a line is marked *live verbatim*, take the existing string out of the repo and keep it exactly.

Also in scope (small, carry-over from B-01's report):
- **Fix `--ink-muted`:** raise the mix from 62% ink → **66% ink**, so muted body text on rice clears 4.5:1 (reported 4.48:1). Verify with a measured ratio and report it. Check nothing else visually collapses.
- Add an **`overlay` mode** to `SiteHeader` (see §1).

Out of scope: other pages, `/mindfleet`, contact form wiring, brochure PDF design, Kaniyan behaviour, deploy config.

---

## 1. Header on Home

§6 requires: **transparent over the hero → solid plum after scroll.**

Implement a general mechanism, not a Home hack: if the first chapter in the document carries `data-header-overlay`, `SiteHeader` renders transparent (no background, no hairline, rice text — correct because the hero is plum) and transitions to its normal tone state after `scrollY > 0.6 × innerHeight`. Reduced motion = instant switch. Keep the existing `data-chapter` tone detection for everything below the fold. Do not add a second scroll listener if one already exists — extend it.

---

## 2. The six chapters

Use `<Chapter>` / `<ChapterTransition>` from B-01. Chapter order and tone:

| # | id | tone | content |
|---|---|---|---|
| S1 | hero | plum (full viewport, `data-header-overlay`) | hero stack |
| S2 | `why-now` | plum, min 100vh, `<DuskOffice>` background | scene overlay copy |
| — | — | `<ChapterTransition numeral="01" />` | plum → rice handoff |
| S3 | `method` | rice | diagram + text modules |
| S4 | `products` | rice | flagship band + 3 cards |
| S5 | `limits` | rice | type-as-image honesty rows |
| S6 | `action` | plum (weave dimmed to 20%) | closing CTAs → footer |

Rice chapters may sit adjacent (S3→S4→S5) but must be separated by a **hairline rule** (`1px --hairline`, full-bleed) and a change of internal rhythm (S3 diagrammatic, S4 cards, S5 rows) — no two adjacent rice chapters may share the same layout.

---

### S1 · Hero — full viewport, plum field, centered stack

Content width ~1100px, centered. Background: `<WeaveField density="full" threads={2} grain />` + a `<Constellation variant="bare" density="light" />` behind at low opacity (the orbital weave reading as a five-band field, not a brain). Optional third element: three trajectory lines at matcha 25% — only if they stay strictly behind type.

Blocks, in order:

1. Kicker — mono-caps, matcha: `QUINTUPLE TECHNOLOGY`
2. H1 — Bricolage, rice, `clamp(72px, 9vw, 120px)`, tight leading, max ~14ch per line:
   **AI infrastructure your institution can defend.**
3. Dek — rice/75%, max 720px:
   **Every answer cited, every access controlled, every decision reconstructable by someone who was not in the room when the decision was made.**
4. CTA row — **one action only**: `Enrol` (matcha pill, plum text) → `/academy/programme`. **No secondary CTA, no "See the proof", no `/proof` link anywhere.**
5. Chips — 4, hairline mono, rice text: `ACADEMY LIVE` · `CAMPUS PILOT` · `DISTRIBUTION ONE CUSTOMER` · `STUDIO ENGAGING`
6. Evidence rail — mono numerals, matcha dots, 4 items: `180+ hours` · `25 guided sessions` · `5 modules` · `₹10,000`

**Count-ups:** the four rail numerals animate 0 → value with a **mono digit feel** (no easing bounce, ~900ms, staggered). SSR and reduced-motion output the **final values as plain text** — the number must never be absent or "0" without JS. Only these four numbers may animate.

**Motion:** weave continuous; on load, staggered reveal kicker → H1 (mask/line reveal using the existing `maskHeadings` helper) → dek → CTA → chips → rail, total ≤1.2s, no element waits more than 300ms after the previous. Scroll exit: gentle parallax/opacity fade on the stack (`heroExit` helper), weave unaffected.

**Breakpoints:** tablet — H1 scales down, rail 2×2 · mobile — full stack, chips wrap to 2 lines, rail 2×2, weave opacity −40%.

---

### S2 · `#why-now` — full-bleed scene band, min 100vh

**New art component `<DuskOffice />`** (`src/components/art/DuskOffice.tsx` + `.css`) — a code-art abstraction of the 6-PM moment, built from the approved sample and **reused later in B-06 Campus** via props. Mechanism (keep the sample's values):

- Stage gradient: `linear-gradient(180deg, #221730 0%, #3D1E2E 45%, #2A1218 78%, #180A0E 100%)`.
- Window: centered, 72% × 52%, `linear-gradient(180deg,#3A2E5E 0%,#6A3A52 55%,#9A5A3E 88%,#5A2E28 100%)`, 3px dark frame `#12080C`, inset shadow 60px `rgba(10,4,8,.55)`.
- Mullions: 3px bars at 33%/66% vertical and 52% horizontal, `#12080C`.
- Skyline: bottom band 34%, the sample's stepped skyline via layered `linear-gradient(90deg,…)` blocks in `#1C1030/#241438/#180E2A/#201236/#1A0F2E/#221440`.
- Streetlamp: 6px dot at `left:22%; bottom:26%`, `#E8A860`, glow `0 0 18px 8px rgba(232,168,96,.45)`.
- Desk: bottom 30%, `linear-gradient(180deg,#221016,#15080C)`, 3px top edge `#0E0508`.
- Monitor: 150×92px above the desk, `linear-gradient(180deg,#D8DFC8,#B8C8A8)`, 4px frame, **breathing glow** (`--glow-sm`/`--glow-lg`, 7s ease-in-out) — use the `<Glow />` primitive from B-01.
- Dust motes: 6–10 3px dots, `rgba(247,233,215,.65)`, `drift` 14–22s linear infinite, random-looking but **hard-coded** positions (no `Math.random()` at render).
- Grain + vignette on top. **No people, no faces, no text inside the art.**

Props: `variant?: "band" | "hero"` (band = S2 here; hero = larger, for Campus later), `parallax?: boolean`. `aria-hidden`, `pointer-events:none`. Reduced motion: everything static, monitor glow settled at its mid value, motes at fixed positions.

Overlay text block — max 720px, sits **over** the art (never beside), bottom-left or centered per §6's overlay read, with a subtle plum scrim behind the type so contrast stays ≥7:1:

1. Overlay line (mono or lead-size, rice): **When the answer is challenged, the record simply holds.**
2. Headline (Bricolage, rice, clamp): **One model will not do everything.**
3. Four paragraphs, rice/85%, max 64ch — verbatim:
   > Here is the pattern we keep seeing. An institution buys AI software that impresses everyone in the room. The pilot works. Then a question arrives that nobody owns — from procurement, from security, from the person who has to sign — and the decision quietly dies.
   >
   > The model was never the hard part. Ownership was.
   >
   > On 13 May 2027, the DPDP Act's obligations stop being a calendar item.
   >
   > Governance is the part that gets skipped. It is also the part that decides whether an answer still holds when it is challenged — a year later, in front of someone who was not in the room.
4. **Vision line closes the section** — pull-quote, oversized Bricolage, rice, the weightiest type after the H1:
   **To redefine how humans and intelligent systems collaborate, creating a world where autonomy serves purpose and innovation remains accountable.**

**Motion:** scene scroll-parallax (background translates ~8–12% of viewport over the section's scroll; window slower than desk, subtle only). Paragraphs reveal in sequence on scroll; the vision line is the last and slowest reveal (longest delay, no bounce). Mobile: scene becomes a static top band, text stacks below, still full-bleed.

---

### S3 · `#method` — rice field, diagrammatic

1. Headline: **Governance built outside the model.**
2. Three paragraphs, verbatim:
   > Governance inside a model is a suggestion. Outside it — where the data lives, where identity is enforced, where a refusal is recorded — it is an obligation you can keep.
   >
   > Policy is enforced at the data layer rather than in the application, so a query that should be refused is refused by the database, not filtered out by code somebody may adjust later. When an auditor asks what your system did last Tuesday and why, the answer is a record rather than a reconstruction.
   >
   > That layer has a name: **QUINT** — Quintuple Unified Intelligence Neural Technology. It is the governance-first technology layer for AI: identity, roles, citation and refusal, enforced before data crosses a boundary.
   (Keep QUINT expanded on first use in the page. No deployment claim anywhere near it.)
3. **[DIAGRAM-1] — new `<FiveLoopDiagram />`** (`src/components/art/`): inline SVG, max 900px, centered, **plum hairline line-art on rice** (`stroke: color-mix(in oklab,#3D1219 45%, transparent)`, `stroke-width: 1.25`), five loops numbered `01`–`05` in mono, **matcha node accents** (`#95CA41`, r 3–4) where a loop crosses the central spine, and a base spine labelled `QUINT` in mono. No invented product names — numerals and `QUINT` only. Add a single mono caption under it, verbatim fragment from the GEO block: `Identity, roles, citation and refusal — enforced at the data layer, before data crosses a boundary.`
   - Geometry is deterministic (hand-authored coordinates). Hover/focus on a loop is optional; if added, it must not move the layout and must be keyboard reachable only via a static legend — do not make the diagram a tab-stop trap.
   - Motion: stroke draw-in on scroll (`drawRules`/`stroke-dashoffset` pattern already in `motionHelpers`), nodes fade in after the strokes, once, no loop.
4. Upstream/downstream panels — 2 columns, hairline-bordered, rice/panel background: **keep the live verbatim panel copy already in the repo** (grep the existing Home method section). Panels stack to 1 column below 768px.
5. GEO definition block — mono, hairline box, plum on rice, full width max 900px, verbatim:
   `QUINT (Quintuple Unified Intelligence Neural Technology) is the governance-first technology layer built by Quintuple Technology, Chennai. It enforces policy at the data layer — identity, roles, citation and refusal — before data crosses a boundary. Built for institutions whose outputs must survive audit: DPDP, procurement, internal sign-off. It is a layer: not a model, not a dashboard, not a no-code tool.`

**Motion:** diagram draws in; panels stagger; GEO block fades last. Nothing animates a second time.

---

### S4 · `#products` — rice field

1. Headline: **Where it runs today.**
2. Kicker (claim-safe, verbatim): **Four things running today — and what each one is for.**
3. **Academy flagship band** — full width, 12-col, plum panel with `<WeaveField density="band" />` behind (this is the one plum surface inside a rice chapter — allowed, it is a card, not a chapter):
   - chip `LIVE` (matcha dot + mono label)
   - line, verbatim: **Quintuple's governance-first learning platform: real learners, real tutors, and an assessor escalation that is built in — every week.**
   - CTAs: `Enrol` → `/academy/programme` (primary) · `For institutions` → `/contact` (ghost)
   - **No product screenshot.** CAPTURE-1 is gated and does not exist — do **not** mock up a UI, do not invent a fake dashboard. If no real capture exists, the band is type + weave only. (If a real capture exists in the repo, it ships inside a hairline frame with a mono caption — otherwise omit.)
4. **Three cards**, equal, 3-col → 1-col, hairline `plum/15` borders, 2–4px radius, matcha index numerals, status chip = matcha dot + mono label:
   - `01` **CAMPUS** — chip `PILOT` · *Institutional deployment, aggregate-only data access* · action `On request →` → `/contact?intent=campus`
   - `02` **DISTRIBUTION** — chip `ONE CUSTOMER` (zero live tenants) · *Order, credit and route for field operations* · action `On request →` → `/contact?intent=distribution`
   - `03` **STUDIO** — chip `ENGAGING` · *Build, rescue and extend engagements* · action `On request →` → `/contact?intent=studio`
   Card body links to its page (`/campus`, `/distribution`, `/studio`); the small `On request` action links to the contact intent. Two different targets in one card is fine — the card is the destination, `On request` is the conversation.
5. **Substrate line**, full width, mono, muted: **MindFleet — the platform QUINT powers — is architecture rather than a product. It is described on the About page.** → link the words "About page" to `/about`. No MindFleet CTA here.

**Motion:** card stagger (60–80ms), hover = hairline turns matcha (no lift, no shadow), chip dots pulse subtly (2.5–3.5s, opacity only). Reduced motion: no pulse, no stagger.

---

### S5 · `#limits` — rice field, type-as-image

1. Headline, oversized Bricolage (this is the section's image): **What we cannot show you yet.**
2. Four rows, hairline-divided, full width at every size, mono label + matcha dot on the left, body right:
   `PRODUCTION` · `OUTCOME DATA` · `COVERAGE` · `ASSURANCE`
   **Keep the live verbatim row bodies from the repo** — do not rewrite, do not soften. (Grep the existing limits section; if a row body is missing in the repo, report it rather than inventing one.)
3. Closing line, verbatim: **If your procurement needs a case study and a SOC 2 report, we are not that vendor yet. You should learn that in the first meeting rather than the third.**
4. Anti-persona — **single plum inset panel** (full-width, inset within the chapter, radius 2–3px), rice text, verbatim: **If you want a no-code chatbot wrapper or a consumer prompt toy, we are the wrong vendor. If your outputs must survive audit, DPDP scrutiny or institutional sign-off, you are in the right place.**
5. Citation chips — keep the existing citation chips from the repo; chips are mono, hairline, non-interactive unless they already link somewhere real.

**Motion:** rows reveal in sequence, slow and weighty (600–700ms each, small 12px rise, no bounce, 90ms stagger), inset panel slides in after. Nothing pulses here. Reduced motion: everything visible, no transitions.

---

### S6 · `#action` — plum band, closing

1. Headline: **Start with the work that fits.**
2. Line, verbatim: **If the programme is wrong for you, you will be told so in the first conversation.**
3. Provocation, verbatim, set larger than body but smaller than the headline: **What does six more months of un-auditable answers cost?**
4. CTA pair: `Enrol` (matcha pill) → `/academy/programme` · `Talk to us` (ghost pill, rice hairline) → `/contact`
5. Background: `<WeaveField density="faint" />` at **20% opacity**, off-center. Generous vertical air (≥160px desktop). Footer continues plum — no visual seam between this chapter and the footer (but keep the footer a separate landmark).

**Motion:** CTAs reveal last; handoff into the footer is a single continuous plum field, no transition element. Mobile: pills stack full-width.

---

## 3. Engineering instructions

1. **Retire the old home composition cleanly.** `/` currently renders `PageTemplate` with a home special-case and six `Home*` section components (plus several orphan `Home*.tsx`). Replace with a composed home page (e.g. `src/routes/index.tsx` → `<HomePage />` in `src/components/sections/home/`), built on `Chapter`. Keep `PageTemplate` for the other routes. Grep first; delete only files that become truly unreferenced; do not break the other 15 routes.
2. **Preserve SEO/meta exactly.** Copy the existing `<head>` for `/` (title, description, canonical, OG/Twitter) and the JSON-LD if present, unchanged. Do not regress `react-helmet`/router-head behaviour.
3. **Copy lives in data, not JSX.** Put the approved strings in one typed module (e.g. `src/content/pages/home.ts`) with section keys, and render from it. This is what makes the next 12 pages cheap. Every string must be copy-paste identical to §2 above.
4. **Reduced motion is a release gate.** Every animated element must have a static composed state. Verify with devtools emulation and report exactly how.
5. **No layout shift.** Hero H1 and rail must not jump when fonts load or count-ups start (reserve space; count-ups start from the final width).
6. **Performance.** No new dependencies. Keep the route's JS within ~+15% of today's home route. First-view animation must not block LCP — the H1 must be paintable before any GSAP timeline runs (animate via transform/opacity only, never delay paint with JS).
7. **`--ink-muted` fix** from §0, with a measured before/after ratio.
8. **Accessibility:** one `<h1>`; sections in heading order; chips are not links; the diagram is `role="img"` with an `aria-label` summarising the five loops + QUINT spine; ruby/₹ reads correctly (`₹10,000`); the DPDP sentence includes its date as plain text.
9. **Keep the page in one scroll, no horizontal overflow** at 360 / 768 / 1024 / 1440 / 1920.

---

## 4. Acceptance checklist (report against each number)

1. `npm run lint`, `npm test`, `npm run build` pass; paste the tails.
2. All six sections render in the order and tones of §2; chapter ids `#why-now`, `#method`, `#products`, `#limits`, `#action` exist as anchors.
3. Hero carries **exactly one** CTA (`Enrol` → `/academy/programme`). Grep proves no `See the proof`, no `/proof` anywhere in the repo's new code.
4. Copy fidelity: paste a diff-style list showing each of the 12 approved strings present verbatim (H1, dek, 4 chips, why-now headline + overlay line + vision line, method headline, products headline + kicker, Academy line, limits headline, closing line, anti-persona, action headline + line + provocation). Flag any string you had to take from the repo as *live verbatim* and quote it.
5. Evidence rail shows `180+ hours`, `25 guided sessions`, `5 modules`, `₹10,000`; count-up animates once, ends on the exact value; with JS disabled and with reduced motion, the values render as final text in the SSR HTML (paste the SSR snippet).
6. `<DuskOffice />` exists, is pure CSS/SVG, contains no image/video/base64 and no faces; parallax is ≤12% of viewport; static under reduced motion.
7. `<FiveLoopDiagram />` is inline SVG, draws in once on scroll, and carries `role="img"` + `aria-label`; no invented product names inside it (only 01–05, `QUINT`).
8. `#products` contains **no fabricated product UI** — either a real capture in a hairline frame or type + weave only. State which.
9. The three cards use the exact chips `PILOT`, `ONE CUSTOMER` (zero live tenants), `ENGAGING`, and their `On request →` links point at `/contact?intent=campus|distribution|studio`.
10. Substrate line present and links "About page" → `/about`; no MindFleet CTA in S4.
11. `#limits` shows all four rows with the live verbatim bodies (quote them), the closing line, and the plum anti-persona panel. If any live body was missing, say so.
12. Header: transparent over the hero, solid after ~0.6×vh, correct tone over rice chapters, no flash/mismatch on load; mechanism is generic (`data-header-overlay`), not Home-specific. Describe how it behaves on `/about` (should be unchanged).
13. Reduced motion: all six sections render complete, static and readable — paste the list of elements that lose animation and confirm the vision line and diagram are still visible (not stuck at `opacity: 0`).
14. Failure mode check: with JS blocked after HTML, no section is invisible (the reveal system's `scripting: none` fallback still works — confirm it covers the new components).
15. Responsive: no horizontal scroll at 360/768/1024/1440/1920; H1 does not overflow at 360; pills stack; cards 1-col; diagram scales with simplified labels.
16. Performance: report home route JS/CSS size before vs after, and the four largest chunks. No new npm dependencies; `git diff --stat` shows only intended files (`vercel.json`, `vite.config.ts`, CI, sitemap scripts, Supabase, `.env*` untouched).
17. `--ink-muted` raised to 66% ink with measured ratio ≥4.6:1 on rice, and a note on any visual side effects.
18. PR opened against the default branch, not merged, titled `B-02: Home`.

---

## 5. Report format (relay back verbatim)

```
B-02 REPORT
1. Files created / modified / deleted
2. lint / test / build — tails
3. Section-by-section: id, tone, what a visitor sees (2–3 lines each)
4. Copy fidelity table: string -> present? verbatim? source (package | repo live)
5. Checklist 1–18: PASS/FAIL + one line of evidence
6. Deviations (each + reason)
7. Not done / blocked (and why)
8. What B-03 (About) can now assume exists
```
