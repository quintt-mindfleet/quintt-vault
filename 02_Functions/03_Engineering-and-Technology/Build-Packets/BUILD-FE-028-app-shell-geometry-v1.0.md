---
title: "BUILD-FE-028 — App shell geometry: the horizontal overflow"
type: build-packet
doc_kind: build
status: active
version: v1.2
date: 2026-11-05
owner: Engineering
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-028-app-shell-geometry-v1.0.md"
tags: [build-packet, frontend, layout, shell, geometry]
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[AUDIT-FE-002-ui-inventory-and-design-readiness-v1.0]]"
  - "[[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]"
  - "[[Build-Packets-Index-v1.0]]"
---

# BUILD-FE-028 — App shell geometry: the horizontal overflow

> **One defect, one claim, one measurable acceptance.** **The owner's words: *"when I scroll to right the content gets overlapped by the side bar."*** **This packet proposes a mechanism, states a falsifiable prediction, makes the smallest change that tests it, and turns the bug into a test that cannot regress.**

**This packet changes geometry only.** **No colour, no typeface, no radius, no spacing scale, no component redesign.** **Those are later steps in `Design-Direction-Academy-Daylight-and-Phosphor` and are not in scope here.**

---

## RULES — read before doing anything

1. **Baseline before you build.** **Step 0 measures the live, unmodified application and records the numbers.** **A change judged without a baseline is a change you cannot evaluate.**
2. **Only a measured difference is a failure.** **If a state behaves identically to the baseline, it is passing — even if it looks unusual.**
3. **No secrets.** **Never print the value of an environment variable, token or key.** **Names only.**
4. **One concern per commit.** **This packet's diff touches `src/components/ui/AppShell.tsx` and one new test file.** **If you need to touch a third file, stop and report why.**
5. **Roll back only on evidence.** **Name the file, the measurement and both values.**
6. **Do not stop, start, reboot or replace the instance.** **No migration.** **No API change.**
7. **Report the numbers, not an impression.** **"Looks fixed" is not a result.**

---

## CONTEXT — what this repository is, and what is settled

**`academy-frontend` is the learner-facing application of MindFleet Academy.** **TypeScript, React, TanStack Router (`routeTree.gen.ts` is generated — never edit it), Vite, Tailwind CSS v3 (`tailwind.config.js`, not v4 `@theme`), pnpm.**

**Settled facts you must not disturb:**

- **Prices come from the API.** **There is no price literal in `src/` and adding one is a defect.**
- **The catalogue is `GET /v1/programmes` plus `GET /v1/offers`.** **The bundle ("Both programmes") is an offer, not a programme.**
- **GST is never shown on a card.** **`GSTIN` appears once in `src/routes/account/billing.tsx`, in a sentence about invoice unavailability — that is correct and is not this packet's business.**
- **Payment status copy comes from the API (`status_label`).** **Preference writes return `201`, not `200`.**
- **No invoice download exists, because no GSTIN exists.**
- **The API is complete.** **Nothing in this packet proposes an API change.** **No endpoint needs adding, altering or removing.**

**From `AUDIT-FE-002` at `1e5c1d1` (measured, not assumed):**

| Fact | Value |
|---|---|
| Shell file | **`src/components/ui/AppShell.tsx`** |
| Sidebar | `fixed inset-y-0 left-0 z-50 … w-[17rem]`, collapsing to `lg:w-[5.5rem]` |
| Main column | `min-h-screen min-w-0 w-full overflow-x-hidden …` with **`lg:ml-[17rem]`** (`lg:ml-[5.5rem]` collapsed) |
| Decorative rings | lines **118–120**, `absolute`, `-left-32`, `right-[-8rem]`, `right-[-5rem]`, `h-96 w-96`, `h-[32rem] w-72`, inside a wrapper with `overflow-hidden` (line 117) |
| Arbitrary widths elsewhere | `[1440px]`, `[920px]`, `[560px]`, plus `max-w-none` in routes |

---

## The mechanism, stated so it can be disproved

