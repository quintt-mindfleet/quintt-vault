---
title: "BUILD-FE-033 — Marketing website design system and archetypes"
type: build-packet
doc_kind: build
status: active
version: v1.1
date: 2026-11-07
owner: Engineering
agent_scope: internal-exclude
related:
  - "[[visual-identity-and-art-direction-v0.1]]"
  - "[[website-archetype-and-component-specs-v1.0]]"
  - "[[website-copy-standard-hv1-conformance-v1.0]]"
  - "[[website-media-asset-spec-v1.0]]"
  - "[[website-site-architecture-and-page-specs-v1.1]]"
  - "[[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-033-marketing-website-design-system-and-archetypes-v1.0.md"
tags: [build-packet, frontend, website, design-system, tokens, archetypes]
---

# BUILD-FE-033 — Marketing website design system and archetypes

> **This packet builds `www.quintt.co.in` and nothing else. The Academy application is a separate surface with its own ratified direction and is out of scope.**

---

## RULES

1. **These tokens are the only colours.** No value may enter the codebase that is not in §3. No `#000`, no `#fff` literals in components, no opacity-modified accents, no gradients.
2. **No colour, type or spacing value may be taken from any reference document.** Four style references were reviewed; their palettes were explicitly rejected. A violet, lime, amber or parchment value appearing in a diff is a defect regardless of how good it looks.
3. **Asymmetry is a requirement, not a style.** Two consecutive sections of equal weight is a build defect (`R6`). See §7.
4. **No photography. Ever.** The only images are real captures of the live platform. No stock, no illustration, no 3D, no abstract art.
5. **No placeholder images.** If a capture is missing, the block is removed and the adjacent panel expands (§9).
6. **Copy follows HV-1.** A page that passes layout and fails `R3`/`R5`/`R7` is rejected. See §10.
7. **Nothing ships that fails the acceptance list in §12.**

---

## 1. Scope

**In scope:** the static marketing site — 21 routes, six archetypes, 13 components, one token layer.

