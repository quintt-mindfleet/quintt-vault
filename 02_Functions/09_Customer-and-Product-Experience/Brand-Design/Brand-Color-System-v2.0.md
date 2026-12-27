---
title: Quintuple Technology & MindFleet — Brand Color System v2.0 (Canonical)
type: brand-design
status: locked
version: v2.0
canon_version: v2.0
last_updated: 2026-05-21
migrated_from: https://www.notion.so/32876485bdd681b7ad9dec84773247a4
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - designpod
  - cmopod
related:
  - "[[Customer-and-Product-Experience-Blueprint-v2.0]]"
  - "[[business-sales-and-gtm-blueprint-v2.0]]"
  - "[[Quintuple-Narrative-Hierarchy-v0.1]]"
vault_path: 02_Functions/09_Customer-and-Product-Experience/Brand-Design/Brand-Color-System-v2.0.md
tags: [brand-design, color-system, canonical, migrated-from-notion, review-pending]
---

> **Boundary — 26 December 2026.** Three documents touch the brand and each owns one thing: **09 designs it** (this document, the visual system), **08 owns it** (`06_Intellectual-Property/ip-doctrine-v1.0`, trademark and licence), and **canon defines what the names mean** (`03_Verticals/02_Academy/01_Vision-and-Scope/.../quintuple-brand-hierarchy-and-product-relationships`). No document claims two of the three.
> [!note]
> Migrated from Notion (Canonical) to Quintuple-KB vault on 2026-05-21. This is the canonical Quintuple Technology & MindFleet brand color system. Status: **migrated-review-pending** — Anand Ganesan to verify completeness against current website implementation at www.quintt.co.in. This is the source for the Brand Visual Design System referenced in [[Customer-and-Product-Experience-Blueprint-v2.0]] §3B.D1.

## Document Metadata

- **Status:** Approved
- **Owner:** Anand Ganesan (AG)
- **Version:** 2.0
- **Date:** March 2026
- **Supersedes:** Brand Color System v1.0
- **Narrative Alignment:** [[Quintuple-Narrative-Hierarchy-v0.1]] (Canonical)

> [!warning]
> This is the single source of truth for all color decisions across every future asset — websites, product UI, pitch decks, investor materials, marketing content, social media, developer documentation, onboarding materials, and partner collateral. No color should appear in any MindFleet or Quintuple asset that is not derived from this document.

---

## The Brand Architecture This Document Serves

Per the MindFleet Narrative Stack v2.1, the canonical hierarchy is:

- **Quintuple Technology** → company
- **MindFleet** → flagship AI Operating System
- **Distributor OS** → first vertical operating environment
- **Tharai** → first executive persona, AI COO

The color system serves this hierarchy directly. Each palette maps to a layer of the architecture. Colors are not chosen for aesthetics alone — they carry narrative meaning aligned to what each layer represents.

---

## The Color Philosophy

MindFleet is a governance-first AI Operating System. It is not a dashboard, a chatbot, or a SaaS utility. Its visual identity must communicate:

- **Structure and depth** — the system has layers, like the architecture beneath it
- **Intelligence with discipline** — beauty that earns trust, not beauty that decorates
- **Operational presence** — the system is alive, watching, ready
- **Governed confidence** — every signal means something; nothing is decorative

The color system operates in two registers:

**Marketing Register** — Platinum Mist (light) as the 90% base. Used for all external materials: website, pitch decks, LinkedIn, investor communications.

**Product Register** — Deep Ops (dark) as the 90% base. Used for all in-product surfaces: MindFleet console, onboarding, command center, all operational screens.

Sub-palettes are shared across both registers. Their narrative meaning does not change — only the surface they appear on.

---

## The Six Brand Palettes

### 1. Platinum Mist — The Foundation

> **Narrative Role:** Stability · Structure · Enterprise-grade trust
> **Architecture Layer:** The foundation layer — the visible face of Quintuple Technology
> **Usage:** 90% of all marketing materials · Dark register equivalent is the Deep Ops layer system

Platinum Mist represents the 8-layer architecture of MindFleet itself. Visually, it communicates that MindFleet is structured, layered, and enterprise-credible. It is neutral enough to carry all other palettes, confident enough to stand alone.

**Light Register Swatches:**

