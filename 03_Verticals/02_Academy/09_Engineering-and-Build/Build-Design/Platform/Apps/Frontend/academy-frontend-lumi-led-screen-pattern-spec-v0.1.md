---
title: "Academy Frontend — Lumi-led Screen Pattern Specification"
type: vertical-kb
status: draft
version: v0.1
date: 2026-12-12
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, frontend, design, lumi, pattern, spec, s04, s05]
---

# Lumi-led screen pattern specification (v0.1)

**What this is.** A build specification for every learner screen that sits under a persona workspace
— S04 Programmes, S05 My learning, S06 Lessons and the screens after them. It defines one repeating
pattern so those screens feel like the same product as the locked home stage and the Lumi and Orbi
workspaces, instead of a clean card grid with Lumi absent.

**Authority.** This document is a **draft specification prepared by Arena 1 for Founder review**. It
carries no approved design decision on its own. It is grounded in three existing authorities:

1. the approved S05 visual studies in `02_Product-and-Experience/02_Academy-Experience/Approved/`,
   approved at static-visual scope (see [[START-HERE|the Frontend START-HERE]]);
2. the founder-approved pose mapping in D-37 of
   [[academy-tech-pmo-restart-status-and-log-v0.1|the restart status log]];
3. the measured glass contrast in
   [[academy-frontend-design-decisions-confirmation-register-v0.1|the confirmation register]] §6.2.

It does not restore `academy-frontend-design-brief-v0.1.md`, which is lost (D-40). Values that come
from the approved artwork are marked *[observed]*. Values that are Arena 1's technical construction
are marked *[constructed]* and are reversible.

---

## 1. The problem this fixes

The S04 screen as built is a plain card grid. Lumi is not present on it, the heading is set large
enough to act as a banner, and every card carries a filled vermilion button, so four primary actions
compete and none reads as *the* next step. The approved studies do the opposite: a normal-sized
heading, a narrow content column with generous margins, one primary action per view, and a small
Lumi note that explains the screen and offers the next step.

The persona-led requirement, as stated by the Founder: **every Academy screen is led by Lumi; Lumi
walks the user through it.** The note is information from Lumi. **It is not a tab.**

## 2. Two densities, one grammar

**Superseding note, 2026-12-12.** An earlier version of this specification applied one layout to
every screen. That was wrong. The approved S04 study
(`academy-lumi-explore-programmes-further-study.png`) leads with a **full Lumi figure**, while the
approved S05 studies lead with a **small note card**. Reading both, the difference is deliberate and
follows the screen's job:

| Density | Used when | Lumi's presence | Screens |
|---|---|---|---|
| **Discovery** | The learner is choosing what to do next | **Full figure**, left of the content, with a name tag and her words beside her | S04, and any future discovery screen |
| **Working** | The learner is reading their own data, a list or a record | **Note card**, right of the content, 40 px headshot | S05, S06 onward |

The Founder confirmed on 2026-12-12 that **the approved S04 study wins** as the target for S04. This
specification therefore defines both densities and no longer narrows S04 to the note card.

Three Founder decisions of 2026-12-12 govern the deviations from the study:

1. **No plinth.** The approved study shows Lumi on a stepped plinth. The "no plinth; containers
   transparent; UI overlaps the artwork" rule supersedes that point, so the figure sits on the
   approved backdrop without a hard-edged disc or stage under her.
2. **One primary action per view.** The study fills "View programme" on every card. That is
   superseded: the in-progress or recommended programme carries the vermilion primary, and every
   other card carries the secondary treatment.
3. **No chat input in S04 (still open for confirmation).** The study shows an "Ask Lumi about
   programme navigation" input bar. Ask Lumi (S07) has no endpoint, so an input that cannot answer
   is a false affordance. Until S07 exists, Lumi's words appear as static text beside her figure,
   not as a field. **Recorded as an open item, not a decision.**

## 3. Anatomy — discovery density (S04)

Top to bottom:

1. **Top bar** — the approved glass band; brand mark on a white plate at the left, log-out icon at
   the right. *[observed]*
2. **Back link** — "← Personas", small and muted. *[observed]*
3. **Page title** — the screen name, on the same baseline area as in the study. *[observed]*
4. **Stage** — a two-column field: the Lumi figure occupies the left third, standing on the
   backdrop; the cards occupy the right two-thirds, **overlapping the artwork and each other in
   height** rather than aligning to a grid. *[observed]*
