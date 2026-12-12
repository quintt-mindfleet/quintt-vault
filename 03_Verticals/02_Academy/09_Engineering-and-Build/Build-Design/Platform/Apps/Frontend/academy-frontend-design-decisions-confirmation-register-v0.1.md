---
title: "Academy Frontend — Design Decisions and Locks, Confirmation Register"
type: vertical-kb
status: draft
version: v0.1
date: 2026-12-12
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, frontend, design, locks, confirmation, evidence]
---

# Academy frontend — design decisions and locks, confirmation register (v0.1)

**Why this file exists.** The working design document for this phase,
`academy-frontend-design-brief-v0.1.md`, is **not in the vault and has never been in its history**
([[academy-tech-pmo-restart-status-and-log-v0.1|D-40]]). The decisions and locks taken on
2026-12-11 and 2026-12-12 were recorded only in that document and in the session conversation, so
the vault currently holds no record of them.

**This register does not restore the brief.** It is a separate, explicitly provisional artifact. It
re-lists each decision from the session record so the Founder can confirm, correct or reject it item
by item. Until an item is marked confirmed below, it is **evidence of what a session recorded, not
an approved vault decision**. It must not be cited as authority for a design dispute, a gate or a
release. The brief, when re-authored or recovered by another route, supersedes this register
entirely.

> **Rule for this file.** An item becomes a vault decision only when the Founder confirms it. On
> confirmation, the item is recorded in [[academy-tech-pmo-restart-status-and-log-v0.1|the status
> log]] with the confirmation date, and only then may the word "locked" be used without a qualifier.

## 1. Status summary

| State | Meaning | Count |
|---|---|---|
| **Unconfirmed** | Recorded in the session; awaiting the Founder | 27 (18 decisions D1–D18, 9 locks L1–L9) |
| **Confirmed** | Confirmed by the Founder on the date shown; copied to the status log | 0 |
| **Amended** | Confirmed with a change; the change is stated | 0 |
| **Rejected** | Not adopted | 0 |

No item in §2–§4 is confirmed. Three of the six blocking questions in §6 are now **closed by the Founder or by an existing decision** on 2026-12-12: **Q2** (headshot, by D-37), **Q4** (copy, approved as drafted) and **Q6** (right-hand card on both screens). The 27 design and lock items in §2–§4 remain unconfirmed.

## 2. Direction and visual language

| # | Item | As recorded in the session | State | Founder |
|---|---|---|---|---|
| D1 | Direction chosen | "Quiet"; the depth toggle was removed rather than shipped | Unconfirmed | |
| D2 | Typography — headings | Bricolage Grotesque | Unconfirmed | |
| D3 | Typography — interface, reading, numbers | Atkinson Hyperlegible Next. Inter excluded | Unconfirmed | |
| D4 | Logo treatment | White plate behind the QUINT mark | Unconfirmed | |
| D5 | Glass surface ("Balanced") | Tint `rgba(250,242,232,0.55)`, blur 18 px, saturate 140%, 1 px `rgba(255,255,255,0.55)` edge, radius 24 px; used for all workspace and later-screen text | Unconfirmed | |
| D6 | Palette roles | Ink `#243518`, cream `#F6E4CD`, vermilion `#EB4418`, plum `#3D1219`, rice white `#F7E9D7`, matcha `#95CA41`. Vermilion and matcha never signal error or success | Unconfirmed | |
| D7 | Text on vermilion | Black text only (`5.37:1` by calculation). White on vermilion fails AA normal text (`3.91:1` by calculation) | Unconfirmed | |
| D8 | Motion | 2D only; about 0.9 s; the scene reverses on return | Unconfirmed | |
| D9 | Reduced motion | A 150 ms fade | Unconfirmed | |
| D10 | Backgrounds | No plinth; containers transparent; UI overlaps the artwork; one image per room; learning screens use `common-backdrop.png`; Orbi support screens use `orbi-workspace.png` | **Plinth: confirmed and closed 2026-12-12 — deferred and ruled out of scope.** The rest: Unconfirmed | |

## 3. Shell and navigation

| # | Item | As recorded in the session | State | Founder |
|---|---|---|---|---|
| D11 | §19 shell | Pinned top bar; background fixed and still; Cmd-K search; first-visit-only, skippable onboarding; personas stack under 720 px | Unconfirmed | |
| D12 | §22 navigation model | Home is the persona stage; every other screen is reached from a workspace | Unconfirmed | |
| D13 | Persona-led screens | Every Academy screen is persona-led; Lumi walks the user through each screen | Unconfirmed | |
| D14 | Lumi workspace | Figure on the left, six tiles on the right, each tile with its own "Open" button; breadcrumb "Personas > Lumi > [item]"; six-item tab row | Unconfirmed | |
| D15 | Orbi workspace | Four tiles; the chat bar appears only on Ask Orbi; speech line "I'm here to help you find the right next step." | Unconfirmed | |
| D16 | Persona scope | Orbi chat only in Orbi's workspace; Pris covers governance, privacy, pricing and the account; account screens serve every user type; logged-out visitors see the auth screen | Unconfirmed | |
| D17 | Nex and Pris | Parked on a "Design in progress" page | Unconfirmed | |
| D18 | Hover alternative | A plain accessible list, not a hover-only disclosure | Unconfirmed | |