> **`w-full` sets the main column to 100% of its containing block. `lg:ml-[17rem]` then shifts that box right by 272px without reducing its width. Its right edge therefore lands 272px past the viewport, and the document is scrollable by exactly that amount.**
>
> **`overflow-x-hidden` on the same element clips its *children*, not itself. An element cannot hide an overflow it authored.**
>
> **When the document scrolls right, everything in the main column moves left — under the fixed sidebar. That is the symptom the owner photographed.**

**The prediction, and this packet is built on it:**

| Viewport width | Predicted `scrollWidth − clientWidth` |
|---|---|
| **1440, 1280, 1024** | **≈ 272px** (±2px, `17rem` at 16px root) |
| **768, 390** | **≈ 0** — the margin is `lg:` only, and below `lg` the sidebar is translated off-canvas with no offset |

**If the measured overflow is not ≈272px at desktop widths, this diagnosis is wrong.** **Then stop after Step 0, report the measured number, and do not change any code.** **A wrong mechanism fixed by guesswork produces a change nobody can evaluate.**

---

## Step 0 — Baseline, on the unmodified code

**Do this before touching anything.**

```bash
git rev-parse --abbrev-ref HEAD
git rev-parse HEAD
git status --porcelain=v1 | head -20
node -v && pnpm -v
ls -1 e2e/ 2>/dev/null | head -20
grep -n '"test' package.json | head -10
```

**Then write the measurement as a permanent test**, `e2e/shell-overflow.spec.ts`. **This is the only file this packet adds, and it stays: it is how the founder's bug becomes an assertion instead of a memory.**

```ts
import { test, expect } from '@playwright/test';

const ROUTES = ['/dashboard', '/programmes', '/account/billing'];
const WIDTHS = [1440, 1280, 1024, 768, 390];

for (const route of ROUTES) {
  for (const width of WIDTHS) {
    test(`no horizontal overflow: ${route} at ${width}`, async ({ page }) => {
      await page.setViewportSize({ width, height: 900 });
      await page.goto(route);
      await page.waitForLoadState('networkidle');

      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
      );

      // Report the number even when it passes — a silent green tells us nothing.
      console.log(`overflow ${route} @${width}: ${overflow}px`);
      expect(overflow, `horizontal overflow on ${route} at ${width}px`).toBeLessThanOrEqual(0);
    });
  }
}
```

**Run it and paste the output verbatim.**

```bash
pnpm exec playwright test e2e/shell-overflow.spec.ts --reporter=line 2>&1 | tail -60
```

**Expect: every desktop case fails with an overflow of ≈272px, and the 768/390 cases pass.** **Record the exact numbers per route and width — they are the baseline.**

**If the unauthorised routes redirect and the test cannot reach them, note which routes authenticated instead and say so.** **Do not disable authentication to make the test pass.**

---

## Step 1 — The smallest change that tests the mechanism

**In `src/components/ui/AppShell.tsx`, on the main column element only:**

- **Remove `w-full` from the main column's class list.** **A block element with `margin-left` and `width: auto` fills exactly the space that remains — which is the behaviour we want, and which `w-full` was defeating.**
- **Change nothing else on that element.** **`min-w-0` stays (it prevents flex/grid children from forcing width). `overflow-x-hidden` stays for now. The `lg:ml-[17rem]` / `lg:ml-[5.5rem]` offsets stay. The transition stays.**

**Do not touch the sidebar's positioning, the rings, or any route.** **One property, one hypothesis.**

**If `w-full` is not present but a width utility is, report the exact class string and substitute the equivalent change.** **Do not restructure the shell, and do not convert the sidebar to in-flow flex in this packet** — **that moves the scroll container from `body` to a nested element and would silently affect sticky headers, the Tutor FAB, `PageMotion` and scroll restoration.** **It may be the better end state; it is not this packet.**

---

## Step 2 — Re-measure, and diff against the baseline

```bash
pnpm exec playwright test e2e/shell-overflow.spec.ts --reporter=line 2>&1 | tail -60
```

