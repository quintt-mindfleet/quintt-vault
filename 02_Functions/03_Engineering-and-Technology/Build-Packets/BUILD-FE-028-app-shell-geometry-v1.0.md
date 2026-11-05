---
title: "BUILD-FE-028 — App shell geometry: the horizontal overflow"
type: build-packet
doc_kind: build
status: active
version: v1.0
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

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-05 | Initial packet. One mechanism stated as arithmetic (`w-full` + `lg:ml-[17rem]` makes the document exactly 17rem scrollable, and `overflow-x-hidden` clips children rather than itself), a falsifiable prediction of ≈272px that invalidates the diagnosis if wrong, a one-property change, a permanent Playwright assertion that converts the founder's bug into a regression test, and seven interaction checks that protect the price and billing work already shipped. **Explicitly refuses to restructure the sidebar into flex, and says why.** | masterpod (Strategy & Capital) |
