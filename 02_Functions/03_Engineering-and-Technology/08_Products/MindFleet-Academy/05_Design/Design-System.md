---
title: "MindFleet Academy — Platform Design System"
doc_type: Design-System
id: DS-001
status: Living
version: v0.3
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG)"
agent_scope: internal-exclude
governs: "UI design language across all Academy platform surfaces (frontend)"
related:
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.
>
> **Known divergence — two missing tokens.** The five palette values `#F5F6F7`, `#2B2E33`, `#E6A520`, `#5DA87A`, `#C74D4D` and their darker steps are present. **`#9B6FC4` (Royal Amethyst 500, the brand primary) and `#3B82F6` (signal blue) are absent.** The palette is measured for WCAG in [[AI-Governance-Experience-v1.0]] v1.1 and the two values land as **frontend tokens**, tracked as **N-78** and **N-81** — this document is reference-only and is not edited to close the gap.

# MindFleet Academy — Platform Design System (v0.1)

Single source of truth for the platform's visual language. Every prototype duplicates the
token block for standalone shareability; **production should read tokens from one place**
(a shared stylesheet / CSS custom-properties file / Tailwind config), not from each surface.

This document is authoritative over any individual prototype file. If a prototype and this
doc disagree on a token, the doc wins.

---

## 1. Direction

**Premium-minimal — Linear/Apple calm. Governance made visible.**

The platform must not look like a chatbot or a generic LMS. It must look like *governed* AI:
calm, exact, spacious, restrained. Elegance comes from what is left out. The single design
job of every surface is to make governance-first behaviour (grounding, citation, audit,
abstention, consent) feel premium rather than bureaucratic.

One rule above all: **restraint.** Hairline borders, generous space,
one orchestrated load moment per surface. No gradients-for-decoration, no heavy shadows.
Restraint now means one job per color across five roles (Topaz/accent, Amethyst/tutor,
Verdant/success, Crimson/err), not one color total. No color may be used outside its
assigned role — this is the same discipline, extended.

---

## 2. Foundations — Colour

Platinum Mist neutral base with a five-role Quintuple brand palette. The four role hues are
load-bearing: Topaz = action, Amethyst = tutor, Verdant = success, Crimson = error. **No
colour may be used outside its assigned role.**

```css
--paper:#FFFCFC;         /* Onyx-light — page background */
--surface:#FFFFFF;       /* raised cards */
--surface-2:#F5F6F7;     /* Platinum-Mist-lightest — recessed surfaces */
--ink:#2B2E33;           /* Platinum-Mist-dark — primary text */
--ink-soft:#7B7F85;      /* Platinum-Mist-mid — secondary text */
--ink-faint:#C1C4C8;     /* Platinum-Mist-light — metadata, captions */
--line:#C1C4C8;          /* Platinum-Mist-light — hairline borders */
--line-soft:#E3E4E6;     /* derived, softer internal dividers */
--accent:#E6A520;        /* Topaz-deep — PRIMARY CTA */
--accent-tint:#FFD77A;   /* Topaz-light — hover/tint backgrounds, badge fills */
--accent-hover:#C48A15;  /* derived ~15% darker than accent — no hover stop in source doc, engineering may fine-tune within Topaz family */
--tutor:#7A3F91;         /* Amethyst-deep — Tutor identity */
--tutor-tint:#C59DD9;    /* Amethyst-light */
--success:#2E6B46;       /* Verdant-deep — mastery, verified, completed */
--success-tint:#5DA87A;  /* Verdant-light */
--err:#8B1E1E;           /* Crimson-deep — errors, destructive actions only */
--err-tint:#C74D4D;      /* Crimson-light — error backgrounds */
```

Semantic rules — one job per colour:
- **Topaz (accent)** = primary CTA, interactive emphasis, primary actions. Anything actionable.
- **Amethyst (tutor)** = Tutor identity — the Tutor's visual voice across surfaces.
- **Verdant (success)** = mastery, verified, completed, success states.
- **Crimson (err)** = errors and destructive actions only. Used sparingly.

---

## 3. Foundations — Typography

Two families. No system fonts, no Inter/Roboto/Arial.

```css
--sans:'Hanken Grotesk', -apple-system, sans-serif;   /* all UI + body */
--mono:'IBM Plex Mono', ui-monospace, monospace;      /* governance metadata, IDs, labels */
```

Loaded via Google Fonts:
`Hanken+Grotesk:wght@400;450;500;600;700` and `IBM+Plex+Mono:wght@400;500`.

