# Website Wireframe and Layout Spec

- file: `website-website-program/website-wireframe-and-layout-spec-v1.0.md`
- version: v0.3 (design language + navigation APPROVED; page wireframes follow chat-first approval process)
- status: DRAFT — opened 2026-12-14 · v0.3 same day (process correction: wireframes verified in chat, authored to vault only after Founder approval)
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

**Wireframes are presented in chat for Founder verification first; they are authored into this vault only after approval.** Each page's wireframe is shown in full (grid · content blocks · motion · scene slots · breakpoints) for review. On approval it lands here as that page's section, in the §4 batch order.

| Page | State |
|---|---|
| Home | **Presented in chat 2026-12-14 — pending Founder approval** (not yet authored here) |
| About → Contact | queued behind Home |