**Out of scope and must not be touched:** `learn.quintt.co.in` and the Academy application (governed by [[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]); the Supabase schema beyond the enquiry edge function; the vault.

**Amendment v1.1 (7 Nov 2026).** The repository has now been audited. §14 replaces every assumption in this packet with measured fact. Read §14 before §2 — the paths there are the real ones.

**On the two-surface relationship.** The product uses violet `--action`, lime `--advance` and gold `--credential`. This site uses a single governed teal. That divergence is deliberate: the application is where work happens, the site is where an institution decides whether to trust us. The **shared** elements are Hanken Grotesk, IBM Plex Mono for governed facts, and the geometry. Do not harmonise the palettes in either direction without a decision record.

---

## 2. Repository contract

```
public/
  media/screenshots/{manifest.json, academy/, programme/, campus/, distribution/, proof/}
  media/og/
  media/documents/
src/
  tokens/          ← §3, single source
  components/      ← §6, exactly 13
  layouts/
  pages/  or  app/
```

- Tokens live in **one** file and are consumed everywhere. No component defines a literal.
- One component per file, named for its function.
- No CSS framework beyond utility classes generated from these tokens. If Tailwind is used, the theme in §3 is the entire extension — no defaults leaking through.

---

## 3. Tokens — authoritative and complete

```css
:root{
  /* colour */
  --canvas:      #FFFFFF;
  --panel:       #F5F5F4;
  --ink:         #292827;
  --ink-muted:   #6B6A67;
  --hairline:    #E7E5E4;
  --accent:      #0F5F54;
  --inverse:     #13182A;
  --on-inverse:  #FFFFFF;

  /* type */
  --font-sans: 'Hanken Grotesk', ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace;

  /* scale — desktop / mobile */
  --d1: clamp(38px, 5.6vw, 68px);   /* lh 1.04, -0.032em, weight 300 */
  --d2: clamp(30px, 3.8vw, 44px);   /* lh 1.12, -0.026em, weight 300 */
  --h3: clamp(24px, 2.6vw, 30px);   /* lh 1.20, -0.020em, weight 400 */
  --h4: clamp(20px, 1.9vw, 22px);   /* lh 1.30, -0.010em, weight 500 */
  --body-lg: 19px;                  /* lh 1.62 */
  --body:    17px;                  /* lh 1.65 */
  --small:   15px;                  /* lh 1.50 */
  --mono-label: 12px;               /* lh 1.40, +0.06em, uppercase */
  --mono-value: 14px;               /* lh 1.40 */

  /* space */
  --s1:4px; --s2:8px; --s3:12px; --s4:16px; --s5:24px;
  --s6:32px; --s7:48px; --s8:64px; --s9:96px; --s10:128px;

  /* layout */
  --maxw: 1200px;
  --gutter: 24px;
  --margin: 80px;      /* desktop; 24px below 900px */
  --measure: 64ch;

  /* shape */
  --r-panel: 2px;
  --r-btn: 3px;
  /* tables: 0 */

  /* border */
  --bd: 1px solid var(--hairline);
}
```

**Weights permitted: 300, 400, 500. No 600 or 700 anywhere.**

Accent contrast: `--accent` on `--canvas` = 5.9:1 (AA for normal text). `--ink-muted` on `--canvas` = 5.0:1 (AA). Record the computed table in the repo — do not assert it in a comment.

---

## 4. Typography

- Two families only. **Hanken Grotesk** (display + body), **IBM Plex Mono** (evidence only).
- Self-host a latin subset of each; `font-display: swap`; preload both; no third-party font CDN in production.
- **Mono never appears in a headline.** Mono marks a value that can be checked: a price, a date, a version, an error, a count, a policy name.
- Prose measure 64ch; deks 58ch; margin notes 30ch.
- Paragraph spacing `--s5`. Never indent.

---

## 5. Grid, spacing, shape

- 12 columns, `--gutter` 24px, `--maxw` 1200px, `--margin` 80px desktop.
- Section padding comes from **block weight**, not a constant: `tall` 104px, `standard` 88px, `line` 56px (desktop; halve below 900px).
- Radii: panels 2px, buttons 3px, tables 0. **Never 8px, never pill, except where explicitly stated.**
- **No box-shadow anywhere in the codebase.** Depth is surface value plus hairline.
- All images and embeds declare `width` and `height`.

---

## 6. Components — exactly 13

| # | Component | Spec |
|---|---|---|
| 1 | `Header` | Sticky, 64px, `rgba(255,255,255,.86)` + `backdrop-filter: blur(12px)`; border-bottom transparent → `--hairline` after 8px scroll; logo left, 5 nav items, ghost `Sign in`, one filled CTA |
| 2 | `Footer` | Category one-liner · 4 products · Studio · legal set · registered office · `legal@quintt.co.in` · **accountability line** |
| 3 | `Eyebrow` | Mono 12px uppercase +0.06em, `--ink-muted`, 24px rule prefix |
| 4 | `Display` | `--d1` / `--d2`, weight 300, per §3 |
| 5 | `Dek` | `--body-lg`, `--ink-muted`, 58ch |
| 6 | `Button` | filled (`--accent`) · outlined (1px `--ink`) · ghost; padding 13×22, radius 3px, 15px/500 |
| 7 | `EvidenceRail` | Full-bleed, `--hairline` top/bottom, 4 cells divided by 1px rules; mono value 21px + sans label 14.5px |
| 8 | `SpecTable` | `--hairline` rows; first cell mono 13.5px, 26% width; header row 1px `--ink`; no zebra |
| 9 | `FeatureBlock` | text 6 cols + panel 5 cols, **or** text 5 + table 6 |
| 10 | `SurfaceFrame` | 16:10, `--panel` fill, 1px `--hairline`, 2px radius, mono caption below at `--mono-label` |
| 11 | `InverseBand` | `--inverse` full-bleed; `--on-inverse` text; one filled button (`--on-inverse`) |
| 12 | `Marginalia` | text 7 cols + mono margin 4 cols; notes 1px-left-ruled, 12.5px, `--ink-muted`, with a mono uppercase label |
| 13 | `DenseTable` | full-width terms/coverage/schedule table |

**A fourteenth component requires escalation before it is written.** Components 12 and 13 exist because the template could otherwise only render equal-weight sections.

---

## 7. Archetypes and block weight

| Archetype | Routes | Weight |
|---|---|---|
| A Narrative | `/` | W5 |
| B Product | `/academy`, `/academy/programme`, `/campus`, `/distribution`, `/studio` | W5→W2 |
| C Evidence | `/proof`, `/security` | W4, `/proof` inverts its hero |
| D Company | `/about` | W3 |
| E Conversion | `/contact` | W1 |
| F Document | 6 legal + 404 + 500 | W0 |

**Block weight is data.** Each block declares `tall` (3–5 paragraphs) · `standard` (1–2) · `line` (one sentence). Padding derives from it.

**Hard checks:**
- No two consecutive blocks of equal weight.
- Every page of 300+ words contains at least one `Marginalia` or `DenseTable`.
- Never more than two `InverseBand`s per page, and never adjacent.
- B pages use the six slots in order: hero → evidence rail → body blocks → spec panel → proof → CTA band.

---

## 8. Build order

1. Tokens + type + grid → one page rendering a type specimen and all 13 components (this is the review gate; do not proceed on a broken specimen).
2. `Header`, `Footer`, `Button`, `Eyebrow`, `Display`, `Dek` — the chrome.
3. `/academy/programme` — the reference page, W5, already designed; build it exactly.
4. `/` — archetype A.
5. `/academy`, `/campus`, `/distribution`, `/studio` — B at their weights.
6. `/proof`, `/security` — C.
7. `/about` — D.
8. `/contact` — E, plus the enquiry edge function and the anon-key denial test.
9. Legal set, 404, 500 — F.
10. Redirects (all 13 legacy URLs → 200/301), `robots.txt`, `sitemap.xml`, `llms.txt`, structured data.
11. Media manifest consumption.

**Build environment note:** development happens in a separate Arena account with repository access; this packet is the handoff. Do not assume access to the vault from the build environment — everything needed is in this packet and the five documents listed in `related`.

---

## 9. Media

Read `public/media/screenshots/manifest.json` at build time. Never hard-code a path.

- Entry requires `piiCleared: true`; otherwise the asset does not render.
- Asset missing → the proof block is **removed** and the adjacent panel expands. No placeholder, no mockup, no "coming soon".
- Caption prints the capture date from the manifest; it must match the filename.

Full rules: [[website-media-asset-spec-v1.0]].

---

## 10. Copy — HV-1 is binding

| Rule | Requirement |
|---|---|
| R1 | Footer accountability line, dated, on every page |
| R3 | Sentence-length SD > 7 words; at least one fragment ≤ 4 words and one sentence ≥ 30 words per page |
| R4 | No "studies show", "many institutions", "every AI company". Name a number, framework, place or date — or cut the sentence |
| R5 | One genuine concession per page of 300+ words, weakening our own position |
| R6 | Structural asymmetry — see §7 |
| R7 | No contrast-reframe ("it's not X, it's Y"), no hollow hooks, no hedging preambles, no "moreover/furthermore/additionally", no rotating filler |

**"Compound" is banned as a verb.** Permitted only as a proper noun inside our own principle names.

**CI must fail on:** `it's not`, `that's not`, `here's the thing`, `the best part`, `studies show`, `moreover`, `furthermore`, `additionally`, `it's important to note`, `shapes the future`, `earns trust`, `built different`.

Full standard: [[website-copy-standard-hv1-conformance-v1.0]].

---

## 11. Banned devices

Particle fields · gradient orbs · 3D tilt · autoplay video · logo marquees · custom cursors · scroll-hijacking · scroll-progress indicators · count-up numbers · parallax · decorative AI imagery · Lottie · three.js · GSAP · box shadows · photography · pill buttons · 8px+ radii.

Animation is `IntersectionObserver` reveal only, plays once, ~6KB total, and collapses to a static end state under `prefers-reduced-motion`.

---

## 12. Acceptance — the build is done when

| # | Check |
|---|---|
| 1 | A grep of the codebase for `#` hex values outside the token file returns nothing |
| 2 | 13 components exist; no fourteenth |
| 3 | Every page satisfies its archetype weight and the asymmetry rule |
| 4 | CI copy grep list returns zero |
| 5 | Accountability line present and dated on all 21 routes |
| 6 | axe-core: zero critical and serious on P0 pages |
| 7 | Mobile p75 CWV all "Good" |
| 8 | All 13 legacy URLs return 200 or 301 — none 404 |
| 9 | Anonymous key cannot read `enquiries` — demonstrated, not asserted |
| 10 | Zero legacy product names in rendered HTML |
| 11 | `/mindfleet` does not exist |
| 12 | With the media manifest emptied, no page breaks |
| 13 | Reduced-motion pass: no content hidden behind animation |
| 14 | Contrast table computed and committed |

---

## 13. Escalate rather than improvise

Stop and ask when: a page needs a fourteenth component · a claim has no register row · a design decision is not covered here · a screenshot is missing and the layout depends on it · two rules conflict.

**Do not invent a colour, a component, a claim, or a source. Every one of those has already gone wrong once in this programme.**

---

## 14. Repository reality — amendment v1.1

Source: [[audit-fe-003-results-and-conflicts-v1.0]]. Audit of `quintt-ai/quintt` @ `d447463`.

### 14.1 What we are actually amending

Vite 7 · React 18 · **TanStack Start + Router** (file-based) · Nitro preset `node_server` · Tailwind 3.4 · TypeScript with `strict: false` · npm · Node 22 in Docker, 20 in `.nvmrc`.

**It is an SSR Node app, not a static export.** There is no CloudFront/S3 static path to reuse. Nitro's preset is where the hosting decision lives.

| Real path | Replaces the assumed |
|---|---|
| `src/routes/*.tsx` (TanStack file routes) + generated `src/routeTree.gen.ts` | `pages/` or `app/` |
| `src/index.css` — the entire token layer | `src/tokens/` |
| `tailwind.config.ts` | the assumed extension |
| `src/components/` — 62 components | the assumed 13 |
| `src/content/*.json` | copy storage |
| `src/layouts/MainLayout.tsx` | `layouts/` |
| `public/` — **30 MB**, including 20 design-handoff PNGs | asset root |
| `api/events.ts`, `src/server.ts` | API |
| `supabase/functions/contact-submit/` | form handler |

### 14.2 The visual layer is replaced, not modified

`src/index.css` and `tailwind.config.ts` are rewritten in full against §3. Every one of the existing tokens goes: `--amethyst`, `--topaz`, `--verdant`, `--crimson`, `--deep-1…4`, `--aurora-*`, `--shadow-glow-*`, `--glass-*`, and `darkMode: class`.

Five font families are loaded two different ways (Inter + JetBrains Mono via CSS `@import`; IBM Plex Mono + Manrope + Space Grotesk via `__root.tsx`). Reduce to **Hanken Grotesk + IBM Plex Mono**, self-hosted, latin subset.

Any hard-coded hex outside the token file is a defect and must be moved or deleted: `Contact.tsx` (4), `RequestAccessModal.tsx` (1), `error-page.ts` (5), `index.css` utilities (11).

### 14.3 Route operations

| Op | Routes |
|---|---|
| **Rework** (12) | `/`, `/academy`, `/about`, `/proof`, `/security`, `/contact`, `/careers`, `/privacy`, `/terms`, `/accessibility`, `404`, `500` |
| **Create** (9) | `/academy/programme`, `/campus`, `/distribution`, `/studio`, `/status`, `/kaniyan`, `/refunds`, `/grievance`, `/cookies` |
| **Retire with 301** (5) | `/edu-os` → `/campus` · `/distributor-os` → `/distribution` · `/mindfleet` → `/about#architecture` · `/mindfleet/edu-os` · `/mindfleet/distributor-os` |

**Retiring a route is four edits, not one:** delete the route file, add the 301 in `src/server.ts`, remove the path from `scripts/public-routes.mjs`, then run `npm run sitemap:generate` and commit the regenerated `public/sitemap.xml`. *Corrected by RELAY-FE-001: `public-routes.mjs` only exports data, `generate-sitemap.mjs` writes the file, and the build does not invoke it — so the sitemap drifts silently unless it is wired into the build.*

### 14.4 Component disposition

| Op | Components |
|---|---|
| **Keep, restyle** | `canonical/Navbar`, `canonical/Footer`, `CTABand`, `FeatureGrid`, `SectionShell`, `LegalPageTemplate`, `primitives/EvidenceBlock` |
| **Rewrite** | `sections/HeroSection` → six-slot hero |
| **Build new (8)** | `Button`, `Eyebrow`, `Display`, `Dek`, `SpecTable`, `SurfaceFrame`, `Marginalia`, `DenseTable` |
| **Delete** | `RequestAccessModal` (fakes its submit with a 2.2 s timer) · `components/Navbar.tsx` (duplicate) · unused `AuthPageRoute` |
| **Retire with the aesthetic (~20)** | `AboutConstitution`, `MarkMeaningDiagram`, `LayerStack`, `StrategicBridgeDiagram`, `GovernedSubstrateDiagram`, `PersonaBridge`, `DoctrineGridSection`, `FlagshipReveal`, `DossierStack`, `ProofGallery`, `MechanismDetailPanel`, and the remaining bespoke diagram sections |

### 14.5 Build order, revised

1. **Verify the build.** `npm ci && npm run build` on `main`. If it fails, fix that first — nothing else is worth doing.
2. Determine what is deployed (Fly.io release history or the `VITE_BUILD_ID` in production).
3. Resolve C-1 and C-2 (hosting region, Supabase project) — **founder decisions, see §14.6**.
4. Token layer replacement + type specimen + the 13 components.
5. Route operations: retire 5, create 9, rework 12.
6. Delete the diagram components and the fake form.
7. SEO: one canonical mechanism, regenerate sitemap from the new route list, rewrite `llms.txt`.
8. Media manifest, redirects, acceptance.

### 14.6 Blockers that are not engineering

| # | Blocker | Why it stops work |
|---|---|---|
| **C-1** | App runs on **Fly.io `sin` (Singapore)**; the plan and claim register assert AWS `ap-south-1`. | Any published India-residency statement is currently false. Either move the app or change the claim |
| **C-2** | Live enquiries land in Supabase **`adbmjmkguhzcaxjeldxq`**, a project outside this programme | Writing a new form without knowing what holds live leads risks losing them |
| **C-4** | GA4 / Meta Pixel adapters exist behind env flags | If set in production, the privacy-first analytics decision is being violated right now |

**Do not begin §14.5 step 4 until C-1 and C-2 are answered.** Steps 1–2 are safe immediately and are the only things that should happen first.

### 14.7 AWS target — recommendation (D-INFRA-01 resolved 7 Nov)

**Ruling: the new site deploys to AWS `ap-south-1` (Mumbai).** Fly.io `sin` is retired at cutover.

Keep the Nitro preset at `node-server` and run it as a **container**. This is not a preference — `src/server.ts` implements the bare-domain 308, HSTS, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy`, and it is where the **301 table for the five retired routes will live**. Moving to `aws-lambda` would force that whole middleware layer to be rewritten against a different request model for no benefit on a marketing site.

| Option | Shape | Monthly | Verdict |
|---|---|---|---|
| **ECS Fargate + ALB + ACM**, CloudFront in front | 2 tasks × 0.5 vCPU / 1 GB, multi-AZ, rolling deploys, no patching | **≈$40–55** | **Recommended.** The managed default: health checks, zero-downtime deploys, nothing to patch |
| **EC2 `t4g.small` + Docker + Caddy** | single instance, Docker Compose, automatic TLS | **≈$13–18** | Lean alternative. Acceptable for a marketing site; you own patching and the single-AZ risk |
| Lambda (`aws-lambda` preset) | serverless SSR | ≈$5–10 | Not recommended — middleware rewrite, cold starts |

Both work with health checks at `/` and the existing `Dockerfile`. Whichever is chosen, the deployment contract does not change: a container that listens on `$PORT` and serves SSR.

**This raises hosting cost from roughly $7/mo on Fly to $40/mo.** That is the price of the India-residency claim — worth stating plainly, because C20 is a sales asset to institutional buyers, not an engineering preference.

