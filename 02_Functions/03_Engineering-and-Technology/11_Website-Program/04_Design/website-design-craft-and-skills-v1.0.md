---
title: "Website Design Craft and Skills"
type: system-document
status: draft
version: v1.1
last_updated: 2026-12-10
owner: "Anand Ganesan (Founder & MD)"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [designpod, ctopod, cmopod]
related:
  - "[[website-narrative-strategy-v0.1]]"
  - "[[quintuple-brand-identity-start-v0.1]]"
  - "[[website-archetype-and-component-specs-v1.0]]"
  - "[[website-copy-standard-hv1-conformance-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/04_Design/website-design-craft-and-skills-v1.0.md"
tags: [website, design, skills, craft, anti-slop, motion, draft]
---

# Website Design Craft and Skills

**Status: draft for Founder review.** The skill shortlist below was Founder-approved on 2026-12-10 ("all approved"); this document records the adoption decision, the source and role of each skill, and the craft requirements that bind them to the website design layer. It authorises no build or deployment. Installed skill files live workspace-local in `.agents/skills/` (git-ignored working copies, not vault content) with `.claude/skills/` symlinks.

## 1. Why these skills

The rebuild is immersive and interactive, not a static brochure (Founder direction, 2026-12-10). Immersion under a tight launch window is exactly the condition that produces generic AI output. These skills are the counter-force: they are the design and writing gates the design and content layers must pass. They supplement — never override — the approved brand identity (palette, Option E typography, QUINT presence, persona charter boundaries) and the claim register.

