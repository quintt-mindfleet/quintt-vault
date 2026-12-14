# Website Wireframe and Layout Spec

- file: `website-website-program/website-wireframe-and-layout-spec-v1.0.md`
- version: v0.4 (Home wireframe APPROVED + authored; About presented)
- status: DRAFT — opened 2026-12-14 · v0.3 process correction (chat-first approval) · v0.4 Home approved same day
- owner: Founder · depends-on: narrative plan v2.9 · IA spec v1.2 (§3 to be amended per §2 below) · register v1.1 · Trial-4 palette
- governing rule (Founder 2026-12-14): **design first, assets after** — the wireframes define what imagery/motion assets the site needs; not the reverse.

## 1. Design language (hybrid — APPROVED 2026-12-14)

**Direction:** full cinematic website — great motions and scroll effects. Format = textual grid spec in the vault (confirmed), visual mockups after via the Figma→Studio pipeline if wanted.

**Source templates (all six checked):**

| Template | Role in the hybrid |
|---|---|
| **AI Lab (Solemn)** — ws-1083 *(primary candidate)* | **Tonal anchor.** What the Founder loves: **motion + UI component placement** — component-placement discipline is the standard every section must meet |
| **AI Company (Monochromatic)** — ws-1018 | **Scroll rhythm** — alternating background contrast so long pages breathe ("a colorful experience with just black and white") |
| **AI Studio** (marketplace) | **Section patterns** — stats band (count-ups over register-backed numbers), stages/process, honesty lists (= our limits sections) |
| **Fintech Company (Dark)** — ws-1069 | Trust surfaces (Security page) |
| **Business Consulting Firm** — ws-1029 | Services → proof → contact rhythm |
| **Tech Company (Business)** — ws-1054 | Structural IA discipline |

**Palette mapping (Trial-4 locked):** rhythm engine = **deep plum `#3D1219` ↔ rice white `#F7E9D7`** alternation; single accent = **matcha `#95CA41`** (CTAs, chips, count-up numbers) — monochrome discipline with one neon pop, in our colors.

**Motion stack (approved shortlist):**
- **Base layer (every page):** alternating-contrast scroll rhythm · reveal-on-scroll per section · **sticky scrollytelling** on big narrative moments (serves "one action per screen") · **count-ups** (register-backed numbers only) · text masks (plum gradient / abstract fills — **no photography**) · hover states
- **Optional signatures (design-phase calls):** marquee strips · custom cursor · page-transition wipes
- **Mandatory guardrails:** reduced-motion = full static fallback (release gate, C27) · mobile motion simplified · anti-split-layout (full-bleed sticky, never text-beside-image) · one action per screen (max 2 CTAs)

## 2. Navigation architecture (APPROVED 2026-12-14 — IA amended to v1.3)

**Rule:** 10 pages including Home cannot sit flat in the menu — **3–4 top-level items max**, categories expand via **mega menu / dropdown**.

**Proposed taxonomy (10 pages, 4 top-level):**

| Top-level | Expands to | Pattern |
|---|---|---|
| **Home** | — (direct) | no dropdown |
| **Academy** | Academy overview · Programme | simple dropdown |
| **Products** *(name pending)* | Campus · Distribution · Studio · MindFleet (moonshot, FY27) | **mega menu** — 4 cards, each with the footer one-liner |
| **Company** | About · Security · Contact | simple dropdown |

- Right cluster: **Enrol (primary) + Brochure (secondary)** per §3b · ghost "Sign in" → learn.quintt.co.in (treated as utility, not a nav item — final placement at wireframe)
- Mobile: hamburger → same 4 categories as accordions (mega = expanded section)
- Supersedes IA §3 "Primary nav (5 items) + right cluster" model — **IA → v1.3 on Founder nod** (Proof entry already dead: no proof page)
- Footer unchanged (IA v1.2): category one-liner · Academy · Campus · Distribution · Studio · MindFleet · About `#architecture` · legal set · `legal@` · office · copyright

## 3. Global chrome (applies to every wireframe)

- **Topbar:** logo · 4 nav items (above) · Enrol (primary, matcha) · Brochure (secondary) · sign-in utility
- **Kaniyan:** global chatbox launcher every page — never covers primary CTA on mobile (IA §3)
- **Breakpoints:** desktop (≥1200) = cinematic reference · tablet (768–1199) = grid simplifies to 2-col, motion reduced · mobile (<768) = single column, motion minimal
- **Consent:** cookie preferences footer control (C29); forms carry consent line (DB doc §4)

## 4. Wireframe index (batch order — confirmed)

Home (reference implementation) → About → Academy → Programme → Campus → Studio → Distribution → MindFleet → Security → Contact (+ brochure modal, legal set = restyle-only wireframes).

Per-page wireframe format: section-by-section — **grid columns · content block (bound to approved §Xa copy) · motion annotation · CTA placement · scene slot (asset hook) · breakpoint behavior.**

## 5. Page wireframes — approval process (Founder 2026-12-14)

**Wireframes are presented visually for Founder verification first (HTML wireframe viewer); they are authored into this vault only after approval.** On approval the page's wireframe lands here in the §4 batch order.

