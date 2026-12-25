---
title: "Visual Identity and Art Direction"
type: framework
status: living
version: v0.1
last_updated: 2026-11-07
review_cycle: 365d
review_owner: designpod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [product-release]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [designpod, cmopod, ctopod]
related:
  - "[[corporate-brand-strategy-v0.1]]"
  - "[[website-archetype-and-component-specs-v1.0]]"
  - "[[website-decision-register-v1.0]]"
  - "[[website-site-architecture-and-page-specs-v1.1]]"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/01_Brand/visual-identity-and-art-direction-v0.1.md"
tags: [visual-identity, art-direction, design-system, tokens, motion]
---

# Visual Identity and Art Direction

Version v0.1 · 7 November 2026 · **Awaiting Founder ratification of the rendered direction**
Scope: register, references, palette, typography, grid, motif, motion, prohibitions

This document settles **O-03**. It does not invent a system; it selects one already in the vault and states how three external references modify it.

---

## 1. The ruling

> **S-67 `--gov-` white is the base register. `--inverse` supplies punctuation. `Brand-Color-System-v2.0` (dark) is superseded.**

Rationale:

- S-67 is the only candidate with a locked canonical source, a written token set and verified contrast.
- It carries the identity ruling *"trust infrastructure sharing Superhuman's craft discipline"* and explicitly rejected "consumer flash".
- Its canvas is proper white `#FFFFFF`; S-67 already rejected warm-cream, which is also why the Superhuman parchment reference is rejected (§3).
- The dark register (`Brand-Color-System-v2.0`) is superseded — a full-black site inverts the proposition. We sell systems you can audit; the site should read as documented, not as a void.

---

## 2. Tokens — authoritative

| Token | Value | Use |
|---|---|---|
| `--canvas` | `#FFFFFF` | Page background |
| `--panel` | `#F5F5F4` | Panel fills only — never a section background |
| `--ink` | `#292827` | Primary text |
| `--ink-muted` | `#6B6A67` | Dek, secondary copy, eyebrows |
| `--hairline` | `#E7E5E4` | Borders, dividers, table rules |
| `--accent` | `#0F5F54` | Governed teal — one accent, no second |
| `--inverse` | `#13182A` | Dark bands |
| `--on-inverse` | `#FFFFFF` | Text on inverse |

**Single accent.** No violet, no lime, no amber, no maroon, no second chromatic value anywhere in the system.

Contrast: every pair above meets WCAG 2.2 AA at its intended size (M1-05 requires a recorded verification table, not an assertion).

---

## 3. How the four references are used

Four style references were reviewed (Superhuman, Dala, Modal, Supahub). None is adopted wholesale; each contributes one thing and is forbidden the rest.

| Reference | Contributes | Forbidden |
|---|---|---|
| **Superhuman** | The skeleton — band rhythm, type discipline, floating cards, sticky blurred header, no shadows | Parchment canvas `#f2f0eb`, maroon/violet/lilac palette, Super Sans VF (proprietary), weight-460 licence, editorial photography |
| **Modal** | The inverse band as a *technical* surface, hairline-bordered panels, mono readouts | Lime `#7fee64`, green-tinted whites, the emissive 3D cube, traffic-light window chrome |
| **Dala** | Display scale only — oversized type, weight 400, aggressive negative tracking | Pure black canvas, the particle field, violet/amber, borderless void layout |
| **Supahub** | Nothing on the marketing site | Gradient orbs, star ratings, avatar stacks, testimonial walls, lavender/mint washes, a second and third accent |

**Supahub is scoped to the Academy product UI** (`03_Verticals/02_Academy/Archive/Legacy-Reference/05_Design/`), where dense interface work legitimately borrows from SaaS conventions. It does not inform `www.quintt.co.in`.

**Why Dala's particle brain is rejected outright:** it is both a banned device (E1-06, no decorative AI imagery) and the most imitated visual in AI. Our hero claim is the opposite of a thinking cloud — it is a boundary that holds. Imitating the crowd would contradict the product.

---

## 4. Typography

| Role | Family | Weights | Notes |
|---|---|---|---|
| Display and body | **Hanken Grotesk** | 300, 400, 500 | Weight 300 at display sizes gives the oversized-type effect without a second face |
| Evidence | **IBM Plex Mono** | 400, 500 | Mono is a register, not a decoration — see §6 |

**Two families, three weights** — satisfies E1-03 (≤ 2 families, ≤ 4 weights). Both self-hosted, `font-display: swap`, subset to latin, preloaded.

Scale (desktop / mobile):

| Step | Size | Line-height | Tracking |
|---|---|---|---|
| display-1 | 72 / 40 | 1.05 | −0.03em |
| display-2 | 48 / 32 | 1.10 | −0.025em |
| h3 | 32 / 26 | 1.15 | −0.02em |
| h4 | 22 / 20 | 1.30 | −0.01em |
| body-lg | 19 / 18 | 1.60 | 0 |
| body | 17 / 16 | 1.65 | 0 |
| small | 15 / 14 | 1.50 | 0 |
| mono-label | 12 | 1.40 | +0.06em, uppercase |
| mono-value | 14 | 1.40 | 0 |