| Token Name | Hex | Role |
|-----------|-----|------|
| Platinum 50 | `#F5F6F7` | Page backgrounds, hero sections |
| Platinum 200 | `#C1C4C8` | Dividers, subtle borders |
| Platinum 500 | `#7B7F85` | Secondary text, meta labels |
| Platinum 900 | `#2B2E33` | Primary text, strong headings |

**Dark Register — Deep Ops Layer System:**

| CSS Token | Hex | Role | Narrative |
|-----------|-----|------|-----------|
| `--layer-void` | `#080A0D` | App canvas | Appears infinite — the space intelligence operates within |
| `--layer-surface` | `#0F1318` | Primary panels | The primary operational surface |
| `--layer-elevated` | `#161C24` | Cards, modals, active states | Elevated above the surface — decisions and intelligence |
| `--layer-highlight` | `#1E2730` | Hover, selected rows | Interaction layer — where the user acts |

**Border Tokens (light-based, never color-based):**

| CSS Token | Value | Usage |
|-----------|-------|-------|
| `--border-subtle` | `rgba(255,255,255,0.06)` | Default panel edges, resting state |
| `--border-default` | `rgba(255,255,255,0.10)` | Standard component borders |
| `--border-strong` | `rgba(255,255,255,0.18)` | Emphasized, active, or focused edges |

**Where to use Platinum Mist:**

- Every pitch deck, investor update, and conference material
- MindFleet website homepage and all landing pages
- LinkedIn company page and all social profiles
- Email signatures and all external communications
- Product UI dark layer system (inverted register)

**What it must never do:**

- Appear colored or warmed up in external materials
- Be mixed with sub-palettes without a semantic reason

---

### 2. Royal Amethyst — The Intelligence Signature

> **Narrative Role:** Innovation · Vision · AI presence · The system thinking
> **Architecture Layer:** The Intelligence Layer of MindFleet — reasoning, prediction, explanation
> **Usage:** 3–5% of marketing materials · Primary atmospheric accent in product UI

Royal Amethyst is the color of MindFleet's intelligence. When users see Amethyst in the product, they are seeing the system working — thinking, computing, reasoning. It is the aurora that appears when a dispatch plan is being generated. It is the glow of the ARIA orb during onboarding. It is the gradient in the MindFleet wordmark.

Amethyst must be earned. It appears when the system is doing something meaningful.

**Swatches:**

| Token Name | Hex | Role |
|-----------|-----|------|
| Amethyst 50 | `#EDE8F8` | Tint backgrounds, subtle fills |
| Amethyst 200 | `#C59DD9` | Light accent, tint overlays |
| Amethyst 500 | `#9B6FC4` | Primary Amethyst signal |
| Amethyst 700 | `#7A3F91` | Strong accent, borders |
| Amethyst 900 | `#4A1F5C` | Deep dark variant |

**Aurora Tokens (product UI only):**

| CSS Token | Value | Trigger |
|-----------|-------|---------|
| `--aurora-violet` | `rgba(139,92,246,0.08)` | Command plan generation |
| `--aurora-indigo` | `rgba(99,102,241,0.10)` | ARIA orb, onboarding intelligence |
| `--aurora-blue` | `rgba(59,130,246,0.12)` | Background aurora bloom |
| `--aurora-teal` | `rgba(20,184,166,0.10)` | Simulation loading sweep |

**Brand Gradient — The MindFleet Signature:**

```css
--brand-gradient: linear-gradient(135deg, #3B82F6, #9B6FC4, #06B6D4)
/* Signal Blue → Royal Amethyst 500 → Teal */
```

Applied to: MindFleet wordmark · Dispatch confidence percentages · "Your network is ready" activation headline · ARIA orb gradient core

NEVER on: body text · backgrounds · decorative elements without semantic trigger

**Where to use Royal Amethyst:**

- Product aurora effects — aurora blooms, ARIA orb, brand gradient moments
- Pitch deck vision slides, founder story sections, roadmap
- Blog and thought leadership headers
- Founder philosophy content

**Narrative alignment:**

MindFleet's intelligence layer is described as the reasoning and intervention layer — it explains, predicts, prioritizes, and proposes. Amethyst is that layer made visible. It should feel like the system's consciousness.

