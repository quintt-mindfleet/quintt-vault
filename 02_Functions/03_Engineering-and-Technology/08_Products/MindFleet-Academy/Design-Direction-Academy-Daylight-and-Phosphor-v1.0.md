---
title: "Design Direction — Academy Daylight & Phosphor"
type: decision-record
doc_kind: design-direction
status: active
version: v1.0
date: 2026-11-05
owner: Founder
decision_maker: "Founder (AG)"
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/Design-Direction-Academy-Daylight-and-Phosphor-v1.0.md"
tags: [design, frontend, tokens, palette, direction]
related:
  - "[[Design-System]]"
  - "[[AUDIT-FE-002-ui-inventory-and-design-readiness-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[BUILD-PLATFORM-027-closing-the-platform-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


# Design Direction — Academy Daylight & Phosphor

> **Four rulings taken 5 November 2026, recorded here because they are dated delivery decisions and therefore sit in this function rather than in `05_Design/Design-System.md`.** **That document remains authoritative for what the product is; this one is authoritative for what we build next, and the divergence is recorded explicitly rather than by editing a frozen decision.**

---

## 1. The four rulings

| # | Ruling |
|---|---|
| **1** | **Two themes, one geometry.** **Daylight ships first; Phosphor is a second release, not a second design.** |
| **2** | **The authenticated application only.** **Marketing surfaces are out of scope — `www.quintt.co.in` is the official site and the platform does not carry a marketing funnel.** |
| **3** | **Gold is demoted to credentials and used minimally. Violet and green carry action.** |
| **4** | **Typographic recommendation accepted: Bricolage Grotesque for display, Hanken Grotesk for UI, IBM Plex Mono retained for governed facts.** |

**Ruling 2 is the largest simplification in this document and it should not be undersold.** **Every device that exists to sell — the hero, the gradient orbs, the floating product mockup, the testimonial wall — has no job inside an authenticated product.** **Removing that scope removes most of the temptation to decorate, and decoration is what the current screens are reaching for without a rule.**

---

## 2. Colour: the role reassignment

**`Design-System.md` §2 assigns one job per colour, and the job Topaz holds is *"primary CTA, interactive emphasis, primary actions. Anything actionable."*** **That is the defect stated kindly: gold is not merely frequent, it is contractually the colour of every action, so it can never mean anything.** **The reassignment moves action off gold and gives gold the one job that carries meaning in a governed-learning product.**

### 2.1 — The roles

| Role | Colour | Token | Contrast on white | Used for |
|---|---|---|---|---|
| **Action — primary** | **`#862fe7`** | `--action` | **5.91:1** ✓ AA | **filled buttons with white text, active nav, selected states** |
| **Action — primary, pressed** | **`#5f259e`** | `--action-deep` | **9.44:1** ✓ | **hover/pressed fills, emphasis text on white** |
| **Advance** | **`#7fee64`** | `--advance` | **1.47:1** ✗ | **fills only, always with dark ink at 11.5:1. Progress fills, completion ticks, the one forward-moving action per screen** |
| **Credential** | **`#e6a520`** | `--credential` | **2.15:1** ✗ as text | **fills with dark ink at 7.84:1. Certificates, verified marks, tier gates. Nothing else** |
| **Ink** | `#111827` | `--ink` | 16.1:1 ✓ | body and headings |
| **Muted** | `#6b7589` | `--ink-muted` | 4.6:1 ✓ AA | secondary text |
| **Line** | `#d8e0ea` | `--line` | — | hairlines and dividers |

### 2.2 — Why green is not a secondary button colour

**`#7fee64` on white is 1.47:1.** **It cannot carry white text, and it cannot be text.** **Any rule that makes it a "secondary action" as a filled violet-shaped button either puts white on lime (illegible) or puts lime on white as a label (worse).**

**So green gets a narrower, stronger job: it is the colour of *moving forward* — never of *choosing an option*.** **A button labelled "Continue" on the active course card is green-filled with dark ink.** **A button labelled "Save", "Enrol", "Submit", "Enquire" is violet.** **One green fill per screen at most.**

**This is a better rule than "secondary action", because it is checkable.** **Two green fills on a screen is a defect; a green fill on a save button is a defect.**

### 2.3 — Why gold survives, and survives better

**Gold currently carries the entire brand and therefore means nothing.** **Given only credentials, it becomes the rarest and most meaningful colour in the product.**

**A learner scrolling `/programmes` sees violet.** **A learner who passes a viva sees gold.** **That is a system with a story, and it costs nothing to build.**

**Hard rule:** **if a gold element is not a credential, a verified mark, or a tier gate, it is a defect.** **The logo may keep gold — a wordmark is not an action.**

### 2.4 — What this contradicts in `Design-System.md`