5. **Lumi's words** — a name tag "Lumi · AI" and a short line beneath it, anchored beside her
   figure at roughly her waist height. *[observed]*
6. **Cards** — the glass surface, free-standing, at staggered vertical offsets. *[observed]*

The discovery layout is deliberately **asymmetric**. Do not tidy it into an even grid; the
asymmetry is what makes the screen feel composed rather than filled.

## 4. Anatomy — working density (S05 and later)

1–3 as above (top bar, breadcrumb, title), then:

4. **Lead line** — one short sentence saying what the screen is for.
5. **Tab row** — the six workspace items, current item underlined, not a filled pill. *[observed]*
6. **Two-column body** — content column, and the Lumi note on the **right**.
7. **Footer note** — the illustrative-data or provenance line on fixture screens.

## 5. Layout and geometry

| Property | Discovery (S04) | Working (S05+) |
|---|---|---|
| Page container | `max-width: 1200px`, `margin-inline: auto`, `padding-inline: 32px` | `max-width: 1120px`, `padding-inline: 24px` |
| Body | `grid-template-columns: 0.9fr 1.35fr`; figure left, cards right | `grid-template-columns: minmax(0, 1fr) 300px` |
| Card alignment | **staggered** — `align-self: start` with `margin-top` offsets of 0 / 48 px / 96 px | aligned to the grid |
| Card radius / padding / gap | 24 px / 20–24 px / 16 px | 24 px / 20 px / 16 px |
| Under 900 px | figure above, cards stacked below | note first, then content |

**Hard rule either way.** The content never runs to the viewport edge. A card grid touching both
edges is the defect that made the current screen look unfinished.

### 5.1 The Lumi figure (discovery density)

- Use `lumi-presenting.png` or `lumi-natural.png` from
  `public/academy/personas/` — **lowercase filenames**. D-37 maps Presenting to "introductions and
  guidance panels", which is what a discovery screen is.
- Scale so the figure occupies roughly **55–70% of the viewport height** and stands clear of the
  cards. Do not crop the head.
- **No plinth, no disc, no stage.** A soft shadow is acceptable; a hard-edged ellipse is not.
- Name tag: "Lumi · AI" in a small glass pill. Her words: one or two short lines, ink on a glass
  surface, never white.

## 6. The Lumi note (working density)

Structure, in order:

1. Lumi's avatar — **`Lumi-Headshot.png`** *[D-37: "Headshot for avatars and identity labels"]*
2. The words **"A note from Lumi"** as a plain label. Not a tab, not a button, not a chat window.
3. Two or three sentences of copy, at body size, explaining what the screen is for and what the
   user can do.
4. Optionally one plain pointer and at most **one** action, which must be the same action as the
   screen's primary action.

Behaviour: **static copy for this release.** Ask Lumi (S07) is not built and has no endpoint, so the
note must not imply a conversation. No input field, no send button, no typing indicator. A later
"Ask Lumi" link may be added when S07 exists.

Avatar rule: a circular crop, 40 px, `border-radius: 50%`, `object-fit: cover`, with
`object-position` biased to the top of the frame so the face is centred. **The vault's
`persona-crops/academy-persona-lumi-crop-v0.1.png` is a full-length figure and must not be used as
the avatar.** Use `Lumi-Headshot.png` directly; crop with CSS `object-position: 50% 12%` if needed.

## 7. Type scale

The current screen's defect is scale, not font. Target values:

| Element | Size | Weight |
|---|---|---|
| Page title | `clamp(1.75rem, 2.4vw, 2.25rem)` (28–36 px) | 600 |
| Lead line | 1.0625 rem (17 px) | 400 |
| Tab label | 0.9375 rem (15 px) | 500 |
| Card title | 1.125 rem (18 px) | 600 |
| Body and note copy | 0.9375 rem (15 px), line-height 1.55 | 400 |
| Breadcrumb and meta | 0.8125 rem (13 px) | 400/500 |

Headings use Bricolage Grotesque; interface, reading and numbers use Atkinson Hyperlegible Next
(Option E, as recorded in the register, item D2/D3 — unconfirmed).