**Precedence rule:** approved brand identity and claim register > skill guidance. A skill theme, palette or voice that conflicts with the approved identity is not applied (most relevant to hallmark's theme catalog — see §2).

## 2. Adopted skills (7)

| Skill | Source | Stars | Role in this programme | When to apply |
|---|---|---|---|---|
| **apple-design** | `emilkowalski/skills` (MIT) | 64.4k repo | **The motion law.** Fluid-interface principles translated to the web: springs (damping 1.0 default, ~0.8 for momentum gestures), interruptibility from presentation values, velocity handoff, 1:1 direct manipulation, materials/translucency, spatial consistency, rubber-banding, reduced-motion equivalents, optical typography (size-specific tracking/leading) | All interaction and animation design; motion review of every built page |
| **impeccable** | `pbakaus/impeccable` (MIT) | 125k | **Craft vocabulary and review.** Removes slop, improves what exists, creates what's new; `critique` scores against usability heuristics and ranks fixes; `audit` checks accessibility, performance, theming, responsive behaviour P0–P3 | Page authoring pass, then critique/audit before any review milestone |
| **hallmark** | `Nutlope/hallmark` (Together AI, MIT) | 69k | **Hard floor and tell-linting.** Floor gates never ship (contrast, focus, reduced motion, invented facts, broken phone layout); lints machine-made tells (eyebrow-above-every-heading, tracked-capital labels, one-coloured-word headlines, empty-frame pages, hero missing its screen); `/hallmark audit` and `/hallmark redesign` | Lint pass after each page build. **Its50-theme catalog is NOT used** — the approved palette and typography stand; only its gates and tell-linting apply |
| **unslop** | `heydamir/unslop` (MIT) | 29k | **Remediation of existing UI.** Finds slop (purple gradients, glows, emoji labels, shouty copy, uneven spacing), sets direction from the product, fixes screen-by-screen like a designer redline; works from a URL | Auditing carry-forward pages and the live site as the restyle baseline |
| **redesign** | `plugin87/ux-ui-agent-skills` (MIT) | 3.3k pack | **Audit-first redesign workflow.** Scan → Diagnose → Direct → Apply → Verify; preserves behaviour; enforces **single-theme consistency** (every page consumes one token theme — critical for an 18-page system) | Sequencing the restyle of carry-forward pages. Note: full gates need the UX/UI kit (`npx ux-ui-agent-skills@3.1.1 init`); without it, guidance-only mode — record that honestly in any report |
| **avoid-ai-writing** | `conorbronsdon/avoid-ai-writing` (MIT) | 6.6k | **Writing gate.** Audits and rewrites to remove AI writing patterns; four modes — rewrite, detect, edit-in-place (minimal targeted changes), **structure** (beat-order and thesis audit — directly applicable to Minto page pyramids) | Every narrative draft before Founder review; structure mode as the page-pyramid check |
| **unslop-seo** | `Illyism/seo-skills` (MIT) | 2.4k pack | **Answer-engine and fact grounding.** Answer in first 40 words, heading structure for citation, competitor-swap test, mechanism-over-adjective, `[NEEDS FACT]` markers for anything unverified | SEO/answer-engine pass on final copy; its fact-grounding rules align with D-SEO-01 (no claim without a register row) |

**Install commands (reproduction):**

```bash
npx skills add emilkowalski/skills --skill apple-design -y
npx skills add pbakaus/impeccable -y
npx skills add Nutlope/hallmark -y
npx skills add heydamir/unslop -y
npx skills add plugin87/ux-ui-agent-skills --skill redesign -y
npx skills add conorbronsdon/avoid-ai-writing -y
npx skills add Illyism/seo-skills --skill unslop-seo -y
```

Note: `alyn-cli` itself is unusable from the vault sandbox (its `alyn.dev` API is outside the permitted network hosts); all skills were sourced directly from their GitHub repositories via the open `skills` CLI.

## 3. Considered and cut

| Skill | Why cut |
|---|---|
| humanizer (`blader/humanizer`, ★79k) | Redundant with avoid-ai-writing; the latter's structure mode and edit-in-place discipline fit the pipeline better. Revisit if the writing gate underperforms |
| design-taste-frontend, taste-design, learn-taste | Taste cluster — impeccable *is* the design vocabulary and hallmark *is* the floor; taste-design also imports other brands' design systems, which conflicts with the approved identity |
| anti-ui-slop | Covered by unslop |
| ai-writing-detox, write, qa-report-humanizer | Redundant or too thin to justify a gate |
| alyn-cli as a mechanism | Network-blocked from this environment; GitHub-sourced equivalents adopted instead |

## 4. Craft requirements for the design layer (condensed constitution)

The Founder supplied a detailed craft reference on 2026-12-10 (typography and layout, spring physics and FLIP, colour and depth, cognitive laws, three tiers of AI-slop tells, micro-interaction state craft, browser performance, Apple's eight design principles). Its binding requirements for this programme, condensed:

1. **Type:** leading tight on display (1.1–1.2), loose on body (1.5–1.65); size-specific tracking (negative on large display, ~0 body); `text-wrap: balance`/`pretty`; optical sizing on; tabular numerals for ₹ prices and tables; measure 45–75ch; hierarchy from weight + size + leading together.
2. **Motion:** springs over fixed curves (default damping 1.0, response 0.3–0.4; bounce only for momentum gestures); animate from presentation values; interruptible; compositor-only properties (`transform`, `opacity`); honour `prefers-reduced-motion`, `prefers-reduced-transparency`, `prefers-contrast`; no gratuitous typewriter/scramble on headlines; no `whileInView` on everything.
3. **Colour/depth:** semantic surface tokens (base/raised/overlay), not raw hex; consistent directional light for shadows; tint neutrals toward brand hue; APCA-aware contrast checking alongside WCAG pairs; no ambient purple/cyan mesh glows; no pure `#000`/`#fff`.
4. **Anti-slop floor (prohibitions):** bento-grid addiction, icon-soup bullets, fake dashboards/sparklines, glassmorphism over busy backgrounds, 3-tier pricing cliché with "Most Popular" pill, emoji bullets, fake avatar stacks, gradient-text keywords, identical card-grid rhythm, over-rounded nesting, fake ⌘K badges, card-inception nesting, vanity-metric mockups, uniform section rhythm, invented facts (hallmark Floor).
5. **Cognitive laws in layout:** Fitts (primary CTA large, near its trigger), Hick (nav ≤5–7), Jakob (conventions), Miller (chunk numbers), Doherty (<400ms feedback), Postel (lenient input), serial position (key actions first/last).
6. **Performance:** content-visibility for off-screen sections; View Transitions where native; frame budget ~16.6ms; no layout thrashing; skeleton thresholds (nothing <200ms, skeleton for layout-heavy, progress >3s).
7. **Apple's eight principles** as the named reasoning frame: purpose, agency, responsibility, familiarity, flexibility, simplicity (not minimalism), craft, delight.

Full elaboration of this constitution becomes the design-system requirements document at design-layer kickoff, alongside the approved palette trial selection.

## 5. Palette trials (D-W8 execution, started 2026-12-10)

Four same-composition website hero studies generated for Founder selection, one per candidate palette, saved in `04_Design/Concepts/`:

| File | Palette | Page polarity |
|---|---|---|
| `palette-trial-01-dusky-rose.png` | Dusky Rose `#EAB4AB` / Oxblood `#3F1114` / Leaf Green `#415512` | Light (deep applied) |
| `palette-trial-02-night-moon-blue.png` | Night Black `#010A12` / Moon White `#F1F7FB` / Bioluminescent Blue `#1AACEA` (Founder wrote seven digits; `#1AACEA` used pending confirmation) | Dark (bright applied) |
| `palette-trial-03-green-cream-vermilion.png` | Cutting-mat green `#243518` / Cream `#F6E4CD` / Vermilion `#EB4418` | Light (deep applied) |
| `palette-trial-04-plum-rice-matcha.png` | Deep plum `#3D1219` / Rice white `#F7E9D7` / Matcha green `#95CA41` | Light (deep applied) |

AI-generated comparison studies, not palette specifications — the hex values above are the references. Selection gates the shared asset pipeline (personas, QUINT element, hero art) for **both** the website and Academy; the approved persona study (`academy-persona-home-study.png`) currently renders in palette 3 and would be re-rendered if another wins.

## 6. Open items

| ID | Item | Owner |
|---|---|---|
| K-1 | Founder picks one palette from the four trials — **RESOLVED 2026-12-10: Trial 4 (deep plum `#3D1219` / rice white `#F7E9D7` / matcha green `#95CA41`); strategy D-W16; plum-matcha logo study = interim mark tint** | Founder |
| K-2 | Bioluminescent blue hex confirmation (`#1AACEA` vs `#1AAACEA`) — **MOOT: Trial 2 not selected (D-W16)** | Founder |
| K-3 | Full craft-constitution document at design kickoff (§4 elaboration) | Design layer |
| K-4 | redesign skill: install full UX/UI kit for gate mode, or accept guidance-only with honest labelling | Design layer (technical call) |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-10 | Initial issue. Records the Founder-approved seven-skill shortlist with sources and roles, cut list and rationale, the condensed craft constitution, the four palette trial files with hex references, precedence rule (brand identity and claim register over skill guidance) and open items K-1…K-4. |
| v1.1 | 2026-12-10 | Closes K-1 (palette = Trial 4 plum/rice/matcha, strategy D-W16 — plum-matcha logo study is the interim mark tint; logo per-band colours derive from this palette in the parametric build) and K-2 (moot — Trial 2 not selected). K-3 (craft constitution elaboration) and K-4 (redesign kit mode) remain open at design kickoff. |
