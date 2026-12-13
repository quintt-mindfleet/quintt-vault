---
title: "Lumi Workspace Shell — The Screen Skeleton"
type: design-specification
doc_kind: architecture
status: draft
version: v0.1
date: 2026-12-12
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, frontend, skeleton, layout, shell, s04, s05, refactor]
---

# Lumi workspace shell — the screen skeleton (v0.1)

**Founder direction, 2026-12-12:** *"We should first design the content layout or wireframe for the whole
Lumi Workspace. We don't have any fixed layout. The skeleton component is the way we fix this. Rather
than redo them again and again, the screen explodes after another design came."*

**This document agrees, records why, and adds the one thing that makes a skeleton actually hold: an
enforcement rule.**

**Status: draft for Founder confirmation.** Nothing here is implemented and nothing is approved.

**v0.2 incorporates the 191X probe (2026-12-12), which changed three things:** all page geometry lives in
CSS rather than in screen components, so the enforcement rule is rewritten; the tab row exists in **four
places**, not one; and an unreported `191W` change is sitting in the tree with a **double page inset**.
It also records the Founder's platform-wide layout rule as §3.

---

## 1. Why the founder is right — the vault's own evidence

The screen pattern spec already describes a per-screen anatomy (§3 discovery, §4 working): top bar,
breadcrumb, title, lead line, tab row, body, footer. That reads like a layout. **It is not one**, for
three reasons visible in the vault:

1. **The anatomy is prose, per screen, restated on each screen.** Nothing makes S04 and S05 share a
   structure; each screen re-interprets the words. That is exactly how a screen "explodes" when a new
   design arrives.
2. **The tab row is never enumerated.** §4 says "the six workspace items"; the confirmation register
   says D14 is a six-tile workspace. **Nowhere in the vault are those six items named.** A layout whose
   navigation has no written contents cannot be built twice the same way.
3. **The last eight defects were structural, not stylistic.** F1 title clipped, F2 cards edge-to-edge,
   F4 columns stacked, F5 content under the glass bar, F7 figure over the breadcrumb. Each is a screen
   guessing at page-level geometry that no component owned.

**A skeleton is the correct fix because it moves that geometry out of the screens and into one place.**

## 2. The design — slots, not geometry

The failure mode to avoid: a skeleton that dictates *composition*, which would flatten the legitimate
differences between S04 (figure-led) and S05 (note column) — the two densities the Founder already
confirmed.

**Rule: the shell owns everything that must not change; the screen owns only what legitimately differs.**

```
LumiShell
├── TopBar            pinned, glass, owns its own height as a CSS variable
├── WorkspaceTabs     the six items, current underlined, not a filled pill
├── Breadcrumb        Personas › Lumi › [item]
└── ScreenFrame       density variant, chosen by the screen
    ├── title         slot: the page title
    ├── lead          slot: one sentence
    ├── body          slot: content, plus an optional side slot
    └── footer        slot: provenance or illustrative-data line
```

**What the shell owns and a screen may never set again:** page `max-width`, `padding-inline`, top
padding that clears the glass bar, the card-list reset (`list-style: none`), the glass recipe, the
focus-ring rules, the type scale, and the tab strip.

**What a screen owns:** its title, its lead line, its content, and which density variant it uses.

## 2.1 The platform-wide layout rule — Founder decision 2026-12-12

The Founder settled the whole platform's composition in one sentence. It is recorded as **D-55**:

| Screen class | Figure | Content |
|---|---|---|
| **Persona home** | already defined; unchanged | — |
| **Persona workspace landing** (Nex, Lumi, Pris, Orbi) | **left** | **right** |
| **Every other persona-led screen** | **right** | **left** |

**This is not a new invention — it generalises two decisions already in the vault.** Register D14 records
the Lumi workspace as "figure on the left, six tiles on the right". D-44 records discovery screens as
"presenting pose, figure right, content left". The Founder has now extended both to the whole platform,
which is exactly what was missing: a rule instead of a per-screen choice.

**How it must be implemented — and the trap.**

The figure is **decorative and not focusable** (`alt=""`, no interactive content), so it can be placed
visually without ever touching tab order. Therefore:

- **DOM order stays constant: content first, figure second, on every screen.**
- The shell places the figure with **`grid-template-areas`**, flipped by a `data-figure-side`
  attribute on the frame.