**The mono is doing semantic work.** IBM Plex Mono marks everything *governed or technical*:
citation chips, the `grounded · cited · audited` microline, credential IDs, audit-log lines,
role names, timestamps, "why we ask" microcopy. Mono = "this is a precise, accountable fact."
Hanken Grotesk = everything a human reads as prose.

Fluid type scale (clamp — never fixed px for headings/body):

```css
--t-xs:clamp(.69rem, .66rem + .15vw, .74rem);   /* metadata, captions */
--t-sm:clamp(.8rem,  .77rem + .18vw, .86rem);   /* secondary text, labels */
--t-base:clamp(.94rem,.9rem + .22vw, 1.0rem);   /* body */
--t-lg:clamp(1.05rem,1rem + .3vw,  1.2rem);     /* card titles */
--t-xl:clamp(1.35rem,1.15rem + .8vw,1.7rem);    /* page headings */
--t-2xl:clamp(1.7rem,1.3rem + 1.4vw,2.3rem);    /* hero (dashboard greeting) */
```

Weights: 400/450 body, 500 labels, 600 headings & emphasis, 700 sparingly.
Global letter-spacing `-0.01em`; headings tighten to `-0.02em`/`-0.03em`.

---

## 4. Foundations — Space, Radius, Shadow, Motion

```css
--r-sm:8px; --r-md:12px; --r-lg:18px; --r-pill:100px;
--ease:cubic-bezier(.22,.61,.36,1);   /* the one easing curve — calm, decisive */
--shadow:0 1px 2px rgba(27,27,25,.04), 0 10px 30px -16px rgba(27,27,25,.12);
```

- **Radius:** pills for chips/buttons/toggles; `--r-lg` for cards; `--r-md` for inputs.
- **Shadow:** almost never. Cards use a 1px hairline border + at most a whisper shadow.
  The heavier `--shadow` is reserved for genuinely floating elements (composer, FAB,
  certificate, onboarding card).
- **Texture:** a near-invisible paper grain on the background only —
  `radial-gradient(rgba(27,27,25,.018) .5px, transparent .5px); background-size:7px 7px`.
- **Motion:** one orchestrated load per surface — staggered fade-up (`translateY(10px)` →
  none) with `animation-delay` steps of ~0.12s. Micro-interactions (hover lift `-1px`,
  toggle slide) use `--ease`. No scattered animation. The Tutor's "governing" pulse and the
  Governed-pill pulse are the only ambient motions.

---

## 5. Governance-first UI principles (the differentiators)

These are not styling — they are the brand expressed as interface. They are mandatory.

1. **Citations are always visible and traceable.** Every grounded answer shows a citation
   chip (`chapter_id · section_heading`) that expands to the `source_path`. Never a bare
   claim.
2. **Abstention is a styled feature, not an error.** Out-of-scope → calm block with 2px `--ink-soft` left border,
   plain reason, and an escalation path ("Ask a mentor"). Never red, never a failure state.
3. **The audit microline appears under generated answers** — `grounded · cited · audited ✓`
   in faint mono. The audit trail surfaced as a trust signal.
4. **Mono marks governed facts.** See §3.
5. **Data collection is consent-led, purpose-stated, minimized** (onboarding). Each field
   says why it's asked; consent is granular and revocable; 18+ only; no sensitive data.
   The product practices the governance it teaches.
6. **Infra observability hands off to Grafana** — the admin console shows three headline
   infra numbers then links out. System observability is never rebuilt in-app.
7. **Credential gates are visually distinct** (gold) from ordinary progression. The student
   sees from day one that the certificate is earned at capstone + viva, not by attendance.
8. **The credential is a verifiable, auditable record** — the certificate leads with its
   verification ID and a public verify link, not decorative seals.

---

## 6. Component patterns

Recurring, reusable components. Each carries a governance rule, not just a look.