## 4. The 2026-12-12 locks

These are the items the session described as locked. None is recorded in the vault
([[academy-tech-pmo-restart-status-and-log-v0.1|D-40]]).

| # | Locked item | As recorded in the session | State | Founder |
|---|---|---|---|---|
| L1 | Home stage and its transitions | The persona stage and the transition behaviour | Unconfirmed | |
| L2 | Lumi landing and tiles | The Lumi workspace layout and its six tiles | Unconfirmed | |
| L3 | Orbi landing and tiles | The Orbi workspace layout and its four tiles | Unconfirmed | |
| L4 | Balanced glass surface | As D5 | Unconfirmed | |
| L5 | Lumi and Orbi lead lines | The lead line copy on each workspace | Unconfirmed | |
| L6 | Orbi speech line | "I'm here to help you find the right next step." | Unconfirmed | |
| L7 | Top bar glass band | The glass band on the top bar, accepted from the S04 screenshot | Unconfirmed | |
| L8 | S04 acceptance | Programmes accepted from the screenshot, with the glass top bar and glass tab strip | Unconfirmed | |
| L9 | Playwright checks | The S04 Playwright checks were approved as checks | Unconfirmed | |

## 5. The 2026-12-11 design answers (11 items)

The session records eleven answers to design questions on 2026-12-11. **The eleven are not itemised
in the material available to this register**; four are recorded above (D13, D14, D15, D16, D18 and
L7 carry parts of that day's direction). Itemising the remaining answers requires the Founder's
recall or the original conversation text.

| # | Item | State | Founder |
|---|---|---|---|
| A1 | The full list of eleven answers | Unconfirmed — list not recoverable from the vault | |

## 6. Open decisions that block the S04 and S05 rebuild

The persona-led rebuild of S04 and S05 cannot start until these are answered.

| # | Question | Options as recorded | State |
|---|---|---|---|
| Q1 | Lumi panel side | Left or right | Open |
| Q2 | Headshot source | **Resolved by D-37:** "Headshot for avatars and identity labels". The Platform repo has `design-assets/academy/personas/Lumi-Headshot.png` (confirmed by the Founder's folder screenshot, 2026-12-12). The vault's only Lumi crop is a full figure and must not be used | Answered by D-37; awaiting the Founder's nod |
| Q3 | Lumi note behaviour | Static now (recommended in session, since Ask Lumi is not built), or interactive later | Open |
| Q4 | Copy per screen | **Approved by the Founder on 2026-12-12 as drafted** in [[academy-frontend-lumi-led-screen-pattern-spec-v0.1]] §10, for S04 and S05 | Closed 2026-12-12 |
| Q5 | Career-pathways tab at S05 | Decide at S05 build time | Open |

### 6.1 — What the approved studies already settle

On 2026-12-12 Arena 1 read the approved S05 studies that are already in the vault, in
`02_Product-and-Experience/02_Academy-Experience/Approved/`. They bear directly on four of the five
questions, so those are recorded here as **observed in an approved visual**, not as new decisions.
The studies were approved at *static-visual* scope (see [[START-HERE|the Frontend START-HERE]]), so
they evidence layout intent, not functionality.

| # | Question | What the approved studies show | Effect |
|---|---|---|---|
| Q1 | Panel side | **The Lumi note sits on the right, beside the content column** — see `academy-s05-programme-learning-path-visual-study.png`, where a "Note from Lumi" card sits to the right of the module list, with "Start lesson" and "Back to my programmes" in the same card | The "left or right" question is answered by the approved study: **right**. Left is not consistent with the approved visual |
| — | Note placement pattern | The studies use **two** variants: a full-width card inside the grid (`academy-s05-my-learning-dashboard-visual-study.png`, "A note from Lumi" with headshot and an "Ask Lumi" affordance), and a right-hand side card with actions (`…programme-learning-path…`), and a floating affordance pill ("Ask Lumi about navigation") in `…my-programmes…` | The rebuild must choose **one** of the three per screen type. This is a genuine open decision, recorded as Q6 |
| Q2 | Headshot source | The dashboard study shows a small circular headshot in the note card. The only Lumi crop in the vault, `Concepts/persona-crops/academy-persona-lumi-crop-v0.1.png`, is a **full-length figure, not a headshot**, so it cannot serve as the note avatar | Q2 remains open; the crop in the vault is not a usable answer |
| Q5 | Career-pathways tab | The studies show a **four-tab row: Overview, My programmes, Progress, Career pathways** — the career-pathways tab is present in the approved layout on three of the studies | Recommend keeping it; still needs the Founder's confirmation because its content is out of first-release scope |
| Q4 | Copy per screen | The studies carry placeholder copy, and the copy in `…programme-learning-path…` is **garbled** ("Node from Lumi", "Boyout The mdel", "Stan lesson"). The S04 copy is separately accepted | Copy cannot be lifted from the studies. It must be written and approved screen by screen |

| # | Question | State |
|---|---|---|
| Q6 | Lumi note placement pattern per screen type | **Revised 2026-12-12:** S04 follows its approved study (full Lumi figure, discovery density); S05 and later use the right-hand note card (working density). Founder: "the approved S04 study wins" | Closed 2026-12-12 |

## 6.2 — Glass contrast: a measured worst case

The contrast measurement carried as an open defect from earlier sessions (the samples equalled the
glass tint, so nothing was actually measured) is now partly closed. Arena 1 composited the recorded
glass recipe over the real backdrop artwork in the vault on 2026-12-12.

Method: take the approved backdrop images in
`01_Company-Wide-Brand-Identity/Concepts/`, apply an 18 px Gaussian blur to approximate the
`backdrop-filter`, restrict to the centre content band where text actually sits (22–78% width,
10–90% height), find the darkest and lightest blurred pixel, then composite
`rgba(250,242,232,0.55)` over it with the standard alpha formula and compute contrast against the
ink and the text colours.

| Backdrop | Worst composite | Ink `#243518` | White | Black |
|---|---|---|---|---|
| `foundation-backdrop-02-workspace-study.png` (darkest art present) | `rgb(194,184,170)` | **6.72:1** | 1.96:1 | 10.73:1 |
| `foundation-backdrop-02-workspace-study.png` (lightest) | `rgb(250,244,236)` | 12.03:1 | 1.09:1 | 19.22:1 |
| `foundation-backdrop-03-reading-study.png` (both ends) | ≈`rgb(248,242,231)` | 11.80–11.90:1 | 1.10–1.11:1 | ≈18.9:1 |

**Findings.**

1. **Ink on the glass passes WCAG 2.2 AA at the worst case measured: 6.72:1** against a 4.5:1
   requirement, with 1.5× headroom. This is the first real measurement of the glass, and it clears
   the defect that has been open since Dispatch 180–183.
2. **White text on the glass fails everywhere (1.09–1.96:1).** White must not be used on the glass
   surface at any point. Ink, not white, is the text colour for glass.
3. **The margin is not uniform.** A 6.72:1 worst case means a backdrop materially darker than the
   approved artwork would erode it. The approved backdrops are near-white in their centre bands, so
   the risk is low today, but a darker backdrop or a dark ribbon passing under the glass would
   reduce it. The measurement should be repeated when a new backdrop is introduced.

**What this does not do.** It is a calculation on artwork, not a measurement in the running
application, and it does not cover the browser's actual `backdrop-filter` output, focus rings,
placeholder text, disabled states or the top bar over scrolled content. Those remain open and are
for the Playwright check to cover.

## 7. What this register does not cover

- **Approved static visual studies.** The many screen inventories and approved visuals in this
  folder are unaffected by D-40 and remain as recorded in [[START-HERE|the Frontend START-HERE]] in this folder.
- **Platform implementation.** The Platform repository implements much of the above. This register
  records design intent, not code state, and makes no claim that any screen is built as described.
- **Accessibility.** The standard is WCAG 2.2 AA, now recorded in
  [[academy-quality-accessibility-v0.1]]. No conformance is claimed, and the contrast values above
  are pair calculations on stated solid colours, not rendered-page measurements. The earlier glass
  contrast measurement remains invalid (samples equalled the tint) and is still open.

## Sources

Session handoff record dated 2026-12-12, relayed to this session, plus the relayed reply of the
originating session (2026-12-12) recommending item-by-item confirmation. Neither is a vault
authority; both are evidence of what was said.

## Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.1 | 2026-12-12 | Created to make the unrecorded design basis confirmable after D-40. All 27 items are unconfirmed; no item is an approved decision. | Arena 1 prepared. No design decision authored or approved. |
| v0.3 | 2026-12-12 | Recorded the Founder's answers: Q4 copy approved as drafted; Q6 the right-hand card with actions on both S04 and S05; Q2 noted as answered by D-37. The 27 design and lock items remain unconfirmed. | Founder, chat 2026-12-12. |
| v0.2 | 2026-12-12 | Added 6.1 (what the already-approved S05 studies settle for Q1, Q2, Q4, Q5, plus new Q6) and 6.2 (the first measured glass contrast worst case, 6.72:1 for ink; white fails). No register item confirmed; findings are evidence, not approval. | Arena 1 prepared. Q1 and Q5 are evidence from approved visuals; Q6 is a new open question. |