- **Never use the CSS `order` property for this.** `order` reorders the visual box without moving it in
  the accessibility tree, and once the figure stops being purely decorative — an "Ask Lumi" affordance
  inside it, for example — that mismatch becomes a keyboard trap that no test catches.

**One exception to confirm:** the **focus** density (S06 lesson, S09 assessment, S10 review, §3) should
permit **no figure at all**. A character standing beside a learner mid-assessment is a distraction, and
an examination screen with a persona watching is worse than plain.

## 2.2 Defect F9 — stacked wrappers produce a double page inset

**Found by the 191X probe, 2026-12-12.** A `191W` stylesheet change is present in the tree and was
**reported by no one**. It added `.lumi-screen` (`max-width:1200px; padding-inline:32px;
padding-top:88px`) wrapping the screen that **already** carried `.lumi-subscreen`
(`padding:48px 48px 32px`). The result:

| Property | Intended | Actual |
|---|---|---|
| Horizontal inset | 32 px | **80 px** |
| Top offset to the title | 88 px | **88 + 48 + breadcrumb + tabs ≈ 420 px** |
| Effect | a page | a page pushed down and in, with a large empty band above |

**This is F8 returning in a new form.** The lesson: **a shell must *replace* a screen's page padding,
never layer on top of it.** Any change that adds a wrapper is a change to the page inset, and therefore
needs the title-top measurement, not just a passing test suite.

**Also unresolved and must be re-verified:** `LearningScreen` renders `.lumi-tabs` **twice**
(lines 59–65 and 92–98). One of those is dead code. Which one is live is unknown.

## 2.2a F11, corrected — the title exists, and the spec's selector was invented

**First reported from 191Y as "`data-screen-title` is absent". The 191Z tree output corrects the
diagnosis, and the correction matters.**

The title element does exist, and it is already correct for focus:

```tsx
<h1 id="lumi-programmes-title" className="lumi-subheading" tabIndex={-1}>
```

It has an `id`, it is focusable via `tabIndex={-1}`, and the section is `aria-labelledby` that id. **The
code was never the problem.**

**The defect is in the specification.** §10 of the pattern spec wrote a rule against
`[data-screen-title][tabindex="-1"]:focus`, an attribute that **this codebase never used**. So the fear
that "focus-to-title was never delivered" was wrong — focus management works. What was wrong is that the
rule removing the focus ring on the title **matched nothing**, which means a focused title on arrival
would show a focus ring it was not supposed to.

**Corrected rule** — target the element that exists, and keep the shell owning it:

```css
.lumi-subheading[tabindex="-1"]:focus { outline: none; }
```

**The lesson, and it is the same one as D-40.** A specification may not invent an attribute and then
describe behaviour hanging off it. Where the code and the spec disagree about a selector, **the code is
the fact and the spec is the guess.** This is the second time a plausible-sounding spec value has cost
real time.

**For the shell:** the frame should nonetheless own the title element, so `id`, `tabIndex={-1}` and the
`aria-labelledby` wiring are written once rather than remembered per screen. The attribute the spec
invented should be added by the shell **or the spec should stop referencing it**. Either is fine; both at
once is not.

## 2.2a-i Defect F12 — 332 px before the title, and it predates the wrapper

**191Z measurement:** with `.lumi-screen` removed and the structure restored, `TITLE_TOP_PX` is still
**332 px** at a 1440 px viewport, with `SCROLL_H` 1141.

**This is not the 191W wrapper.** It is the base state, and it is the original empty band. Above the title
the DOM stacks: the fixed top bar, the 48 px `.lumi-subscreen` inset, the breadcrumb, then the whole
`.lumi-tabs` row — and only then the title. Roughly **200 px of that 332 is the tab row and the gaps
around it.**

**Two conclusions:**

1. **The tab row must live in the shell, in one place, above the frame** — not be re-rendered by every
   screen between the breadcrumb and the title. That is F10 and F12 with the same root cause.
2. **Vertical rhythm is geometry too.** The shell must own the gaps (`--space-*`) as well as the
   horizontal inset, or every screen will keep inventing its own stack of margins.

**What F12 is not:** it is not a reason to move the title above the breadcrumb. Breadcrumb-then-title is
correct. The fault is the volume of chrome between the two, and the fact that each screen draws it.

## 2.2a-ii Defect F11 — the screen title has no anchor for focus or measurement