**Hard rule.** The page title never exceeds 36 px on a 1440 px viewport. A title larger than the
40 px it wraps at is the banner defect returning.

## 8. Action hierarchy — one primary per view

This is the second defect on the current screen: four identical filled vermilion buttons.

| Level | Treatment | Use |
|---|---|---|
| Primary | Vermilion `#EB4418` fill, **black** text (`5.37:1` by calculation) | Exactly one per view: the single next step |
| Secondary | Matcha-tinted `rgba(149,202,65,0.18)` fill with ink text, or a 1 px ink outline | Further valid actions, e.g. "View preview" |
| Tertiary | Plain ink text with an underline on hover | Navigation and "back" |

**Hard rule.** Count the primary buttons. More than one per view is a defect. On a list of four
programmes, the primary action is the one programme the learner should continue; the rest are
secondary.

Vermilion and matcha never signal error or success (register item D6).

## 9. Glass and contrast

Apply the approved glass recipe to every card, the note panel, the tab strip and the top bar band:
`background: rgba(250,242,232,0.55); backdrop-filter: blur(18px) saturate(140%);
border: 1px solid rgba(255,255,255,0.55); border-radius: 24px`.

Measured worst case over the approved backdrops (register §6.2): **ink `#243518` reaches 6.72:1**
against a 4.5:1 requirement, so glass text passes AA.

**Hard rules, from that measurement:**
- Text on glass is **ink `#243518`**. Never white — white measures 1.09–1.96:1 and fails everywhere.
- Placeholder text in the search field is ink at no less than 70% opacity, never the browser default.
- If a backdrop darker than the approved artwork is introduced, re-measure before shipping.

## 10. Focus and keyboard — fix for the outline defect

The visible ring around the "Programmes" title in the current build is a **programmatically focused
heading**. The heading should receive focus on route change so screen readers announce the new
screen, but it must not draw a ring for that.

```css
/* The screen heading is focused on navigation for assistive technology only. */
[data-screen-title][tabindex="-1"]:focus {
  outline: none;
}

/* Every genuinely interactive control keeps a clear ring. */
a:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible,
textarea:focus-visible,
[tabindex]:not([tabindex="-1"]):focus-visible {
  outline: 2px solid #243518;
  outline-offset: 3px;
  border-radius: inherit;
}
```

This is safe: `tabindex="-1"` is not reachable by Tab, so removing its ring does not weaken keyboard
access. It must not be written as a global `:focus { outline: none }`.

## 11. States

Every list screen defines all six, and none may be implied rather than built:

| State | Requirement |
|---|---|
| Loading | Keep the layout height; no spinner over the whole page |
| Empty | The note explains what would appear, and the next step is real |
| Error | Plain words, a retry, and no vermilion or matcha as the error signal |
| Held / no access | Say what is needed to unlock it; never a dead button |
| Partial | Show what exists with a count; do not invent the missing rows |
| Fixture | The provenance line from §2 is visible whenever the data is synthetic |

## 12. Copy (approved 2026-12-12)

**Approved by the Founder on 2026-12-12, as written below, for S04 and S05.** Plain and calm — no hype, no
exclamation, no promises the product does not keep.

