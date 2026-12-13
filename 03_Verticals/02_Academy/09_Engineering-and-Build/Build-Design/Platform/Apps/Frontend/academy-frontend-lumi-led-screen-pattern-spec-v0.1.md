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
| **Discovery** | The learner is choosing what to do next | **Full figure on the right**, content on the left, so the presenting gesture sweeps toward the content. Name tag and words beside her | S04, and any future discovery screen |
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

**Revised 2026-12-12: the figure moves to the right.** The approved study places Lumi on the left,
but with her hands in her pockets. The build uses the **presenting** pose, whose extended arm sweeps
to the viewer's left. Placed on the left, that gesture points off-screen, away from everything. Placed
on the right, it sweeps into the content. The pose decides the composition, not the study's example
placement — and D-37 maps Presenting to "introductions and guidance panels", which is what this
screen is.

**Founder decision 2026-12-12: presenting pose with Lumi on the right.** Content on the left, figure
on the right, her extended arm sweeping into the cards. `lumi-natural.png` is not used here; the
study's figure-left placement is superseded for discovery screens.

Top to bottom:

1. **Top bar** — the approved glass band; brand mark on a white plate at the left, log-out icon at
   the right. **The page content must clear it.** *[observed]*
2. **Back link** — "← Personas", small and muted. *[observed]*
3. **Page title** — the screen name. **Must sit inside the padded container, never at the viewport
   edge.** *[observed]*
4. **Stage** — a two-column field: **content on the left, the Lumi figure on the right**, standing on
   the backdrop. *[revised]*
5. **Lumi's words** — a name tag "Lumi · AI" and her note beneath it, anchored to the bottom of the
   figure column so they never collide with the cards. *[revised]*
6. **Cards** — the glass surface on the left, at staggered vertical offsets. *[observed]*

The discovery layout is deliberately **asymmetric**. Do not tidy it into an even grid; the asymmetry
is what makes the screen feel composed rather than filled.

### 3.0 Implementation approach — no DOM restructuring

**Recorded 2026-12-12 after a build attempt burned hours on a "complete restructuring".** The
discovery layout does **not** need new container elements, a new grid, or renamed classes. Renaming
or re-nesting is what breaks the existing tests and drives the churn. Two CSS facts achieve the target
composition:

1. **The screen wrapper keeps its existing class** and gains `max-width`, `margin-inline: auto`,
   `padding-inline`, and a top padding that clears the fixed bar.
2. **The figure is positioned absolutely** inside the existing stage element (`position: relative` on
   the parent, `position: absolute; right: 0; bottom: 0` on the figure), and the card list gets a
   `max-width` under 100% so the right third stays clear.

That is it. No new wrapper, no grid, no renamed class, no component split — roughly eight CSS
declarations and two attribute additions. **A dispatch that asks for a restructure is wrong; refuse it
and retarget the existing classes instead.**

### 3.0a Correction — this composition needs one small JSX change

**Recorded 2026-12-12, after 191F halted correctly.** §3.0 said eight CSS declarations and no DOM
changes. That was wrong for one reason: **`ProgrammesScreen` has no figure element at all.** The
composition cannot be produced by CSS alone, because there is nothing to position.

What the code actually contains:

| Needed | Actual |
|---|---|
| Screen wrapper | `.lumi-subscreen` — but it is **shared** by `PersonaSubScreen`, `PersonaPlaceholder` and `ProgrammesScreen` |
| Stage element | **none** |
| Figure element | **none** on this screen; `.lumi-figure` exists only on the persona landing page |
| Cards list | `.lumi-programmes-grid` |

So the correct minimum change is: **one JSX edit adding three elements** (a stage wrapper, a cards
wrapper, a figure) plus the CSS block. That is a small, additive change — not the "complete
restructuring" that earlier burned a day. The distinction matters: three added elements, existing
class names preserved, tests unbroken.

**Scope safety.** Because `.lumi-subscreen` is shared, page-level constraints must **not** be attached
to it. Scope them to this screen only:

```css
.lumi-subscreen:has(> .lumi-programmes-grid) { max-width: 1200px; margin-inline: auto; padding-inline: 32px; padding-top: 88px; }
```

`ProgrammesScreen` gets its own wrapper so the constraint is local:

```tsx
<div className="lumi-screen">
  <div className="lumi-stage">
    <ul className="lumi-programmes-grid">…</ul>
    <figure className="lumi-figure"><img src="/academy/personas/lumi-presenting.png" alt="" /></figure>
  </div>
</div>
```

### 3.2 A gate is not a copy decision

**Recorded 2026-12-12, after the S05 recovery produced a copy-versus-fixture conflict.** Two rules that
were implicit are now explicit, because the build reached a deadlock by following both too literally.

**1. When a test and the copy disagree, the fixture data decides — never the test string.**

Programmes aggregate across in-progress programmes. With `prog-a` at 1 of 2 lessons and `prog-b` at
0 of 1, the true aggregate is **1 of 3**. A test expecting "1 of 4" was written against a `totalLessons`
value of 3 that has since been reverted, and restoring that value would bend the fixtures to suit a
stale test — which the standing rule forbids.

The correct action is to **amend the test to the truthful copy**, and to say so in the commit. This is
not "editing a test to match a missing feature": the feature is present and rendering correctly. It is
correcting an expectation that was built on data that no longer exists.

**2. Classify before acting.** Spec §12.2 already splits tests into *may change* and *must not change*.
The S05 aggregate string falls in *may change*; the programme-specific accessible names, the
`role="progressbar"` contract and the breadcrumb fall in *must not change*. **Decide which class a test
is in before touching either side.** Ambiguity about the class is what produced a halt where a decision
was available.

**3. A zero-diff instruction is not the same as a permitted copy.** A dispatch that says "match the
file exactly" tells the executor *not to vary*, not *to preserve a fault*. If matching produces a wrong
result, **stop and report the conflict** — which is what happened and was correct. The cost of one extra
round trip is always smaller than a silent wrong value.

### 3.3 Progress numbers — two different numbers, never interchangeable

**Recorded 2026-12-12 after a dispatch asked for the wrong `aria-valuenow` and the executor
correctly refused.** This is the second time this pair of numbers has been confused; it is now a rule.

On the learning screen there are **two independent numbers**, and they must never be substituted for
each other:

| Where | What it means | Fixture example |
|---|---|---|
| **Summary line** (text) | **Aggregate** across all in-progress programmes: sum completed ÷ sum total | 1 of 3 → `33%` of 3 |
| **Each progress bar** (`role="progressbar"`) | **That one programme**: its completed ÷ its own total, as a **percentage 0–100** | `prog-a` 1 of 2 → `aria-valuenow="50"`, `aria-valuemax="100"` |

**Rules that follow:**

1. `aria-valuemax` is **`100`**, because the component works in percentages. It is **not** the lesson
   count.
2. `aria-valuenow` is **per-programme** and is **not** the aggregate. With `prog-a` at 1 of 2 and
   `prog-b` at 0 of 1, the first bar is `50` and the second is `0`, while the summary reads `1 of 3`.
3. The accessible name of each bar carries the programme, so a screen reader hears *which* programme a
   percentage belongs to. Without it, two bars reading 50 and 0 are meaningless.
4. **A dispatch must never assert a progress value it has not derived from the fixture.** Derive it:
   completed ÷ total × 100, rounded, per programme. Guessing the aggregate produces exactly this error.

**Never "fix" a percentage to match a sentence.** If the summary and a bar disagree, they are measuring
different things; check which one the assertion is about before changing either.

### 3.1 Defects the first build produced, 2026-12-12

Recorded because they are the difference between "the spec was not followed" and "the spec was wrong".
The spec was not followed:

| # | Defect, seen on screen | Cause | Fix |
|---|---|---|---|
| F1 | Title clipped at the viewport's left edge; first characters cut | No padded container around the title | Title and back link live inside the page container with its padding |
| F2 | Cards run edge-to-edge across the viewport | `max-width` never applied to the body | Container `max-width` with `margin-inline: auto` |
| F3 | Stray `•` bullets beside each card | `<ul>/<li>` used without a list-style reset | `list-style: none; margin: 0; padding: 0` on the card list |
| F4 | Figure and cards stack vertically; a tall empty band above the cards | The two-column grid was not applied, so the figure took a full row | Apply the stage grid |
| F5 | Title and content sit under the glass top bar | No top offset for the fixed bar | Page container gets `padding-top` equal to the bar's height |
| F6 | "Lumi" rendered as a large centred label with a full-width sentence | The note was styled as a page heading, not a pill plus body | Pill is inline, small; note text is body size in a bounded box |
| F7 | Figure overlapped the breadcrumb and tab row | Figure placed in normal flow above the stage | Figure is a child of the stage grid, bottom-anchored |
| F8 | Huge empty upper area on first paint | Consequence of F4 and F6 together | Resolved by F4 and F6 |

**Method rule.** A layout defect must be checked against the *rendered page*, not the component tree.
Seven of these eight are invisible in a DOM inspection and obvious in a screenshot.

## 4. Anatomy — working density (S05 and later)

1–3 as above (top bar, breadcrumb, title), then:

4. **Lead line** — one short sentence saying what the screen is for.
5. **Tab row** — the six workspace items, current item underlined, not a filled pill. *[observed]*
6. **Two-column body** — content column, and the Lumi note on the **right**.
7. **Footer note** — the illustrative-data or provenance line on fixture screens.

## 5. Layout and geometry

| Property | Discovery (S04) | Working (S05+) |
|---|---|---|
| Page container | `max-width: 1200px`, `margin-inline: auto`, `padding-inline: 32px`, **`padding-top` ≥ top-bar height** | `max-width: 1120px`, `padding-inline: 24px`, same top offset |
| Body | `grid-template-columns: 1.35fr 0.9fr`; **cards left, figure right** | `grid-template-columns: minmax(0, 1fr) 300px` |
| Card alignment | **staggered** — `align-self: start` with `margin-top` offsets of 0 / 48 px / 96 px | aligned to the grid |
| Card list reset | `list-style: none; margin: 0; padding: 0` | same |
| Card radius / padding / gap | 24 px / 20–24 px / 16 px | 24 px / 20 px / 16 px |
| Under 900 px | figure above at reduced height with her words beneath, then cards stacked | note first, then content |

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

### 8.1 Accessible names — the rule the failing tests were protecting

The first rebuild replaced links named `View Example programme A` with buttons named `View
programme` on every card. A screen-reader user then hears "View programme, View programme, View
programme" with no way to tell which programme each one opens. **This is an accessibility regression,
not a markup change**, and it is what the old tests were in fact protecting.

**Rule.** Visible label and accessible name are separate concerns.

- The **visible** label is the short, calm string: `View programme`, `Continue`.
- The **accessible name** must identify its target: use `aria-label="View programme: Example
  programme A"`, or `aria-describedby` pointing at the card title.

```tsx
<button
  type="button"
  className="lumi-card-action"
  onClick={() => onNavigate("programmes", programme.id)}
  aria-label={`View programme: ${programme.title}`}
>
  View programme
</button>
```

**Verification.** A test must be able to find each card's action by its programme-specific name.
"All buttons say View programme" is a defect, not a design.

## 8.2 Colour is a pair, not a value — measured inventory

**Recorded 2026-12-12 after the vermilion link failure (D-69) and the full audit (D-70).**

The vault long carried "vermilion `#EB4418`: black 5.37:1 pass, white 3.91:1 fail" as a settled
contrast fact. **It is only true against pure black and pure white.** Measured against the actual
surfaces in use — glass mean `rgb(251,240,226)` and cream `rgb(246,228,205)` — vermilion is **3.47:1 and
3.15:1**, and it fails at every size below the large-text threshold.

