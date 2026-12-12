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

No item is confirmed. This register has no approved content.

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
| D10 | Backgrounds | No plinth; containers transparent; UI overlaps the artwork; one image per room; learning screens use `common-backdrop.png`; Orbi support screens use `orbi-workspace.png` | Unconfirmed | |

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
| Q2 | Headshot source | Crop from `lumi-natural.png`, or a separate file | Open |
| Q3 | Lumi note behaviour | Static now (recommended in session, since Ask Lumi is not built), or interactive later | Open |
| Q4 | Copy per screen | Drafted and approved per screen | Open |
| Q5 | Career-pathways tab at S05 | Decide at S05 build time | Open |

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