---

### 3. Imperial Topaz — The Governance Mark

> **Narrative Role:** Governance · Auditability · Premium intelligence · Controlled autonomy
> **Architecture Layer:** The Governance Layer of MindFleet — approval pathways, audit trail, accountability
> **Usage:** 2–3% of materials · Governance moments in product UI

Imperial Topaz is the color of trust earned through accountability. In the MindFleet narrative, governance is the core trust mechanism — the reason businesses can rely on AI without fear. Topaz makes governance visible. When a dispatch confidence score appears in Topaz, it signals: this number was computed through a deterministic, auditable system.

Topaz is earned — never arbitrary. It appears only when the content is about governance, precision, or premium intelligence.

**Swatches:**

| Token Name | Hex | Role |
|-----------|-----|------|
| Topaz 50 | `#FFF8E8` | Tint backgrounds |
| Topaz 200 | `#FFD77A` | Light gold accent |
| Topaz 500 | `#E6A520` | Primary governance gold |
| Topaz 700 | `#B07A10` | Strong gold, borders |
| Topaz 900 | `#6B4A08` | Deep dark variant |

**Governance Tokens (product UI):**

| CSS Token | Value | Usage |
|-----------|-------|-------|
| `--topaz-primary` | `#E6A520` | Confidence scores, governance labels |
| `--topaz-surface` | `rgba(230,165,32,0.08)` | Governance card backgrounds |
| `--topaz-border` | `rgba(230,165,32,0.20)` | Governance card edges |
| `--signal-warning` | `#E6A520` | Warning states (same palette) |
| `--signal-warning-surface` | `rgba(230,165,32,0.08)` | Warning card fill |
| `--signal-warning-border` | `rgba(230,165,32,0.20)` | Warning card edge |

**Where to use Imperial Topaz:**

- Dispatch confidence percentages in product UI
- Operational journal timestamps and audit trail entries
- AGORA governance protocol materials and slides
- Premium tier pricing pages
- Case studies featuring compliance and audit wins
- Warning signal states in the console

**Narrative alignment:**

The Governance Layer of MindFleet ensures every proposal, approval, override, and rollback remains visible. Topaz is that layer's color. Gold historically communicates wisdom and precision. In MindFleet, it communicates governed intelligence.

---

### 4. Verdant Luxe — The Trust Layer

> **Narrative Role:** Security · Stability · Successful execution · Trust
> **Architecture Layer:** The Execution Layer of MindFleet — deterministic, reliable, completing
> **Usage:** ~2% of materials · Success and completion states in product UI

Verdant Luxe is the color of things completing correctly. In the MindFleet execution model — Draft → Approve → Execute → Monitor → Audit — Verdant marks the Execute and Monitor states. A dispatch approved. A delivery completed. A system activated. These are Verdant moments.

**Swatches:**

| Token Name | Hex | Role |
|-----------|-----|------|
| Verdant 50 | `#EAF5EE` | Success tint backgrounds |
| Verdant 200 | `#8DD4A4` | Light success accent |
| Verdant 500 | `#5DA87A` | Primary success signal |
| Verdant 700 | `#2E6B46` | Strong green, borders |
| Verdant 900 | `#164028` | Deep dark variant |

**Success Tokens (product UI):**

| CSS Token | Value | Usage |
|-----------|-------|-------|
| `--signal-success` | `#5DA87A` | APPROVED badges, completed rows |
| `--signal-success-surface` | `rgba(93,168,122,0.08)` | Completed card backgrounds |
| `--signal-success-border` | `rgba(93,168,122,0.20)` | Completed card edges |

**Where to use Verdant Luxe:**

- APPROVED status badges, completed dispatch rows
- Activation success pulse in onboarding
- Security and privacy feature pages
- Enterprise trust and compliance materials
- Capacity Risk: LOW signal in delivery resources

**Narrative alignment:**

Tharai's promise is that operations complete with discipline — fewer leaks, less chaos, more reliable execution. Verdant is execution succeeded. It should feel like resolution, not just approval.

---

### 5. Pure Onyx — The Clarity Layer

> **Narrative Role:** Technical precision · Zero complexity · Developer truth
> **Architecture Layer:** The operational substrate — deterministic, structured, clear
> **Usage:** ~5% of materials · Deep layer tokens in product UI · Developer documentation

