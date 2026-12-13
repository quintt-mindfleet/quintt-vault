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

A skeleton decays the moment a screen is allowed to bypass it. So one mechanical check, added with the
skeleton:

> **No file under `src/academy/workspace/` or `src/academy/screens/` may declare `max-width`,
> `padding-inline`, `margin-inline`, `padding-top` or `list-style` on a page-level selector.**

Enforced by a test that reads those files and fails on a match. Two benefits: a new screen physically
cannot re-invent page geometry, and a reviewer has one rule to check instead of a judgement call per
screen.

**This single rule is the answer to "the screen explodes after another design came."** The explosions
were never a taste problem; they were a missing boundary.

## 6. How to build it, in the order that costs least

1. **Probe first — one read-only dispatch.** We do not know the six tab labels. They exist in the
   Platform repo's current tab row, and in code rather than in a study, so they are readable. **The
   skeleton cannot be built on a guessed navigation.** The same probe should list every current page
   component and its root class.
2. **Build the shell once, as a workbench.** One route that renders all three variants with the real
   top bar, tabs and breadcrumb. Screenshot it. This is the skeleton's own acceptance evidence.
3. **Add the enforcement test** in the same change — a skeleton without the rule is a suggestion.
4. **Re-home S04 and S05 onto it.** Both are being rebuilt anyway; this is the same work, done once.
5. **Only then continue to S06** and the remaining screens, each starting from a variant.

**Estimated as one bounded job**: one probe, one shell component, one workbench route, one test, then
two screens re-homed. It is smaller than the churn it prevents, and it is the reason the remaining
twelve screens should cost less than the last four.

**What it is not:** a redesign, a decision about S04's pose or S05's note, or a 13-screen restructure.
Those are settled and this document changes none of them.

## 7. Where this conflicts with what is already agreed

| Conflict | Ruling needed |
|---|---|
| The spec describes two densities; this proposes **three** | Founder confirmation that a **focus** variant (S06, S09, S10) exists |
| **The six tab labels are absent from the vault** | Must be read from the repo, then recorded so they are never guessed again |
| The spec's §3.0/§3.0a approach patched S04 directly with three added elements | Superseded: those elements belong in the shell, not in `ProgrammesScreen` |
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
| v0.1 | 2026-12-12 | Created after the Founder's direction that the workspace layout must be fixed as a skeleton before more screens are built. Records the slot-based shell, three densities including the missing focus variant, the eight defects it makes unreachable, and the enforcement rule. | Arena 1 prepared. **Founder confirmation required**, especially the focus variant and the six tab labels. |