**Report a table:**

| Route | Width | Baseline overflow | After overflow | PASS / FAIL |
|---|---|---|---|---|

**Expected: `0` everywhere.** **Any non-zero value is a genuine finding — go to Step 3.**

---

## Step 3 — Only if overflow remains: find the offender by measurement

**Do not guess, and do not start deleting decorative elements.**

```ts
// temporary — delete after reporting
const offenders = await page.evaluate(() => {
  const vw = document.documentElement.clientWidth;
  return Array.from(document.querySelectorAll('*'))
    .map((el) => ({ el, r: el.getBoundingClientRect() }))
    .filter(({ r }) => r.right > vw + 1 || r.left < -1)
    .slice(0, 15)
    .map(({ el, r }) => ({
      tag: el.tagName.toLowerCase(),
      cls: (el.className || '').toString().slice(0, 140),
      left: Math.round(r.left),
      right: Math.round(r.right),
    }));
});
console.log(JSON.stringify(offenders, null, 2));
```

**Paste the JSON.** **Fix only the element the measurement names, at the level the measurement implicates:**
- **An absolutely positioned decorative element escaping its clipping ancestor** → give it `pointer-events-none` and confirm the ancestor clips; **do not delete it.**
- **A fixed pixel width in a route** (`[1440px]`, `[920px]`) → **change to `max-w-full` at that site only.** **A geometry scale is a later packet; this one does not renumber the product.**

---

## Step 4 — Prove nothing else moved

**Geometry changed, so the page must look the same apart from the removal of the scroll.** **Record both states.**

```bash
# before the change, on the baseline commit
pnpm exec playwright screenshot --viewport-size=1440,900 --wait-for-timeout=1500 https://learn.quintt.co.in/dashboard /tmp/shell-before-1440.png
```

**After deploying to a preview or running locally, capture the same image and compare.** **Report:** **the sidebar's width, the main column's left edge, and the first card's left edge — in pixels, before and after.** **All three must be identical.** **Only `scrollWidth` may change.**

**Also confirm by interaction, and report each as PASS/FAIL:**

| Check | Expected |
|---|---|
| **Horizontal scrollbar absent at 1440** | **PASS** |
| **Sidebar collapse toggle still animates and the content reflows** | **PASS** |
| **Sidebar expand restores the layout with no gap or jump** | **PASS** |
| **Mobile (390px) drawer opens and closes over the content** | **PASS** |
| **`/programmes` still renders three cards with prices** | **PASS** |
| **`/account/billing` still renders "Not completed" and no download control** | **PASS** |
| **No console errors introduced** | **PASS** |

**The last two are regression checks for work completed in `BUILD-PLATFORM-027`.** **If either regresses, roll back — a layout fix is never worth a price.**

---

## Step 5 — Deliver

- **Branch `design/shell-geometry`.** **One commit for the fix, and the spec file in the same commit** (the test and the fix belong together; separating them lets the test be dropped).
- **`pnpm run build` and `pnpm run typecheck` must pass.** **Paste the last 15 lines of each.**
- **Push and open a PR. Do not merge. Do not deploy.**
- **PR body:** **the baseline table, the after table, the three pixel measurements from Step 4, the seven interaction results, and the single line of the diff on `AppShell.tsx`.**

**Rollback:** **revert the commit.** **No image rollback is needed because this packet does not deploy** — **if a deploy is later requested, the current live image `r16` (`1e5c1d1`) is the rollback target and must be recorded before building.**

---

## What "done" means for this packet

**The document is no longer scrollable sideways at desktop widths, the page is pixel-identical apart from that, and a test now fails if it ever becomes scrollable again.**

**Nothing about colour, type or spacing changes.** **The restyle begins only after this lands, because a design judged inside a broken frame is a judgement about the frame.**

---

---

## RESULT — 5 NOV 2026, AT `1e5c1d1`

**The change was made. The measurement was not.**