Pure Onyx is the color of structural clarity. In MindFleet, the deterministic execution systems are designed to have zero hidden complexity — every action is traceable, every state is auditable. Onyx represents that clarity. It is also, literally, the Deep Ops layer system in the product.

**Swatches:**

| Token Name | Hex | Role |
|-----------|-----|------|
| Onyx 50 | `#FAFAFA` | Pure white technical surfaces |
| Onyx 400 | `#9B9B9B` | Mid-gray technical text |
| Onyx 600 | `#4A4A4A` | Strong gray, code blocks |
| Onyx 800 | `#1A1A1A` | Near-black text |
| Onyx 950 | `#080808` | True black |

**Note:** The Deep Ops layer system (`--layer-void` through `--layer-highlight`) are derived from Pure Onyx. The "zero complexity, just clarity" energy of Onyx is exactly what the dark operational surface communicates.

**Where to use Pure Onyx:**

- Product UI dark layer system (the primary surface)
- Technical architecture diagrams
- API documentation and developer onboarding
- Code examples and terminal outputs

---

### 6. Crimson Royale — The Action Signal

> **Narrative Role:** Urgency · Risk · Critical actions · Decisive moments
> **Architecture Layer:** The alert layer — where human attention and intervention is required
> **Usage:** <1% of materials · Risk signals and CTAs only

Crimson Royale is the color of consequence. In MindFleet's governance model, risk signals exist to surface moments where human judgment is required before the system can proceed. Crimson demands attention without creating panic. It is the color of a CRITICAL inventory risk card. It is the color of a Cancel Dispatch button. It signals: a human must decide here.

Crimson is the most disciplined palette. It should appear rarely, and only when it means something.

**Swatches:**

| Token Name | Hex | Role |
|-----------|-----|------|
| Crimson 50 | `#FDEAEA` | Risk tint backgrounds |
| Crimson 200 | `#F09595` | Light risk accent |
| Crimson 500 | `#C74D4D` | Primary risk signal |
| Crimson 700 | `#8B1E1E` | Deep risk glow source |
| Crimson 900 | `#4A0D0D` | Dark risk variant |

**Risk Tokens (product UI):**

| CSS Token | Value | Usage |
|-----------|-------|-------|
| `--signal-risk` | `#C74D4D` | All risk and danger states |
| `--signal-risk-surface` | `rgba(199,77,77,0.08)` | HIGH risk card backgrounds |
| `--signal-risk-border` | `rgba(199,77,77,0.20)` | HIGH risk card edges |
| `--signal-risk-glow` | `rgba(139,30,30,0.15)` | Ambient glow — Crimson 700 |

**Where to use Crimson Royale:**

- HIGH severity signal cards in product UI
- Danger buttons (Cancel Dispatch, irreversible actions)
- Error states and system failure messages
- CTA buttons in marketing (Book Demo, Start Trial)
- NEVER as a background color in any surface

**Narrative alignment:**

MindFleet's governance model says every consequential action must be approval-gated. Crimson surfaces the moments where that gate exists. It is not panic — it is discipline.

---

## The Four Brand Rules

These rules govern every color decision across every future asset.

### Rule 1 — The base is always neutral

**Marketing:** Platinum Mist is always the starting surface. Sub-palettes are accents only.
**Product:** Deep Ops layers are always the starting surface. Signals and aurora are accents only.

- Homepage: Platinum Mist base + Amethyst 5% intelligence accent
- NOT Homepage: Amethyst background + Platinum Mist text

### Rule 2 — One sub-palette per context

Never mix multiple sub-palettes in a single material.

- Governance page: Platinum Mist + Topaz accents
- Vision slide: Platinum Mist + Amethyst accents
- NOT any single page: Platinum Mist + Amethyst + Topaz + Verdant simultaneously

### Rule 3 — Sub-palettes must be earned by narrative

Only use a sub-palette when it communicates something specific aligned to its narrative role.

- Confidence score in Topaz — governance, earned precision (Topaz = Governance Layer)
- Dispatch approved in Verdant — execution completed (Verdant = Execution Layer)
- ARIA orb in Amethyst — intelligence computing (Amethyst = Intelligence Layer)
- Risk card in Crimson — human intervention required (Crimson = Action Signal)
- NOT a random Topaz header on a blog post — no earned narrative meaning