**S04 — Programme discovery** *(discovery density: Lumi's words appear beside her figure, not in a note card)*

- Title: `Explore programmes`; **tab row label stays `Programmes`** — **Founder decision 2026-12-12.** The approved S04 study and the build
  plan both use "Explore programmes", so the study wins over the earlier "Programmes" copy.
- Lead: `Choose a programme to start learning with Lumi.` *(already accepted)*
- Lumi's name tag: `Lumi · AI`
- Lumi's words: `This is where you choose what to learn with me. Two programmes are free previews, so
  you can look around before you commit. The other two need a place held for you.`
- Primary action: on the in-progress or recommended programme, `Continue`. **Exactly one per view.**
- Secondary action: `View programme` on every other card.

**S05 — My learning**

- Title: `My learning`
- Lead: `Everything you have started, and everything you can still open.`
- Note heading: `A note from Lumi`
- Note body: `You have one programme in progress. Pick up where you left off, or open a free preview
  if you would rather look first.`
- Empty note body: `You have no programmes in progress yet. A free preview is a good place to start.`
- Primary action: `Continue learning`.

The S05 strings "Pick up where you left off." and "You have no programmes in progress yet." were pending
approval; they are now approved in the fuller sentences above.

### 12.1 A copy defect found by inspection, 2026-12-12

The S05 screen renders a summary line "1 of 4 lessons completed" **above** cards that each say
"1 of 3 lessons completed". Both are arithmetically correct — the first is the sum across all
in-progress programmes, the second is that programme — but placed together they read as a
contradiction, and a learner will assume one of them is wrong.

**Rule.** When more than one programme is in progress, the summary must say what it is summing:

```
Across your programmes · 1 of 4 lessons completed
```

**And when only one programme is in progress, the summary is dropped entirely**, because it then
duplicates the only card beneath it. This is a copy rule, not a data change: no fixture value and no
calculation changes, only the label.

| # | Open item | Owner |
|---|---|---|
| Q9 | Approve the "Across your programmes · …" wording, or drop the summary line altogether | Founder |

## 13. Verification the rebuild must return

Design approval needs the rendered result, not a passing test. The build must return:

1. Screenshots at **1440×900** and **390×844**, full page, for both screens.
2. The computed `font-size` of the page title in px, and the computed page container width.
3. A count of primary (vermilion filled) buttons visible in each view — must be 1.
4. A screenshot of the title area after route navigation, showing **no focus ring**.
5. A screenshot after pressing Tab twice, showing a **visible ring** on the focused control.
6. Measured contrast from **rendered pixels** — sample the card background immediately beside a
   glyph and compute the ratio. Do not reuse the tint value; that is the error that made the earlier
   check invalid.
7. Confirmation that no white text sits on glass.

## 14. What this specification does not decide

| # | Open item | Owner |
|---|---|---|
| ~~Q2~~ | **Closed:** `lumi-headshot.png` (lowercase — the file on disk is lowercase, and macOS hides the difference), per D-37 | — |
| ~~Q4~~ | **Closed 2026-12-12:** the copy in §12 is approved as written | — |
| ~~Q6~~ | **Revised 2026-12-12:** S04 follows its approved study (full figure, discovery density); S05 and later use the right-hand note card (working density). The Founder confirmed the approved S04 study wins | — |
| Q7 | S04 chat input: the approved study shows "Ask Lumi about programme navigation" as a live field. Ask Lumi has no endpoint until S07 | **Closed 2026-12-12:** static words beside the figure, no input field, until S07 exists |
| ~~Q8~~ | **Closed 2026-12-12:** the title is `Explore programmes`, following the approved study; the tab row keeps the shorter label `Programmes` | — |
| — | The balanced-glass values themselves remain unconfirmed register items D5/D6/D8/D9 until confirmed | Founder |

## Sources

Approved S05 studies; the D-37 pose mapping; the measured contrast in the confirmation register
§6.2; the Founder's persona-led direction of 2026-12-12 and the S04 defect report of the same date.

## Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.5 | 2026-12-12 | Added 12.1: the S05 summary line aggregates across programmes while each card shows its own count, so the two read as a contradiction; recorded the "Across your programmes" wording and the drop-on-single-programme rule. Plinth confirmed deferred and out of scope (D-43). | Founder ruled the plinth out of scope, chat 2026-12-12. Q9 copy open. |
| v0.4 | 2026-12-12 | Q8 closed: S04 title is `Explore programmes` (the study wins), tab row keeps `Programmes`. Next scope fixed at S04 and S05 only, then Founder review before S06. | Founder, chat 2026-12-12. |
| v0.3 | 2026-12-12 | **Restructured into two densities.** The approved S04 study leads with a full Lumi figure; S05 leads with a note card. The Founder confirmed the S04 study wins, no plinth, and one primary per view. Adds Q7 for the study's chat input. Supersedes the single-layout assumption of v0.1–v0.2. | Founder, chat 2026-12-12. |
| v0.2 | 2026-12-12 | Founder answers recorded: Q6 the right-hand note card on both S04 and S05; Q4 the copy in §10 approved as written; Q2 closed by D-37. | Founder, chat 2026-12-12. |
| v0.1 | 2026-12-12 | Created the pattern specification so the S04/S05 rebuild has a written basis after the loss of the design brief (D-40). Values marked observed are from approved artwork; constructed values are Arena 1's and reversible. No design decision approved. | Arena 1 prepared. Founder review required; copy in §10 unapproved. |