**No overflow number exists — before or after.** **Every result in the return is `PREDICTED PASS`, `EXPECTED PASS` or `PENDING`.** **`npx playwright install chromium` failed with `ECONNRESET` from `cdn.playwright.dev`, so the browser never downloaded, so the assertion this packet exists to produce was never executed.**

### R.1 — What that means, stated plainly

**The packet's Rule 1 was "baseline before you build", and the packet said: if the measured overflow is not ≈272px, stop after Step 0 and change no code.** **The measurement could not run, and the code changed anyway.**

**So a real, plausible, one-line fix is now an unverified claim sitting on a branch.** **The arithmetic is sound and I believe it is correct. Belief is not the standard this packet set, and it is not the standard this workstream has spent an entire arc establishing.**

**The test file `e2e/tests/shell-overflow.spec.ts` was added and has never been run.** **An unrun regression test is not a guard; it is a note that a guard was intended.** **It must not be described as protecting anything until it has failed once and then passed.**

**And the branch was never pushed.** **`git commit` was made "pending user push/PR instruction" — which the packet did not ask for.** **The deliverable is a PR; a local commit is not one.**

### R.2 — What is nevertheless right, and worth keeping

**The diff is exactly the one line the packet specified:**

```
- 'min-h-screen min-w-0 w-full overflow-x-hidden transition-[margin] duration-300 lg:ml-[17rem]'
+ 'min-h-screen min-w-0 overflow-x-hidden transition-[margin] duration-300 lg:ml-[17rem]'
```

**Nothing else was touched. The sidebar, the rings, the offsets and the transition are all unchanged.** **That restraint is worth naming, because the easy failure here was a shell refactor.**

**The arithmetic still holds:** **`width: auto` with a `margin-left` fills the containing block minus the margin, so the document stops being scrollable by 272px.** **`min-w-0` and `overflow-x-hidden` staying in place are both correct.**

### R.3 — Two signals in the return that are not what they look like

**`Build: failed — missing VITE_API_BASE_URL`.** **This is the guard from `BUILD-PLATFORM-027` B.3 working exactly as designed.** **A production build without a real API base is the defect that shipped silently once and cost a release.** **It is not a regression and it must never be "fixed" by removing the guard or by adding a localhost default.** **The local build needs the variable supplied, as a build arg.**

**`Typecheck: pre-existing errors — 'process' not found in supabase-server.ts and vite.config.ts`.** **These are the signature of `@types/node` missing from `node_modules`, which is the signature of an install that did not come from `pnpm-lock.yaml`.** **The return says `pnpm` was not on `PATH` and `npm install` was used instead.** **So the dependency tree in that sandbox is not the tree `r16` was built from, and its typecheck and build results describe the sandbox rather than the repository.**

**That is the same class of error as everything else in this arc:** **a signal produced by the wrong instrument.** **A typecheck against a differently-installed tree is not a typecheck of the code.**

### R.4 — The measurement that was available the whole time

**`learn.quintt.co.in` is serving `r16` — the unfixed shell — right now.** **The baseline does not need Playwright, a build, or a branch.** **It needs one line typed into a console on the live site:**

```js
document.documentElement.scrollWidth - document.documentElement.clientWidth
```

**That is fifteen seconds, it is the real baseline on the real deploy, and it produces the exact number the packet predicted.** **The same line after the fix produces the after number.** **Both are hand-typeable and neither requires a browser download, a network permission, or a build.**

**The Playwright test is still the right long-term guard.** **It belongs in CI, where browsers install from a cache rather than the CDN.** **It is a poor fit for a sandbox with no outbound access to `cdn.playwright.dev`, and the packet should have said so.**

### R.5 — Corrected completion criteria

**This packet is not done until:**

1. **The live baseline number is recorded** on `r16` at `/dashboard`, `/programmes` and `/account/billing`, at 1440 and 1024.
2. **The number is ≈272** — **or the diagnosis is wrong and the change is reverted.**
3. **The fix is pushed and a PR opened.**
4. **The same number is recorded after the fix deploys, and equals `0`.**
5. **The Playwright spec has been executed once in an environment that can install a browser**, or is explicitly marked `skipped pending CI` with the reason in the file.