### Rule 4 — External first impression = primary palette only

LinkedIn, ads, cold outreach, conference materials = Platinum Mist only.
Sub-palettes are for contextual depth, not first-touch brand recognition.

---

## Narrative-to-Palette Mapping

This table connects every color decision to the brand architecture from MindFleet Narrative Stack v2.1:

| Brand Layer | Palette | Hex | What It Communicates |
|-------------|---------|-----|----------------------|
| Quintuple Technology (company) | Platinum Mist light | `#F5F6F7` → `#2B2E33` | Enterprise credibility, institutional depth |
| MindFleet (platform) | Deep Ops dark + Amethyst | `#080A0D` → `#9B6FC4` | Governance-first OS with intelligence presence |
| Intelligence Layer | Royal Amethyst | `#9B6FC4` | The system thinking, reasoning, computing |
| Governance Layer | Imperial Topaz | `#E6A520` | Auditability, precision, earned trust |
| Execution Layer | Verdant Luxe | `#5DA87A` | Reliable completion, successful execution |
| Operational substrate | Pure Onyx | `#080A0D` | Technical clarity, zero complexity |
| Action / Intervention | Crimson Royale | `#C74D4D` | Human attention required, consequence |
| Tharai persona | Brand Gradient | `#3B82F6 → #9B6FC4 → #06B6D4` | AI COO intelligence made visible |

---

## Context-to-Palette Application Guide

| Asset / Context | Primary | Accent Palette | Narrative Reason |
|-----------------|---------|----------------|------------------|
| Website homepage | Platinum Mist | Amethyst (5%) | Intelligence signal on credible enterprise base |
| Investor pitch deck | Platinum Mist | Amethyst (vision slides), Topaz (governance slides) | Story arc: vision + control |
| LinkedIn / all social | Platinum Mist | None | Recognition requires one consistent look |
| Product UI (MindFleet) | Deep Ops dark | All sub-palettes in semantic roles | Full operational environment |
| Blog / thought leadership | Platinum Mist | Amethyst (headers) | Thought leadership communicates vision |
| Case studies | Platinum Mist | Topaz (governance wins), Verdant (trust/security) | Highlighting value and reliability |
| Developer docs / API | Platinum Mist + Onyx | None | Developers expect minimal friction |
| Security / compliance pages | Platinum Mist | Verdant | Green = safe, stable, trustworthy |
| AGORA governance materials | Platinum Mist | Topaz (dominant) | Gold = governance identity |
| Tharai product demos | Deep Ops | Amethyst + Topaz | Intelligence layer + governance layer |
| CTAs everywhere | Any base | Crimson Royale (<1%) | Action signal, decisive |
| Distributor outreach | Platinum Mist | Verdant (trust) | Stability and reliability for operational audience |

---

## MindFleet Product UI — Complete CSS Token Reference

All tokens derived from the six brand palettes. This is the exact implementation in `src/design-system/tokens/theme.css`.

### Surface Tokens — Platinum Mist Dark Register

```css
--layer-void:       #080A0D;   /* Pure Onyx / Platinum Mist dark register */
--layer-surface:    #0F1318;
--layer-elevated:   #161C24;
--layer-highlight:  #1E2730;
--border-subtle:    rgba(255,255,255,0.06);
--border-default:   rgba(255,255,255,0.10);
--border-strong:    rgba(255,255,255,0.18);
```

### Text Tokens

```css
--text-primary:     #E6E8EB;
--text-secondary:   #7C8794;
--text-muted:       #4A5260;
```

### Signal Tokens — Each From Its Named Brand Palette