**Rule: a colour does not have a contrast ratio. A pair does.** Any inherited "this colour passes"
statement must be re-measured against the surface it actually sits on.

**Measured inventory (all text colours, 192K):** 25 of 28 pass.

| Failing | Value | Ratio (glass / cream) |
|---|---|---|
| `.where-to-continue-link` | `#EB4418` 17 px | **3.47 / 3.15** — live defect on a rendered screen |
| `.crumb-sep` | `#6b7560` 13 px | **4.30 / 3.89** |
| `.lumi-note-ask` bare text | `#EB4418` 13 px | 3.47 / 3.15 — latent |

**Passing, for reference:** ink `#243518` **11.68**, body `#4a5a3c` **6.62**, maroon hover `#3D1219`
**14.37**, `.lumi-menu-access` at 0.85 opacity **7.54**, black on vermilion **5.37**.

**Vermilion's standing rule:** valid as a **surface**, as an **icon fill**, and as **text on ink**. **Not
valid as text on a light surface** below 24 px, or below 18.66 px bold. Where a link needs brand warmth,
the affordance must come from the **underline**, not the hue.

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

## 9.1 Floating callouts — the depth recipe the intro box is missing

**Founder observation 2026-12-12:** the intro box ("Welcome to Quintuple Academy…") looks flat next to
every other surface on the screen. Comparing the two directly, the difference is not taste, it is five
specific properties:

| Property | Glass cards (correct) | Intro box (as built) |
|---|---|---|
| Fill | `rgba(250,242,232,0.55)` — translucent, backdrop visible through it | near-opaque cream — hides the artwork instead of sitting on it |
| Backdrop | `blur(18px) saturate(140%)` | none |
| Edge | `1px solid rgba(255,255,255,0.55)` — a light hairline | `1px` dark hairline — reads as a wireframe box |
| Corners | `16px` | **0** — hard square corners |
| Depth | `inset 0 1px 0 rgba(255,255,255,0.6)` + `0 12px 32px rgba(36,53,24,0.12)` | none |

**So the box is missing the entire glass recipe, and it is the only element with square corners and a
dark border.** That is why it reads as a browser dialog rather than part of the product.

**Rule for any surface that floats above content** (intros, callouts, tooltips, the Lumi note):

```css
.floating {
  background: var(--glass-tint);
  -webkit-backdrop-filter: blur(18px) saturate(140%);
  backdrop-filter: blur(18px) saturate(140%);
  border: 1px solid rgba(255,255,255,0.55);
  border-radius: 16px;
  box-shadow: inset 0 1px 0 rgba(255,255,255,0.6), 0 18px 48px rgba(36,53,24,0.18);
}
```

**One deliberate difference from a card:** a floating surface gets a **larger, softer shadow**
(`0 18px 48px` rather than `0 12px 32px`) because it must read as *above* the page, not merely placed on
it. Depth is not one value; it encodes height.

**Action hierarchy inside a callout**, which the box currently also gets wrong: `Skip introduction` and
`Next` are both plain bordered boxes, so neither looks primary. **One primary per view (§8)** applies
inside a callout too — `Next` becomes the vermilion pill, and `Skip introduction` becomes a quiet **ink
text button with an underline**, not a second bordered box.

**Text on vermilion — measured, not assumed.** I wrote "ink text" here first, and it was wrong:

| Pair | Ratio |
|---|---|
| **`#000000` on `#EB4418`** | **5.37:1 — passes**, and is what `--on-accent` already specifies |
| `#FFFFFF` on `#EB4418` | 3.91:1 — fails |
| `#243518` (ink) on `#EB4418` | **3.36:1 — fails** |

**So text on a vermilion surface is black, not ink.** The existing `--on-accent: #000000` was already
right; my instinct to make it "ink" was not. This is the third instance of the same error in this
document — vermilion's contrast depends entirely on the pair, and the correct answer differs for
vermilion-as-text, vermilion-as-surface, and ink-as-text.