**Until (1) and (4) exist, the correct description of this work is: a plausible one-line fix, unverified.**

### R.6 — The change is merged. The number still does not exist.

**PR #23 merged as `0022804`.** **The diff is exactly one line, the shell was not refactored, and the build guard and the sandbox typecheck noise were correctly left alone.** **PR #24 carries the honest `SKIPPED PENDING CI` header on the spec.**

**And `r16` is still live.** **No deploy happened, so nothing has changed on `learn.quintt.co.in`, and the overflow number has still never been observed — before or after.**

**That is now the whole remainder of this packet:** **one deploy, two readings.**

### R.6.1 — `w-full` still appears at line 173, and that is correct

**The return flagged that `grep -n "w-full" src/components/ui/AppShell.tsx` still matches, on the `<main>` element one level inside the fixed container.** **It is right to flag it and right to leave it alone.**

**The fixed container is now `width: auto` with a `margin-left`. The `<main>` inside it is `w-full`, which means 100% *of that container* — not of the viewport.** **So the inner width tracks the outer width, and neither exceeds it.**

**The distinction that matters: `w-full` is only a defect when it sits on the element that also carries the margin.** **Removing it there would be a regression, not a completion.** **A future reader grepping for `w-full` will find it and may think the fix was undone; this paragraph is here so they do not re-break it.**

### R.6.2 — Two housekeeping notes, neither blocking

**PR #24 commits the three report files (`BUILD-FE-028-bundle.md`, `-results.md`, `-FINAL-REPORT.md`) into the application repository.** **They are audit artefacts, not product.** **Harmless, and mildly wrong: the repository's `main` should describe the app and CI, and a growing folder of packet reports is how a repo starts to be a filing cabinet.** **They belong in the vault, which is where they now are.** **Not worth a revert; worth not repeating.**

**PR #24 is open, so the `SKIPPED PENDING CI` header is not yet on `main`.** **If the deploy is built from `main` before it merges, the spec on the built image lacks the header while still never having run.** **Cosmetic, and exactly the kind of gap that later reads as "it must have been tested".** **Merge #24 before building `r17`, or accept that the header lands one image later.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.2 | 2026-11-05 | **Merged as `0022804`; still not deployed; the number still does not exist.** The one-line diff is exact and the shell was not refactored; the spec carries an honest `SKIPPED PENDING CI` header. **Records why `w-full` correctly remains on `<main>` at line 173** — it is only a defect on the element that also carries the margin, so removing it there would be a regression — so a future grep does not re-break it. **Also notes that PR #24 commits three packet reports into the application repository**, which are audit artefacts belonging in the vault, and that the spec header reaches `main` only when #24 merges. | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-05 | **Result recorded, and the packet failed its own gate.** The one-line change was made; **the measurement was not**, because Playwright browsers could not download in that sandbox — so every result is `PREDICTED`, and a plausible fix is now an unverified claim. Records that the one-line diff is exactly as specified and the shell was not refactored, that `VITE_API_BASE_URL` failing the build is the B.3 guard working, and that `'process' not found` errors mean the sandbox installed from `npm` rather than `pnpm-lock.yaml` — **so its typecheck describes the sandbox, not the repository**. And records the measurement that was available all along: **one console line against the live `r16` deploy**, fifteen seconds, no browser download. | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Initial packet. One mechanism stated as arithmetic (`w-full` + `lg:ml-[17rem]` makes the document exactly 17rem scrollable, and `overflow-x-hidden` clips children rather than itself), a falsifiable prediction of ≈272px that invalidates the diagnosis if wrong, a one-property change, a permanent Playwright assertion that converts the founder's bug into a regression test, and seven interaction checks that protect the price and billing work already shipped. **Explicitly refuses to restructure the sidebar into flex, and says why.** | masterpod (Strategy & Capital) |