**Found by the 191Y probe, 2026-12-12.** Querying `[data-screen-title]` on the live S04 screen returns
**nothing**. The attribute the pattern spec relies on does not exist in the DOM.

Two consequences, both quiet:

1. **The §10 focus rule has nothing to attach to.** `[data-screen-title][tabindex="-1"]:focus
   { outline: none }` was written for a pattern where focus is moved to the title after navigation. With
   no attribute, that rule matches nothing and the focus-management behaviour was never actually
   delivered — it was described, styled against, and never present.
2. **Any measurement keyed to it silently returns `null`.** The 191Y check asked for `TITLE_TOP_PX` and
   got `null`, which a less careful run would have reported as "cannot measure" rather than "the element
   is missing".

**The shell must own the screen title**, and therefore own `data-screen-title`, `id` and
`tabindex="-1"` on it. Screens provide the words; the frame provides the element. That closes both gaps
at once.

**Measurement rule:** a probe that returns `null` for an expected element is a **finding**, not a tooling
failure. Always report the fallback selector and its numbers beside it.

## 2.2b Lesson — a removal dispatch must enumerate every artefact

**191Y removed half of `191W` and reported it faithfully.** The dispatch said "remove the `.lumi-screen`
block", which named the stylesheet but not the JSX, so the `<div className="lumi-stage">` and the
`<figure className="lumi-figure">` survived with their CSS gone. The result is an unstyled figure at
**864 × 1159 px** rendering below the cards at natural size.

**Rule:** a dispatch that removes a change must list **every file and element that change touched**, and
must verify the after-state contains none of them. Removing a stylesheet without removing the markup it
existed for converts one defect into a different one.

## 2.2a-iii F13 — the studies place the tab row AFTER the title, and not at all on S04

**Found 2026-12-12 by reading the approved studies directly, after 192B correctly halted.**

Three approved studies, read as images rather than trusted as prose:

| Study | Order above the body | Tab row |
|---|---|---|
| `academy-lumi-explore-programmes-further-study.png` (S04) | brand → `← Personas` → title → body | **none** |
| `academy-s05-my-learning-dashboard-visual-study.png` (S05) | brand → breadcrumb + "Illustrative example" → title → lead → **tabs** | `Overview / My programmes / Progress / Career pathways` |
| `academy-s05-my-programmes-visual-study.png` (S05) | identical, different active tab | same four |

**Three corrections follow, and all three contradict what we have been building.**

**1. The tab row comes after the title, not before.** The study order is breadcrumb → title → lead →
tabs → body. Pattern spec §4 already recorded this correctly. **My dispatch 192B said "tabs above the
title" and was wrong**; the executor flagged the contradiction and I should have trusted the spec it was
pointing at.

**2. The tab row is per-screen, not global chrome.** S04's studies show **no tab row at all**. S05's show
`Overview / My programmes / Progress / Career pathways` — which is **not** the six-item
`LUMI_MENU` (`Programmes / My learning / Lessons / Ask Lumi / Practice / Results`). Two different
navigations appear in the same workspace, and the six-item row appears in **none of the S04/S05 studies**.

**3. F12's 332 px is therefore not the tab row.** With breadcrumb → title, the tab row sits *below* the
title and cannot push it down. The gap must come from somewhere else — with `TOPBAR_H` at **104 px** and
the breadcrumb bottom at **232 px**, there is roughly **80 px unaccounted for** between the top bar and the
breadcrumb, on top of the 48 px `.lumi-subscreen` padding. **That is the thing to measure next, not the
tabs.**

**Consequence for the shell.** A global tab row was the wrong model. The frame must provide a **tab slot
that a screen fills with its own items**, or nothing at all. `WorkspaceTabs` (192A) is therefore not the
ship-wide chrome; it is one possible filler for that slot.

**This is the third time a spec value has lost to the studies (D-40, F11, now this).** The rule stands:
**read the approved study before writing a dispatch about composition.** Prose about a design is a guess;
the study is the design.

## 2.2a-iv Ruling — the navigation model (Arena 1, 2026-12-12)

The Founder directed that this is a design and technical decision for Arena 1 to make, not a question for
him. **Ruling: the approved studies govern. The six-item row is not a tab strip on every screen.**

| Level | What it is | Source |
|---|---|---|
| Persona home | the four personas | approved study, already built |
| **Workspace landing** | the persona with **six tiles** on the other side (figure left per D-55) | register D14; `LUMI_MENU` feeds these six |
| **A screen** | **no global tab row.** Only its own local tabs where its study shows them | S04 study: none; S05 studies: four |