| Page | State |
|---|---|
| Home | **APPROVED 2026-12-14** (visual review, "exactly how i expect") — authored as §6 |
| About | presented in viewer 2026-12-14 — pending approval |
| Academy → Contact | queued |

## 6. Home wireframe — `/` (APPROVED 2026-12-14)

Bound to approved §1b copy + §1a visual directions. Chrome on every section: topbar (transparent over hero → solid plum after scroll) · Kaniyan launcher (never over CTAs) · footer continues plum.

### S1 · Hero — full viewport (100vh), plum field, centered stack
- **Grid:** single centered column (content ~1100px), full-bleed background layer
- **Blocks:** kicker `QUINTUPLE TECHNOLOGY` (mono-caps, matcha) → H1 "AI infrastructure your institution can defend." (Bricolage, rice, clamp 72–120px) → dek (rice/75%, max 720px) → CTA row: **Enrol** (matcha pill) + secondary ghost → chips ×4 (ACADEMY LIVE · CAMPUS PILOT · DISTRIBUTION ONE CUSTOMER · STUDIO ENGAGING, hairline mono) → evidence rail (180+ hours · 25 guided sessions · 5 modules · ₹10,000 — mono numerals, matcha dots)
- **Motion:** orbital weave continuous slow counter-rotation; type reveal on load, staggered kicker→H1→dek→CTAs→chips→rail; reduced-motion = static weave frame
- **Scene slot:** none — the weave motif *is* the image (§1a.1)
- ⚠️ **[OPEN — Founder]:** secondary CTA "See the proof → `/proof`" — page skipped (plan v2.7). Candidates: `#limits` anchor · `/security` · remove secondary. Re-target before build.
- **Breakpoints:** tablet — H1 scales, rail 2×2 · mobile — full stack, chips wrap, rail 2×2, weave opacity −40%

### S2 · `#why-now` — full-bleed scene band, min 100vh
- **Grid:** overlay text block (max 720px) **over** the scene — copy overlays, never sits beside (anti-split)
- **Blocks:** [SCENE-1] bg → overlay line "When the answer is challenged, the record simply holds." → headline "One model will not do everything." → four paragraphs (pattern story · "The model was never the hard part. Ownership was." · DPDP 13 May 2027 **[C45]** · governance para) → **vision line closes the section** (pull-quote, weighty)
- **Motion:** scene slow parallax/scrub; paragraphs reveal on scroll; vision line = final, slowest reveal
- **Scene slot: [SCENE-1 — generate, art-direction phase:** institutional office at dusk, one calm lit screen where a reconstruction holds (sources, access, decision), plum-graded, no faces**]**
- **Breakpoints:** mobile — scene static top image, text stacks below (still full-bleed)

### S3 · `#method` — rice field, diagrammatic
- **Grid:** centered diagram (max 900px) + stacked text modules (max 720px) — never beside-imagery
- **Blocks:** headline "Governance built outside the model." → inside/outside para → policy-at-data-layer para → QUINT naming para **[C46]** → **[DIAGRAM-1]** → upstream/downstream panels (2-col) → GEO definition block (mono, hairline box, plum on rice)
- **Motion:** SVG stroke draw-in on scroll; panels stagger-reveal; GEO block fade
- **Scene slot: [DIAGRAM-1 — vector blueprint:** five-loop architecture line-art, plum lines on rice, matcha node accents, numbered**]**
- **Breakpoints:** panels 2-col → 1-col; diagram scales, labels simplify on mobile

### S4 · `#products` — rice field
- **Grid:** Academy = full-width flagship band (12-col) · cards = 3-col equal · substrate line full-width
- **Blocks:** headline "Where it runs today." + kicker → Academy band (chip LIVE, copy, CTAs: Enrol → programme · For institutions → contact) → cards **01 CAMPUS/PILOT · 02 DISTRIBUTION/ONE CUSTOMER · 03 STUDIO/ENGAGING** (matcha index, chip = matcha dot + mono label, "On request →") → substrate line (MindFleet — architecture, About page)
- **Motion:** card stagger-reveal; hover border → matcha; chip dots subtle pulse
- **Scene slot: [CAPTURE-1 — Academy platform screenshot, Academy-gated (release gate C27)]**
- **Breakpoints:** 3-col → 1-col; band CTAs stack

### S5 · `#limits` — rice field, type-as-image
- **Grid:** full-width single column, hairline-divided rows
- **Blocks:** headline "What we cannot show you yet." → rows PRODUCTION / OUTCOME DATA / COVERAGE / ASSURANCE (mono labels + matcha dots) → closing procurement line → anti-persona = plum inset panel → citation chips
- **Motion:** rows reveal in sequence (slow, weighty easing); inset panel slide-in
- **Scene slot:** none — the honesty *is* the visual
- **Breakpoints:** rows full-width at all sizes; type clamp scales

### S6 · `#action` — plum band → footer
- **Grid:** centered stack, generous vertical air
- **Blocks:** headline "Start with the work that fits." → live line → provocation "What does six more months of un-auditable answers cost?" (approved) → CTA pair: **Enrol** (matcha pill) + **Talk to us** (ghost pill) → footer continues plum
- **Motion:** weave dimmed to 20% behind; CTA reveal; smooth handoff into footer
- **Scene slot:** weave reuse (dimmed)
- **Breakpoints:** pills stack full-width on mobile