```css
/* Verdant Luxe 500 */
--signal-success:          #5DA87A;
--signal-success-surface:  rgba(93,168,122,0.08);
--signal-success-border:   rgba(93,168,122,0.20);

/* Imperial Topaz 500 — dual role: governance + warning */
--signal-warning:          #E6A520;
--signal-warning-surface:  rgba(230,165,32,0.08);
--signal-warning-border:   rgba(230,165,32,0.20);
--topaz-primary:           #E6A520;
--topaz-surface:           rgba(230,165,32,0.08);
--topaz-border:            rgba(230,165,32,0.20);

/* Crimson Royale 500 */
--signal-risk:             #C74D4D;
--signal-risk-surface:     rgba(199,77,77,0.08);
--signal-risk-border:      rgba(199,77,77,0.20);
--signal-risk-glow:        rgba(139,30,30,0.15);  /* Crimson 700 */

/* Signal Blue — from brand gradient */
--signal-info:             #3B82F6;
--signal-info-surface:     rgba(59,130,246,0.08);
--signal-info-border:      rgba(59,130,246,0.20);

/* Neutral */
--signal-neutral:          #64748B;
```

### Aurora Tokens — Royal Amethyst

```css
--aurora-blue:    rgba(59,130,246,0.12);   /* Signal Blue */
--aurora-violet:  rgba(139,92,246,0.08);   /* Amethyst 500 variant */
--aurora-teal:    rgba(20,184,166,0.10);   /* Teal */
--aurora-indigo:  rgba(99,102,241,0.10);   /* Amethyst-adjacent */
```

### Brand Gradient

```css
--brand-gradient: linear-gradient(135deg, #3B82F6, #9B6FC4, #06B6D4);
/* Signal Blue → Royal Amethyst 500 → Teal */
/* Use: wordmark, confidence scores, hero headlines, Tharai/ARIA orb core */
```

### Motion Tokens

```css
--motion-fast:    80ms;
--motion-base:    180ms;
--motion-slow:    250ms;
--motion-aurora:  4000ms;
```

### Typography

```css
--font-family-primary: 'Inter', system-ui, sans-serif;
--font-family-data:    'JetBrains Mono', monospace;

/* Roles */
/* Title:        20px / 600 */
/* Section:      16px / 600 */
/* Table Header: 13px / 600 / uppercase / letter-spacing: 0.06em */
/* Body:         13px / 400 */
/* Meta:         12px / 400 */
/* Micro label:  11px / 400 / uppercase / letter-spacing: 0.08em */
```

---

## Plug-and-Play Theme Architecture

All tokens live in `src/design-system/themes/deep-ops.css`. The system is built so that a new theme — light mode using Platinum Mist, high-contrast, warm variant — can be added as a single CSS file with zero component changes.

**Theme contract:** Any CSS file implementing all required tokens is a valid theme.

**Current themes:** `deep-ops` (default, approved)

**Future themes (not yet built):** `light-ops` (Platinum Mist light register), `high-contrast`, `warm-ops`

Switching themes: `setTheme('theme-name')` via `useTheme()` hook. Zero component changes required.

---

## Narrative Non-Negotiables Applied to Color

Direct from MindFleet Narrative Stack v2.1, these non-negotiables govern every color decision:

1. **Quintuple is always the company layer** → Platinum Mist anchors all institutional materials
2. **MindFleet is always the platform layer** → Deep Ops dark + Amethyst aurora is the platform identity
3. **Distributor OS is always the vertical environment** → color system applies consistently within the product regardless of vertical
4. **Tharai is always the persona-facing wedge** → brand gradient is the Tharai/ARIA signature
5. **Never position as a chat wrapper** → aurora and signal colors communicate operational intelligence, not conversational UI
6. **Never let Distributor OS become the full story** → the dark theme is not just about dispatch; it is the MindFleet OS identity
7. **Always protect the governance moat** → Topaz always signals governance moments; never use Topaz casually
8. **Intelligence must always link to governed execution** → Amethyst aurora appears when something is computed, not as decoration

---

## Version History

| Version | Date | Author | Change |
|---------|------|--------|--------|
| 2.0 | 2026-09-16 | AG | BATCH 1.5 — review-pending note updated: "Anand Ganesan and Akram Khan to verify" → "Anand Ganesan to verify" (Akram is a fictional pre-governance name per D-2026-08-21/D-2026-08-28). Changelog-only; no version bump. |
| 1.0 | March 2026 | AG | Initial brand color system. Six palettes. Full token reference. |
| 2.0 | March 2026 | AG | Full narrative alignment per MindFleet Narrative Stack v2.1. Palette-to-architecture mapping added. Narrative non-negotiables applied. Plug-and-play theme architecture documented. Complete CSS token reference verified against live codebase audit. |