**This dissolves the contradiction instead of choosing a side.** `LUMI_MENU`'s six items were never
meant to be a tab strip — D14 records them as **the six tiles on the workspace landing**. The build
turned tiles into tabs, which is why every screen carries a row no study shows. The six items keep their
home; they just stop appearing as chrome on screens that never had them.

**Per-screen tabs are therefore real where the study shows them:**

- **S04 — no tabs.** `← Personas` and the header are the only wayfinding. Confirmed by the Founder.
- **S05 — four local tabs:** `Overview / My programmes / Progress / Career pathways`, current item
  underlined, sitting **after the title and lead**.

**Consequence for the shell.** The frame provides an **optional `tabs` slot below the lead line**. A
screen passes its own items or nothing. There is no global tab row, and `WorkspaceTabs` becomes the
landing's **tile** renderer rather than ship-wide chrome.

**What this costs.** A learner on S04 has no direct route to S05 from the screen. That is acceptable and
it is what the design shows: the workspace landing is the hub, the tiles are the navigation, and a screen
is a place you return from rather than a tab you flick between. Adding a row of tabs to every screen to
save one click would replace an approved composition with a conventional one.

## 2.2a-v F14 — the breadcrumb was built as a glass pill, and the study shows plain text

**Found by the 192C measurement, 2026-12-12. This is the cause of the empty band.**

The numbers, in order down the page at 1440 px:

| Element | Measurement |
|---|---|
| Top bar | bottom at **104** |
| `.lumi-subscreen` | top **104**, `padding-top: 48px` |
| Breadcrumb `<nav>` | top **152**, bottom **232** |
| `<h1>` | top **332** (before) → **257** (after removing the tab row) |
| `body`, `html`, `#root` padding/margin | all **0** — no hidden offset |

**So the breadcrumb occupies 80 px of the 332.** Its `.crumbs` (lumi.css:23–40) is a **glass pill**:
26 px line + 14 px × 2 padding + 1 px × 2 border = 56 px, plus `margin: 0 0 24px` = **80 px**. There is no
double padding and no phantom owner.

**But the approved studies show the breadcrumb as plain small text, not a pill.** S05's study reads
`Lumi › My learning` followed by a muted `◦ Illustrative example` — no border, no fill, no pill. S04's study
shows `← Personas` the same way, plain and small.

**Therefore F14 is a build defect, not a spacing tweak.** The breadcrumb was styled as a glass chip; the
design shows a quiet line of text at 13 px (which this spec's own §7 type scale already specifies as
`Breadcrumb and meta — 0.8125 rem`). A pill adds roughly 32 px of padding and border the design never had,
plus 24 px of margin below.

**Consequence:** correcting the breadcrumb to the study removes about **56 px** of vertical space and makes
the top of the page look like the drawings. That, not a tab row, is where the empty band came from.

**Rule for the shell:** the breadcrumb is *type*, not a *surface*. It is one line, 13 px, muted, and it
carries no background, border or padding block. Anything that puts the breadcrumb in a container repeats
F14.

## 2.2a-vi F15 — a green suite proved nothing about whether the code builds

**Found by 192D, 2026-12-12.** Adding `tsc --noEmit` to a dispatch's verification found:

```
src/academy/workspace/LumiNote.tsx(1,10): TS2305:
  Module '"../copy.ts"' has no exported member 'LUMI_NOTE_COPY'.
```

**`LumiNote.tsx` — the component that renders "A note from Lumi", which the whole working density
depends on — cannot compile. It has therefore never rendered.** And **73 tests passed** throughout.

**Why:** `vitest` transpiles and runs; it does not typecheck. A missing export surfaces only when a
bundler or `tsc` looks at it. The suite was never able to catch this class of defect.

**Two rules follow:**

1. **`tsc --noEmit` joins the verification gate on every dispatch.** A green suite is evidence about
   behaviour, not about buildability. Reporting "73 passed" as though it meant "the code is sound" was
   an overclaim we have now made repeatedly.
2. **A probe before a repair.** `LUMI_NOTE_COPY` is either an export that was never written, or one lost
   with the S05 work that the `reset --hard` destroyed. Those need different remedies — write it, or
   recover it — and guessing would be the fourth time this session that an invented value cost real
   time.