| DS-001 §2 says | This document | Why |
|---|---|---|
| **Topaz = primary CTA, anything actionable** | **gold = credential only; violet = action** | **a colour that means every action means nothing** |
| **Amethyst (`#7A3F91`) = Tutor identity only** | **violet (`#862fe7`) = action** | **the Tutor keeps a distinct, deeper tint so the product and its agent are not the same purple** |
| **Verdant (`#2E6B46` / `#5DA87A`) = success** | **`#7fee64` = advance** | **the reference lime is chosen for fills with dark ink, which the darker verdant never needed** |

**The Tutor's own voice must still read as *not the product*.** **Resolution: the Tutor keeps `--tutor: #5f259e` at low tints and the mono-face microline; action fills use `#862fe7`.** **Same family, different value — which is how a brand and its agent stay distinguishable without a second colour.**

---

## 3. Typography

| Face | Role | Why |
|---|---|---|
| **Bricolage Grotesque** | display, page headings, card titles | **free, Google Fonts, geometric with character.** **Goga (Modal's face) is paid; this is the substitute the reference itself names** |
| **Hanken Grotesk** | all UI and body | **already loaded, warmer than Inter** |
| **IBM Plex Mono** | governed facts: citation chips, credential IDs, audit lines, the `grounded · cited · audited` microline | **retained because "mono = this is a precise, accountable fact" is a governance decision, not a style one** |

**Inter is deliberately rejected.** **It is the default of default SaaS; the point of this work is not to resemble everything else.** **Two families plus the mono, no more.**

---

## 4. Geometry — the actual defect

**`AUDIT-FE-002` measured `173` arbitrary-value utilities and `12` of `31` tokens ever read.** **The palette is disciplined; the *numbers* are not.** **Each screen invents its own pixel widths because there is no width or layout vocabulary to reach for.**

**So the geometry work is not a restyle, it is a vocabulary:**

| Scale | Rule |
|---|---|
| **Spacing** | **one 4px base, a named ladder (`--s-1` … `--s-16`), and no raw `px` in a component** |
| **Width** | **named content widths — `--w-prose` (~68ch), `--w-content` (~1120px), `--w-wide` (~1280px)** — replacing every `[1440px]`, `[920px]`, `[560px]` |
| **Radius** | **three values only: `--r-sm` 8px, `--r-md` 12px, `--r-lg` 16px, plus `--r-pill` for chips and avatars** |
| **Depth** | **hairline borders and surface steps on cards; the one shadow for genuinely floating elements. Supahub's deep card shadows are for marketing surfaces, which ruling 2 has removed from scope** |
| **Type** | **a fixed scale with tight negative tracking on display; no per-screen sizes** |

**Acceptance for the geometry work is mechanical, not visual:** **the arbitrary-value count goes to zero, and the number of distinct `var()` references read in components rises from 12 to the size of the declared vocabulary.**

---

## 5. Order of work

| # | Step | Why it is in this position |
|---|---|---|
| **1** | **Shell geometry — the horizontal overflow** | **a restyle judged inside a broken frame judges the wrong thing** |
| **2** | **Token layer — one vocabulary, both palettes** | **nothing is rewritten yet; the receiving file already exists (`tokens.css`, Tailwind v3 config)** |
| **3** | **Geometry sweep — replace the 173 arbitrary values** | **mechanical, reviewable, and the largest visual improvement available** |
| **4** | **Restyle screen by screen, `/programmes` first** | **three cards, a price, two states, and the place this arc began** |
| **5** | **Phosphor (dark)** | **a palette translation over fixed geometry, in its own release** |

**Steps 1 and 2 are the only ones that must precede everything else.** **Steps 3 and 4 can interleave per screen if that proves faster.**

---

## 6. What this document does not decide

- **No component redesign.** **Layout, cards, empty states and micro-copy are decided per screen, in order, at step 4.**
- **No motion specification beyond "one orchestrated load per surface", which `Design-System.md` §4 already sets.**
- **No dashboard restructuring.** **This is a visual language change, not an information-architecture change; if a screen genuinely needs restructuring, that is a separate decision and should be named as one rather than folded into a restyle.**
- **No marketing scope, per ruling 2.**

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-05 | Initial direction. Four rulings: two themes over one geometry with Daylight first; authenticated app only, marketing surfaces excluded because `www.quintt.co.in` is the official site; **gold demoted to credentials while violet and green carry action, with the contrast arithmetic that forces green into a "moving forward" role rather than a secondary button**; and Bricolage Grotesque over paid Goga with Hanken Grotesk and IBM Plex Mono retained. Records the divergence from `Design-System.md` §2 and the Tutor/action distinction that keeps the product and its agent from reading as the same purple. | masterpod (Strategy & Capital) |