| Component | Purpose / rule |
|---|---|
| **Governed pill** (header) | Mono, `--accent-tint` (Topaz-light), pulsing dot. Standing promise: grounded · cited · audited. |
| **Citation chip** | `▣ chapter_id · section_heading`, `--accent-tint` (Topaz-light), click-to-expand `source_path`. |
| **Governance microline** | Faint mono row under tutor answers; `--accent` (Topaz) dot markers. |
| **Abstention block** | `--surface-2`, 2px `--ink-soft` left border, plain reason + escalation CTA. |
| **Style-mode selector** | Six modes per SPEC-TU-001 §5; dropdown, five voice/level grouped (standard/simple/exam-prep/eli5/conversational) + quiz-me set apart (SPEC-FE-001 §7). Rendering-only. Assessor score scale retains segmented control. |
| **Card** | `--surface`, 1px `--line`, `--r-lg`, whisper shadow. The default container. |
| **KPI card** | Mono label, large `--t-num` number, up/down delta in `--success` (Verdant, positive) / `--err` (Crimson, negative). |
| **Funnel bar** | Horizontal track + `--accent` (Topaz) fill; label + count + %. Drop-off made visible. |
| **Path step** | Timeline with `done` (`--success` ✓) / `now` (`--accent` ring) / `locked` (faded) states. |
| **Credential-gate tag** | `--accent` (Topaz-deep) pill (`★ Credential gate`). Distinct from progression tags. |
| **Consent toggle** | Pill switch; paired with purpose text + revocability note. |
| **State-machine strip** | `account → onboarding → plan → payment → verified → active`; provider-agnostic. |
| **Tutor avatar** | `--tutor` (Amethyst) gradient `MF` tile. The Tutor's consistent identity across surfaces. |
| **Persistent Tutor FAB** | Always one tap away; carries `grounded · cited` even at rest. |
| **Primary / ghost button** | `--accent` (Topaz) pill / transparent hairline pill. One primary action per view. |

---

## 7. Responsive rules

**Mobile and desktop are equal priority.** (Student base spans phone and laptop.)

- Type scales fluidly via `clamp()` — never hard-coded heading px.
- Full-height surfaces use `100dvh` (survives mobile browser chrome).
- Multi-column layouts collapse to a single stack at the breakpoint; content-first order on
  mobile (e.g. lesson content before the Tutor rail).
- The Tutor rail becomes the FAB on mobile; segmented controls drop to their own row.
- Tap targets ≥ ~38px.
- Breakpoints in use: ~480 / 560 / 680 / 760 / 780 / 820 / 860 / 880px (per surface density).

---

## 8. Surface inventory (v0.1)

Eleven surfaces + a thin auth redirect. All share this system.

| # | Surface | Folder |
|---|---|---|
| 1 | Tutor chat | `Prototypes/tutor-chat/` |
| 2 | Student dashboard | `Prototypes/student-dashboard/` |
| 3 | Module / lesson view | `Prototypes/module-lesson/` |
| 4 | Capstone (AI-use disclosure) | `Prototypes/capstone-viva/` |
| 5 | Viva (student) | `Prototypes/capstone-viva/` |
| 6 | Certificate | `Prototypes/certificate/` |
| 7 | Assessor console | `Prototypes/assessor-console/` |
| 8 | Admin console | `Prototypes/admin-console/` |
| 9 | Onboarding | `Prototypes/enrollment/` |
| 10 | Pricing | `Prototypes/enrollment/` |
| 11 | Payment (UPI, provider-agnostic) | `Prototypes/enrollment/` |
| — | Auth / login | thin redirect to `/auth`; not prototyped by design |

---

## 9. Usage & extension

- **Start every new surface** from the `:root` token block + the header pattern + a card.
- **Each of the five roles (paper/ink neutrals, Topaz, Amethyst, Verdant, Crimson) has exactly one job — see §2.** Do not use a role color outside its assigned meaning, and do not introduce a sixth. Abstention uses `--ink-soft` (neutral), not a dedicated warning color — abstention is a feature, not an alarm state.
- **Fonts** load from Google Fonts CDN; keep the exact two families and weights.
- **For production:** extract this token block to a single shared source (CSS custom
  properties file, or Tailwind theme) and import it everywhere. The per-file duplication in
  prototypes exists only so each file is independently shareable.
- **When extending,** add components to §6 with their governance rule, and bump the version.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.3 | 2026-08-14 | Color system replaced per AP-S6 (2026-08-14): single-teal-accent superseded by 5-role Quintuple brand palette (Platinum Mist neutral base + Topaz/Amethyst/Verdant/Onyx/Crimson sub-palettes, Onyx dark dropped). Founder-ratified. Extends restraint principle to "one job per color" across 5 roles rather than 1. ; §6/§9 component-pattern and usage-rule language reconciled to the new token set (retired teal/gold/clay references removed). ; §5 residual clay reference closed. | ctopod (Engineering) |
| v0.2 | 2026-06-03 | §6 style-mode selector updated: Segmented control (Standard/Simple/Exam-prep) → dropdown for six modes per SPEC-TU-001 §5 (five voice/level grouped + quiz-me set apart; SPEC-FE-001 §7). Assessor score scale retains segmented control. | Anand Ganesan (Founder & MD) |
| v0.1 | 2026-06-03 | Initial design system extracted from the 11-surface prototype suite. Direction, colour, type, space/motion, governance-UI principles, component patterns, responsive rules, surface inventory. | Anand Ganesan (Founder) |