**Note for the shell:** the note component is broken and untested, so it cannot be relied on as the
`side` slot filler yet. F15 must clear before S05's working density can be built.

## 2.3 Defect F10 — the navigation exists in four places

The probe found one source of truth and three copies:

| Location | Contents |
|---|---|
| `src/academy/copy.ts:52` — `LUMI_MENU` | the real list; consumed by `personaConfig.ts:21` |
| `ProgrammesScreen.tsx:57–62` | a hard-coded copy of the same six items |
| `LearningScreen.tsx:59–65` | a hard-coded copy |
| `LearningScreen.tsx:92–98` | a second hard-coded copy in the same file |

**Editing `LUMI_MENU` will not update two of the three screens.** This is the concrete mechanism by which
screens drift apart, and it is the strongest argument for the router-level layout in §5. **Fixing this is
the first skeleton task** — not because it is visually urgent, but because a shell cannot own navigation
that screens also own.

## 3. Densities — and a third one the spec is missing

The spec has two. The screen list implies **three**:

| Variant | Body | Screens |
|---|---|---|
| **Discovery** | content left, figure right, figure sticky above 900 px | S04, and the workspace landings |
| **Working** | content + right note column (300 px), note sticky | S05, S12 and similar |
| **Focus** | single column, measure-limited, no side slot | **S06 lesson, S09 assessment, S10 review** |

**The focus variant does not exist in the spec.** A lesson body, an assessment submission and a
professional-review record are reading screens: two columns make them worse, and a Lumi note beside a
learner who is mid-assessment is a distraction. **This is a gap worth fixing now**, while the shell is
being built, rather than discovering it at S06 and adding a fourth ad-hoc layout.

## 4. What the skeleton makes impossible

The value is not tidiness. It is that the documented defects become structurally unreachable:

| Defect | Why it can no longer happen |
|---|---|
| F1 title clipped at the viewport edge | `ScreenFrame` owns `padding-inline`; the title cannot sit outside it |
| F2 cards edge-to-edge | the frame owns `max-width`; no card list can escape it |
| F3 stray `•` bullet markers | the list reset lives in the shell, once |
| F4 figure and cards stacked, tall empty band | the density variant decides columns; a screen does not get to fail to apply a grid |
| F5 content under the glass top bar | `TopBar` publishes its height as a CSS variable and the frame consumes it |
| F6 "Lumi" as a huge centred heading | the title slot accepts a page title; the note is a separate component |
| F7 figure over the breadcrumb | the figure lives in the body slot, a sibling of the breadcrumb, never above it |
| F8 large empty upper area | composition is chosen, not improvised |

**Seven of eight defects become unreachable rather than caught.** That is the difference between a fix
and a patch.

## 5. Enforcing it — the rule that stops the next explosion

A skeleton decays the moment a screen is allowed to bypass it. **The probe changed where the rule
applies:** every declared page geometry is in **CSS**, and the screen components declare none of it. So
the rule targets stylesheets and page-level selectors, not `.tsx` files.

> **Page-level geometry — `max-width`, `padding-inline`, `margin-inline`, `padding-top`, `list-style` on a
> page-level selector — may appear only in the shell stylesheet. Screen stylesheets may not declare it.**

Enforced by a test that reads every `.css` file under `src/academy/` and fails on a match outside the
shell file. Mechanics: a plain vitest test, because it needs no new dependency, runs in the existing
suite, and fails with a filename and line.

**Two further guards worth adding in the same change:**

1. **A single-inset check** — a test asserting exactly one page wrapper class exists per screen, which
   would have caught F9 before it shipped.
2. **A navigation single-source check** — `LUMI_MENU` is imported, never re-typed, which would have
   caught F10.

**CSS cascade layers (`@layer shell, layout, components, screens`)** should accompany this. Layers make
the ordering explicit, so a screen stylesheet cannot silently override the shell regardless of import
order — a cheaper and stronger guarantee than specificity rules.

## 5.1 The options available — what each one prevents

The Founder asked what else exists besides a skeleton component. Each option below kills a *different*
failure mode; they are complementary, not alternatives.