**Persona attribution.** A callout that speaks in Lumi's voice should say so, using the same pattern as
the note: `lumi-headshot.png` at 32 px, the label `Lumi · AI` at 13 px, then the message. This is
consistent with D-37 (Presenting pose is for introductions and guidance) and stops the copy appearing to
come from the software.

## 9.2 Per-persona backdrops, and why coverage is the real problem

**Founder ruling 2026-12-12 (D-79).** Every persona's screens use **that persona's own workspace
artwork** as the backdrop. All Lumi screens use `lumi-workspace.png`; all Orbi screens use the Orbi
artwork. **`common-backdrop.png` is retired** — it carries too much unrelated artwork for a learning
surface, and the room image reads calmer behind content.

**This supersedes register D10's backdrop clause.** Filenames are lowercase and assets are final (D-37):
reference what `ls` prints, never rename or copy.

**The measured result, done correctly.** With the room artwork, ink `#243518` on the composited card
background measures:

| Surface | Sampled backdrop | Composited card | Ink ratio |
|---|---|---|---|
| Title block | `176,150,123` | `217,201,183` | **8.13** |
| Filter bar | `210,197,181` | `232,222,209` | **9.89** |
| Card 1 | `201,185,169` | `228,216,204` | **9.39** |
| Card 2 | `211,199,186` | `232,223,211` | **9.97** |

**All pass AA comfortably.** A first pass reported the bottom row as failing at **3.69:1**; that number
was **ink on pure white**, which is actually **12.42:1**. `3.91` is vermilion-on-white — a different
pair, and the likely source of the confusion. **Do not compute a text colour's ratio against white when
its real surface is a tinted card.**

**The genuine defect is coverage, not contrast.** Below the artwork the page falls back to a light page
colour, so `background-attachment`/sizing must ensure the room image covers the full scroll height, or
ends deliberately at a soft band. A card floating on the page's own cream is fine at 12.42:1; a card half
on artwork and half off it looks like a rendering accident.

**Rule:** the backdrop is a **full-height** surface, fixed or cover-scaled, and it must never stop
mid-page. Design the soft band where it ends if it must end.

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

### 12.2 Which test expectations may change, and which may not

The first rebuild stopped correctly when old tests failed. Resolving them needs a rule, or "update the
test" becomes the habit that hides defects.

**May change — the test asserted the superseded design:**

| Test expectation | Old | New | Why |
|---|---|---|---|
| S04 title | `Programmes` | `Explore programmes` | Q8, Founder decision |
| S05 lead | `Pick up where you left off.` | `Everything you have started, and everything you can still open.` | Q4, copy approved |
| S05 summary | `1 of 4 lessons completed` | `Across your programmes · 1 of 4 lessons completed` | §12.1 |
| Action element | link named `View Example programme A` | button named `View programme: Example programme A` | role changed, **name preserved** |

**May not change — the test asserts a property that must survive any redesign:**

| Property | Must still hold |
|---|---|
| Programme-specific accessible names | Every card action names its programme |
| Progress semantics | `role="progressbar"` with `aria-valuemin/max/now` and a programme-specific `aria-label` |
| Breadcrumb | Reachable by its label and naming Personas › Lumi › screen |
| One primary action per view | Exactly one |
| No white text on glass | None |

