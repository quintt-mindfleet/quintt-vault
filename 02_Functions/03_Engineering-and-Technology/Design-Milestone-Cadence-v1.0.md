---
title: "Design Milestone Cadence — frontend deployment ladder"
type: decision-record
doc_kind: deployment-cadence
status: active
version: v1.0
date: 2026-11-05
owner: Founder
decision_maker: "Founder (AG)"
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Design-Milestone-Cadence-v1.0.md"
tags: [design, frontend, deployment, cadence, milestones]
related:
  - "[[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]"
  - "[[BUILD-FE-028-app-shell-geometry-v1.0]]"
  - "[[AUDIT-FE-002-ui-inventory-and-design-readiness-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
---

# Design Milestone Cadence — frontend deployment ladder

> **Ruling: the frontend design work ships in milestones, not in one restyle.** **Every milestone is a deploy the founder can open on `learn.quintt.co.in` and judge, with a rollback image already recorded and one manual check per milestone rather than a checklist.**

---

## 1. The tooling split, and why it exists

**Two environments, two jobs, and the boundary is where the last packet failed.**

| Environment | Does | Cannot do |
|---|---|---|
| **Arena (authoring)** | writes the packets, edits code, opens PRs, reads code and evidence | **cannot deploy, cannot install a Playwright browser, cannot measure a live page** |
| **VSCode on the founder's machine** | **builds, tags images, deploys, runs Playwright, measures the live app** | — |
| **CI (when it exists)** | **Playwright from a cached browser** | not yet wired |

**`BUILD-FE-028` proved the boundary the hard way:** **it asked Arena to measure a browser, Arena could not download one, and the change shipped unverified.** **So measurement moves to VSCode and CI, and Arena stops writing packets that require a browser.**

**Practical consequence for every packet from now on:** **a packet may say *what* to measure and *what number proves it*, but it must not assume the measuring happens in the lane.** **Where a measurement needs a browser, the packet names the VSCode step and the number, and the founder runs it.**

---

## 2. The ladder

**Seven milestones.** **Each one is one deploy, one rollback tag, and one thing for the founder to look at.** **No milestone bundles a palette change with a layout change — if a milestone looks wrong, we must know which half was wrong.**

| # | Image | What ships | What the founder checks, live | Rollback |
|---|---|---|---|---|
| **M1** | `r17` | **the shell fix only** — `w-full` removed | **no horizontal scrollbar on `/dashboard`; nothing slides under the sidebar; the page looks otherwise identical to `r16`** | `r16` |
| **M2** | `r18` | **token layer + Daylight palette + type faces** — colour and type only, **no geometry, no layout, no component restructure** | **violet actions, green "Continue", gold nowhere except the logo; Bricolage headings; nothing has moved position** | `r17` |
| **M3** | `r19` | **geometry sweep** — the 173 arbitrary values replaced by the scale | **the same screens, breathing evenly; no card narrower than its neighbour; nothing clips** | `r18` |
| **M4** | `r20` | **`/programmes` restyled** — the reference screen | **three cards, three prices, one violet, one green, one gold-free card; the offer card says "Offer unavailable" only when offers fail** | `r19` |
| **M5** | `r21` | **dashboard restyled** | **the screen from the screenshot, restyled; active course card, progress, coming-soon band** | `r20` |
| **M6** | `r22` | **remaining authenticated screens** — My Learning, lesson, account ×3 | **each screen once, at the milestone, not drip-fed** | `r21` |
| **M7** | `r23` | **Phosphor (dark)** — palette translation only, geometry untouched | **the toggle works; every screen is the Daylight screen in a different light, not a different product** | `r22` |

**The order is not arbitrary.** **M1 before M2 because a restyle judged in a broken frame judges the frame.** **M2 before M3 because colour is reversible in one file and geometry is not.** **M3 before M4 because the reference screen should be built on the scale, not then re-scaled.** **M7 last because dark is the easiest thing to get wrong and the cheapest to defer.**

---

## 3. What each milestone deploy must carry

**Four things, every time, before the founder is asked to look:**

1. **A recorded rollback target** — the current image tag, its image id, and the SHA `/health` or `/build.json` reports. **Written down before the build, not after.**
2. **`/build.json` stamped with its own commit.** **If it reports the previous SHA, the deploy did not land.**
3. **A baseline diff, not an assertion.** **Every route in the milestone checked against the previous image's behaviour. A state that behaves identically is passing, even if it looks unusual.**
4. **One number or one sentence the founder can confirm in under a minute.** **Not a checklist.**

**And the standing rules, unchanged:** **no migration, no Caddy change, no instance restart, keep the previous two images tagged, and never roll back on a check the baseline also fails.**

---

## 4. What the founder does at each milestone

**Three things, in this order, and no more:**

1. **Open the app and look at the one screen the milestone names.**
2. **If something is wrong, say what looks wrong — a sentence is enough.** **Do not diagnose it; that is what the next packet is for.**
3. **Say "next" or "fix this first".**

**That is the whole gate.** **A milestone is not accepted by a test suite; it is accepted by the founder looking at it.** **The tests exist so the founder never has to look at the same defect twice.**

---

## 5. Where the measurement lives now

| Measurement | Where | Why |
|---|---|---|
| **horizontal overflow** | **VSCode, `npx playwright test`, or the console one-liner** | **needs a browser** |
| **screenshots before/after** | **VSCode, `npx playwright screenshot`** | **needs a browser** |
| **grep assertions** (no price literal, no arbitrary values, token usage) | **Arena or VSCode — either** | **reads files** |
| **`/build.json` SHA** | **`curl`** | **no browser** |
| **route status codes and redirect locations** | **`curl`** | **no browser** |
| **rendered price, rendered label, rendered card count** | **the founder's eyes** | **the only instrument that has ever caught the real defects** |

**The last row is the important one.** **Every genuine defect in the platform arc was found by a person looking at a page, not by a check: the missing third card, the `GST` on a card, the price mismatch.** **The checks existed to stop the same defect returning; they never found one first.**

---

## 6. Open question this document does not answer

**Whether `M2` ships the palette across all screens at once or only on one screen first.** **All at once is honest — one commit, one rollback — and it makes the milestone worth looking at.** **One screen at a time is safer and produces a half-violet product for a week.** **Recommendation: all at once, because the palette is a single file and the rollback is a single tag.** **This is the first thing to settle when M1 lands.**

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-05 | Initial cadence. Seven milestones, each one deploy with its own rollback tag, ordered so that frame precedes colour, colour precedes geometry, and dark comes last. Records the tooling split forced by `BUILD-FE-028` — **Arena authors, VSCode measures, and no packet may assume a browser exists in the lane** — and the four things every milestone deploy must carry. States that a milestone is accepted by the founder looking at one screen, not by a suite, on the evidence that every real defect in this arc was found by a person looking. | masterpod (Strategy & Capital) |