| Option | The failure it prevents | Cost | Verdict |
|---|---|---|---|
| **Router-level layout** (`<Outlet/>` nested routes) | Chrome duplicated or remounted per screen — **the actual cause of F10's four tab copies** | Small | **Adopt.** The idiomatic React answer, and it makes one-source navigation structural rather than a discipline |
| **Shell component with named slots** | Page geometry drifting per screen | Small | **Adopt.** The skeleton itself |
| **Design tokens as CSS custom properties** (`--page-max`, `--gutter`, `--topbar-h`, `--space-*`) | The same numbers re-typed, then diverging | Small | **Adopt.** Numbers get one home; changing the page width becomes one edit |
| **Named grid areas per density** (`grid-template-areas`) | The column flip done ad hoc, differently each time | Tiny | **Adopt.** Also the mechanism for D-55's figure side |
| **CSS cascade layers** (`@layer`) | A later stylesheet silently overriding the shell | Tiny | **Adopt.** Enforces order without specificity wars |
| **Layout primitives** (`Stack`, `Cluster`, `Split`, `Sidebar`) | Bespoke grids written per screen | Medium | **Adopt for new screens.** Screens compose primitives instead of writing CSS; older screens migrate as they are re-homed |
| **A workbench route** rendering every variant at once | Design reviewed one screen at a time, so the *system* is never seen | Small | **Adopt.** Becomes the acceptance evidence for the shell |
| **Visual regression screenshots per screen** | An explosion caught only when someone notices | Medium | **Later.** Worth it once the shell is stable and there are screens worth guarding |
| **Storybook** | Same benefit as the workbench, plus dependencies and maintenance | High | **Reject.** One route renders the variants; Storybook is a second build system for the same job |
| **Container queries** for the column flip | Card layouts breaking when the container narrows without the viewport doing so | Small | **Optional.** Media queries suffice until a screen is embedded in a narrow region |

**The recommended stack is the six "adopt" rows**, and the reason is that they are all small: a nested
route, one shell component, a token block, named grid areas, a layer declaration, and a workbench route.
**Together they cost less than one more S04 rebuild**, and they are what makes the remaining twelve
screens cheap.

**What none of these do is choose the design.** They fix *where* geometry lives. The figure side, the
note column and the type scale are already decided (D-55, §3, §7 of the pattern spec).

## 5.2 Workbench first — evidence from F15

**192G produced the strongest argument yet for building the workbench before more screens.** Authoring
CSS for `LumiNote` against a component that had never rendered produced **class-name mismatches in three
places, in both directions**:

| Component had | CSS expected | Result |
|---|---|---|
| `.lumi-note-inner`, `.lumi-note-content` | a single grid root | two useless wrappers |
| an **empty `.lumi-note-avatar` div** | `img.lumi-note-headshot` | no image would ever appear |
| `.lumi-note-action` (a `ReactNode`) | `.lumi-note-ask` as a `button` | a `div` styled as a button — not keyboard focusable |

**None of these is visible to a test, a typecheck, or a code review.** All three would have been obvious
in one second on a rendered page.

**Therefore: the workbench is not documentation, it is an instrument.** It renders every density with the
real chrome, so a mismatch between a component and its styles shows up immediately. Every dispatch spent
on a screen that cannot be seen is a dispatch that will need a second one once it is.

**Revised order:** tokens and layers → **workbench** → wire `LumiNote` into it → then screens onto the
shell. The workbench costs roughly one dispatch and pays for itself the first time a class mismatches.

## 6. How to build it, in the order that costs least

**Step 0 — correct the tree first.** F9 is in the worktree: `.lumi-screen` stacked on `.lumi-subscreen`
gives an 80 px inset and a ~420 px title offset. **Remove the added wrapper and its block before building
the shell**, so nothing is built on a broken inset. Delete; do not refine.

1. **Collapse the navigation to one source (F10).** `ProgrammesScreen` and `LearningScreen` import
   `LUMI_MENU`; the three hard-coded copies go. Small, testable, and the precondition for a shell owning
   navigation.
2. **Tokens and layers.** Add the custom properties and the `@layer` declaration. No visual change — that
   is the point, and it is the evidence that nothing moved.
3. **Build the shell and a workbench route.** Render all three densities with the real top bar, tabs and
   breadcrumb. Screenshot all three: this is the shell's acceptance evidence, and the first time the
   *system* is reviewed rather than a screen.
4. **Ship the enforcement test** in the same change. A skeleton without the rule is a suggestion.
5. **Re-home S04 and S05** onto the shell. Both are being rebuilt anyway — this is the same work, done
   once, and it deletes the stacked wrappers.