**Rule.** If a test fails, decide which table it belongs in *before* touching it. If it is in the second
table, the code is wrong, not the test.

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
| v0.15 | 2026-12-12 | Added §9.2: per-persona backdrops ruled, common backdrop retired (D-79); all measured ink ratios pass 8.13-9.97:1; the reported 3.69 failure was ink-on-white (actually 12.42) so the real defect is backdrop **coverage**, not contrast. | Founder ruling / Arena 1 correction. |
| v0.14 | 2026-12-12 | Corrected §9.1: text on vermilion is **black** (5.37:1), not ink — ink measures 3.36:1 and fails; white 3.91:1 and fails. `--on-accent: #000000` was already right. Third instance of the same pairing error. | Arena 1, corrected by 192N. |
| v0.13 | 2026-12-12 | Added §9.1: the intro box is missing the whole glass recipe (five properties named), needs a larger shadow than a card because it floats, one primary per view inside a callout, and persona attribution via the headshot. | Founder observation 2026-12-12. |
| v0.12 | 2026-12-12 | Added §8.2: colour is a pair, not a value. Records the full 28-colour measured inventory, the three failures including a live one on a rendered screen, and vermilion's standing rule (surface, icon fill, text on ink only). | Arena 1, from D-69/D-70. |
| v0.11 | 2026-12-12 | Added §3.3: the summary line is an aggregate and each progress bar is a per-programme percentage with `aria-valuemax="100"`; a dispatch must derive a progress value from the fixture rather than assert a guessed one. | Arena 1, after dispatching a wrong `aria-valuenow`. |
| v0.10 | 2026-12-12 | Added §3.2: when a recovered test and the fixtures disagree, the fixture data decides and the test string is amended; classify a test under §12.2 before acting; a zero-diff instruction does not authorise copying a fault. | Arena 1, after the S05 recovery conflict. |
| v0.9 | 2026-12-12 | Corrected §3.0: `ProgrammesScreen` has no figure element, so CSS alone cannot create the composition. The minimum change is three added elements plus CSS; `.lumi-subscreen` must not be constrained because it is shared. Adds §3.0a. | Arena 1, after 191F halted correctly. |
| v0.8 | 2026-12-12 | Added 3.0: the discovery composition needs about eight CSS declarations and no DOM restructuring; renaming or re-nesting classes is what breaks tests and drives churn. | Arena 1, after a failed build attempt. |
| v0.7 | 2026-12-12 | Founder confirmed presenting pose + figure right, content left. Recorded as a dated decision. | Founder, chat 2026-12-12. |
| v0.6 | 2026-12-12 | **Figure moved to the right.** The presenting pose's arm sweeps to the viewer's left, so figure-right makes the gesture point into the content; the study's figure-left assumed hands-in-pockets. Adds 3.1 (eight layout defects the first build produced, all invisible to DOM inspection) and 8.1 (accessible names must stay programme-specific; the first rebuild regressed them). | Founder, chat 2026-12-12. |
| v0.5 | 2026-12-12 | Added 12.1: the S05 summary line aggregates across programmes while each card shows its own count, so the two read as a contradiction; recorded the "Across your programmes" wording and the drop-on-single-programme rule. Plinth confirmed deferred and out of scope (D-43). | Founder ruled the plinth out of scope, chat 2026-12-12. Q9 copy open. |
| v0.4 | 2026-12-12 | Q8 closed: S04 title is `Explore programmes` (the study wins), tab row keeps `Programmes`. Next scope fixed at S04 and S05 only, then Founder review before S06. | Founder, chat 2026-12-12. |
| v0.3 | 2026-12-12 | **Restructured into two densities.** The approved S04 study leads with a full Lumi figure; S05 leads with a note card. The Founder confirmed the S04 study wins, no plinth, and one primary per view. Adds Q7 for the study's chat input. Supersedes the single-layout assumption of v0.1–v0.2. | Founder, chat 2026-12-12. |
| v0.2 | 2026-12-12 | Founder answers recorded: Q6 the right-hand note card on both S04 and S05; Q4 the copy in §10 approved as written; Q2 closed by D-37. | Founder, chat 2026-12-12. |
| v0.1 | 2026-12-12 | Created the pattern specification so the S04/S05 rebuild has a written basis after the loss of the design brief (D-40). Values marked observed are from approved artwork; constructed values are Arena 1's and reversible. No design decision approved. | Arena 1 prepared. Founder review required; copy in §10 unapproved. |