Measure: 62ch for prose, 55ch for deks.

---

## 5. Grid, spacing, shape

| | |
|---|---|
| Grid | 12 columns, 24px gutter, 1200px max content, 80px desktop margins |
| Spacing scale | 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128 |
| Section spacing | 96px between blocks; 128px around inverse bands |
| Radii | **2px** panels · **3px** buttons · **0** tables |
| Shadows | **None, anywhere.** Depth comes from surface value and hairlines |

The near-square radii are a deliberate departure from all four references (which use 8–24px). Sharp edges read as engineered; soft ones read as consumer SaaS. **This is the single largest aesthetic risk in the direction and requires a rendered comparison before it is locked.**

---

## 6. The motif — three devices, all semantic

The system needs a signature that is not atmosphere. Three, each derived from the product:

**1. The boundary.** A 1px rule that stops. Section rules, panel edges and the refusal visual are one idea: a line that holds. Costs nothing in performance, cannot be mistaken for a stock aesthetic.

**2. Mono as the evidence register.** Anything asserted as *fact* renders in mono — the refusal message, a policy fragment, a price, a test count, an effective date. Headlines and prose stay in the sans.

> Rule: **mono never appears in a headline.** It marks a checkable value, or it does not appear.

This is the mechanism that replaces social proof. Every competitor puts claims in the same voice as marketing; we visually separate what can be checked from what is being argued.

**3. The governed grid.** A real 12-column grid, visibly respected. No decorative overlay — the discipline of everything aligning to it, with hairlines occasionally revealing the structure on scroll.

---

## 7. Motion

Motion is reveal-only. There is no ambient animation, no autoplay, no scroll-linked transformation of content.

| Band | Motion | Duration |
|---|---|---|
| Hero | Type mask-reveal, once · eyebrow rule draws | 400ms / 200ms |
| Evidence rail | Cells fade, staggered | 60ms stagger |
| Body blocks | opacity + 8px translate, once | 300ms |
| Spec tables | Row hairlines draw left-to-right, once | 40ms stagger |
| Refusal module | The line stops — scroll-triggered, plays once | 1.2s |
| CTA band | **None** | — |

Implementation: `IntersectionObserver` only. Estimated added JS: **≈ 6 KB**.

`prefers-reduced-motion: reduce` collapses every item to a static end state — nothing is hidden behind motion.

### Banned devices

Particle fields · gradient orbs · 3D tilt cards · autoplay video · logo marquees · custom cursors · scroll-hijacking · scroll-progress indicators · count-up numbers · parallax · decorative AI imagery · Lottie · three.js · GSAP.

Any of these arriving in a build is a rejection, not a discussion.

---

## 8. Imagery

**No photography.** No stock, no commissioned shoot at v1. Rationale: generic corporate photography lowers credibility on an institutional site, and an infrastructure company can look expensive with none — Modal is the proof.

Imagery is therefore:

1. **Product surfaces** — real screenshots of the live platform, in bordered frames, with mono captions. Specification: [[website-media-asset-spec-v1.0]].
2. **The refusal module** — the one drawn element, inline SVG.
3. **Nothing else.**

Rule: if a proof block has no real capture, the block is removed and the spec panel expands. **A placeholder frame is never shipped.**

---

## 9. Inheritance

| Surface | Register |
|---|---|
| Marketing site (`www.quintt.co.in`) | **This document** |
| Academy product (`learn.quintt.co.in`) | **Governed by [[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]** (Founder, 5 Nov 2026). Two themes, Daylight first; violet action `#862fe7`, lime advance `#7fee64`, gold credential; Bricolage Grotesque display, Hanken Grotesk UI, IBM Plex Mono for governed facts |
| Legal pages | This document, minimum expression |

**The palette divergence is deliberate and recorded.** The product runs violet/lime/gold because it is an application where work happens; the site runs a single governed teal because it is where an institution decides whether to trust us. What the two surfaces **must** share is Hanken Grotesk, IBM Plex Mono as the evidence register, and the hairline geometry.

**The risk, stated plainly:** a visitor crossing from the site to the platform sees a different palette. That is acceptable while the site sells and the product is trialled behind a login. It stops being acceptable when a marketing CTA lands a visitor directly inside the application. Revisit at that point — decision D-VIS-04.

---

## 10. Ratification

| Item | State |
|---|---|
| Base register (O-03) | **Settled** — S-67 white; `Brand-Color-System-v2.0` superseded |
| Palette, type, grid | **Settled** |
| Radii (2 / 3 / 0) | **Settled 7 Nov 2026** — near-square is the engineered register; 8px+ rejected as reversion to consumer SaaS |
| Mono as evidence register | **Settled 7 Nov 2026** — corroborated: the Academy product direction already retains IBM Plex Mono "for governed facts" |
| No photography | **Settled 7 Nov 2026** |
| Motion budget | **Settled** (within E1-06) — reveal only, ~6KB |

Nothing in this document is open. Amendments go to a new version.

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review.