6. **Only then S06 onward**, each starting from a density variant.

## 7. Where this conflicts with what is already agreed

| Conflict | Ruling needed |
|---|---|
| The spec describes two densities; this proposes **three** | Founder confirmation that a **focus** variant (S06, S09, S10) exists |
| **The six tab labels are absent from the vault** | Must be read from the repo, then recorded so they are never guessed again |
| The spec's §3.0/§3.0a approach patched S04 directly with three added elements | Superseded: those elements belong in the shell, not in `ProgrammesScreen`. The `191W` block already in the tree is part of this and must be removed, not refined |
| The Lumi workspace's six tiles (register D14) are unconfirmed and unnamed | Out of scope here. This document covers the screen skeleton, not the workspace landing |

## Sources

The Founder's direction of 2026-12-12; the screen pattern spec (§3 anatomy, §3.1 eight defects, §4
working density, §12.2 test classification);
[[academy-frontend-design-decisions-confirmation-register-v0.1|the confirmation register]] (D11 shell,
D12 navigation, D14 Lumi workspace, L7 top-bar glass); and
[[academy-frontend-screen-build-plan-and-study-register-v0.1|the screen build plan]].

## Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.9 | 2026-12-12 | Added §5.2: the F15 class mismatches (three, in both directions, invisible to tests and typecheck) make the **workbench an instrument rather than documentation**; order revised to build it before more screens. | Arena 1, from 192G. |
| v0.8 | 2026-12-12 | Added §2.2a-vi F15: `LumiNote.tsx` fails `tsc` with a missing `LUMI_NOTE_COPY` export, so the note has never rendered while 73 tests passed — vitest does not typecheck. `tsc --noEmit` now joins the gate; probe before repairing. | Arena 1, from 192D. |
| v0.7 | 2026-12-12 | Added §2.2a-v F14: the breadcrumb is built as a **glass pill** (56 px + 24 px margin = 80 px) while the approved studies show plain 13 px text, so the empty band is a breadcrumb styling defect, not a phantom offset or a tab row. Removing the pill recovers ~56 px. | Arena 1, from the 192C measurement. |
| v0.6 | 2026-12-12 | Added §2.2a-iv: **navigation ruled** — the six items are the workspace landing's **tiles** (register D14), not a global tab strip; screens carry only their own local tabs where the study shows them; S04 has none, S05 has four after the title. The frame exposes an optional `tabs` slot. | Arena 1, per the Founder's direction that this is my decision. |
| v0.5 | 2026-12-12 | Added §2.2a-iii F13 from reading the approved studies as images: the tab row comes **after** the title, it is **per-screen** and absent from S04 entirely, and the six-item LUMI_MENU appears in none of the S04/S05 studies. 192B was correctly halted; its premise was wrong. F12's 332 px must be measured elsewhere. | Arena 1, from the studies. |
| v0.4 | 2026-12-12 | **F11 corrected:** the title already has `id` and `tabIndex={-1}` and focus works; the defect was the spec's invented `[data-screen-title]` selector matching nothing. Adds F12: 332 px before the title is the base state, most of it the per-screen tab row, so the shell must own both the tab row and the vertical rhythm. | Arena 1, from the 191Z tree. |
| v0.3 | 2026-12-12 | Added §2.2a F11: `data-screen-title` is absent from the DOM, so the §10 focus rule never matched anything and title-keyed measurements return null; the shell must own the title element. Added §2.2b: a removal dispatch must enumerate every artefact of the change. | Arena 1, from the 191Y probe. |
| v0.2 | 2026-12-12 | Added §2.1 the platform-wide layout rule (workspace: figure left; all other screens: figure right) as D-55 with its DOM-order trap; §2.2 defect F9, a double page inset from stacked wrappers; §2.3 defect F10, navigation duplicated in four places; §5.1 the options comparison and recommended stack. Enforcement rewritten to target CSS page-level selectors, since all geometry lives in CSS. Build order now starts by correcting the tree. | Arena 1, after the 191X probe and the Founder's layout rule. |
| v0.1 | 2026-12-12 | Created after the Founder's direction that the workspace layout must be fixed as a skeleton before more screens are built. Records the slot-based shell, three densities including the missing focus variant, the eight defects it makes unreachable, and the enforcement rule. | Arena 1 prepared. **Founder confirmation required**, especially the focus variant and the six tab labels. |
