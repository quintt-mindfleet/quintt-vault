---
title: "BUILD-FE-032 — 443 class tokens that compile to nothing"
type: build-packet
doc_kind: build
status: active
version: v1.0
date: 2026-11-05
owner: Engineering
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-032-opacity-modifiers-compile-to-nothing-v1.0.md"
tags: [build-packet, frontend, design, tailwind, defect]
related:
  - "[[BUILD-FE-030-daylight-token-layer-and-type-v1.0]]"
  - "[[Design-Milestone-Cadence-v1.0]]"
  - "[[AUDIT-FE-002-ui-inventory-and-design-readiness-v1.0]]"
  - "[[Build-Packets-Index-v1.0]]"
---

# BUILD-FE-032 — 443 class tokens that compile to nothing

> **`border-accent/30` has never rendered.** **Neither has `bg-surface/90`, `bg-tutor-tint/10`, or the other 440.** **They are not the wrong colour. They are not CSS at all.**

**Found by accident during `BUILD-FE-030` B2b, while renaming one border on one screen.** **It is larger than anything in `M2` and it cannot wait for `M3`, because `M3` is the milestone that judges whether the screens "breathe evenly" — and a third of the depth that was designed to make them breathe has never existed.**

---

## THE DEFECT

**`tailwind.config.js`:**

```js
accent: 'var(--accent)',
```

**`tokens.css`:**

```css
--accent: #862fe7;
```

**A Tailwind opacity modifier works by injecting the alpha into a colour it can decompose.** **`bg-accent/30` is compiled as *"this colour at 30% alpha"*, and Tailwind emits it by rewriting the colour into `rgb(134 47 231 / 0.3)`.**

**It cannot rewrite `var(--accent)`.** **A `var()` is opaque to the compiler — it is a string it cannot take apart, and the value is only known at render time.**

**So the utility is dropped.** **No error, no warning, no invalid CSS: the class simply produces nothing.**

**This is the cleanest example in the arc of a failure with no instrument.** **The build succeeds, the page renders, the class is in the source, the designer's intent is written down, and the pixel does not change.**

---

## RULES

1. **Two representations, one machine check.** **No design decision in this packet.** **The values must not change; only how they are expressed.**
2. **Every existing solid utility keeps working.** **`bg-accent`, `text-ink`, `border-line` must render identically after.**
3. **Any place that reads `var(--accent)` directly — inline styles, hand-written CSS — must still resolve.** **This is the constraint that decides the shape of the fix.**
4. **No component edits.** **If a `.tsx` file must change, stop and say why.**
5. **No deploy from this document.**

---

## THE FIX — channel tokens beside the hex, with a guard

**Tailwind's documented form for a `var()` colour with working opacity modifiers:**

```js
accent: 'rgb(var(--accent-rgb) / <alpha-value>)',
```

**Which requires the token to be channels, not a hex:**

```css
--accent-rgb: 134 47 231;
```

**The alternative — replacing the hex entirely with channels — breaks every direct `var(--accent)` read, which is why it is not the recommendation here.** **`--accent` stays a hex so anything reading it keeps working.**

**So each moved colour gains a partner, in the same block, in this order:**

```css
--accent:        #862fe7;   /* solid use: var(--accent) */
--accent-rgb:    134 47 231;  /* tailwind: rgb(var(--accent-rgb) / <alpha-value>) */
```

**This is two representations of one fact — exactly the defect I have spent this arc warning about — and it is acceptable here for one reason only: the pair is verified by a script, not by discipline.**

### The guard, and it is the point of the packet

```js
// scripts/check-token-pairs.cjs
// Every --x that has a --x-rgb partner must agree. A mismatch means somebody
// edited one and not the other, and the failure is a colour that renders two ways
// depending on whether an opacity modifier was used.
```

**It parses `tokens.css`, and for each `--x: #rrggbb` with a `--x-rgb` sibling, recomputes the channels and exits non-zero on any mismatch.** **It also reports every `--x-rgb` with no hex partner, and vice versa.**

**Wire it into `pnpm run check` or the equivalent, and state where.**

**A guard that only runs when someone remembers is a comment.** **State the command, so it can be run on its own.**

---

## STEP 0 — Measure before touching anything

**The before-numbers decide whether the after-numbers mean anything.**

```bash
grep -rnoE '[-:](bg|text|border|ring|from|to|fill|stroke)-[a-z0-9-]+/[0-9]{1,3}\b' src | wc -l
```

**Expect approximately `443`. Record it exactly.**

```bash
grep -rnoE '[-:](bg|text|border|ring|from|to)-[a-z0-9-]+/[0-9]{1,3}\b' src | \
  sed -E 's/.*-[a-z0-9-]+\/[0-9]{1,3}.*//' >/dev/null; \
  grep -rhoE '(bg|text|border|ring|from|to|fill|stroke)-[a-z0-9-]+/[0-9]{1,3}' src | \
  cut -d/ -f1 | sort | uniq -c | sort -rn
```

**This lists which colours are affected and how often.** **It tells you whether the defect is spread evenly or concentrated in a few families — and that determines whether the visual change is a texture across the product or a lurch on six screens.**

```bash
npx tailwindcss -i src/styles/globals.css -o /tmp/before.css 2>/dev/null; wc -c /tmp/before.css
```

**Record the byte size.** **It is about to grow, and by how much is the measure of what has been missing.**

---

## STEP 1 — Add the channel partners

**Every colour in `tailwind.config.js` that is used with an opacity modifier, and no others.** **Find them from step 0's list.**

**Do not add channels for colours that are never used with an alpha.** **A partner nobody reads is a second fact to keep true for no reason — and the guard cannot tell an unused pair from a needed one.**

**Report the exact list added.**

---

## STEP 2 — Point Tailwind at the channels

```js
colors: {
  accent: 'rgb(var(--accent-rgb) / <alpha-value>)',
  'accent-tint': 'rgb(var(--accent-tint-rgb) / <alpha-value>)',
  // ... only the ones from step 1
  // everything else keeps its plain var() form
  ink: 'var(--ink)',
}
```

**Mixed forms in one `colors` block is correct here and should be commented as deliberate:** **a colour gains a channel partner when it is used with an alpha, and keeps its hex form when it is not.** **The comment matters — the next person will otherwise "tidy" the inconsistency and reintroduce the bug.**

---

## STEP 3 — Prove it, four ways

```bash
npx tailwindcss -i src/styles/globals.css -o /tmp/after.css 2>/dev/null
wc -c /tmp/before.css /tmp/after.css
grep -c 'rgb(var(--accent-rgb)' /tmp/after.css
grep -oE '\.border-accent\\/30[^}]*}' /tmp/after.css
```

| Check | Required |
|---|---|
| `after.css` is larger | **yes — the delta is the measure of what was missing** |
| `.border-accent\/30` produces a rule | **printed, containing `rgb(134 47 231 / 0.3)`** |
| a solid `.bg-accent` rule | **printed, and unchanged in colour** |
| `scripts/check-token-pairs.cjs` | **exit `0`** |

**And the negative control:** **deliberately change one `--x-rgb` by one digit and confirm the guard exits non-zero.** **A guard nobody has seen fail is a guard nobody has tested** — **`BUILD-FE-029` made this a rule; it applies to every guard.**

---

## STEP 4 — Report

- **the exact `443`-ish count from step 0, and the per-colour breakdown**
- **the before/after CSS byte sizes**
- **the channel list added**
- **the four checks above, pasted**
- **`git diff --stat`** — **it should touch `tokens.css`, `tailwind.config.js`, the guard script, and nothing else**
- **confirmation that no `.tsx` changed**

---

## R23 DEPLOYED — SHADOW FIX + ENJOYING CONTENT

**`r23` is deployed and live.** **Build sha `a398db8`. Image `09f9be32…`. Rollback is `r22`.**

**The shadow fix worked.** **`.shadow-ds-shadow` is present in the live CSS. The old arbitrary shadow rules are gone (0). `.bg-surface/80` and `.border-accent/30` still emit.**

**The engaging content is live.** **The `/programmes` SSR returns "Programmes" heading and "Every price is shown in full." Card facts, badges, icons, and the "Start now" button are in the markup.**

**Test note:** **3 tests time out at the repo default 5s under arm64 emulation (observed times 1.2–7.2s). They pass with `--testTimeout=20000`. Not a code failure — the default-timeout claim did not reproduce in the emulated builder.**

**Still open:** **`text-accent-text` 99 uses across 36 files, no rule. `bg-surface/92` in `AppShell.tsx` no rule. The eyebrow "Programme catalogue" still repeats "Programmes" and uses the undefined `text-accent-text`.**

---

## FOLLOW-UP — THE SHADOW WAS ALSO SILENTLY BROKEN

**The opacity repair (r22) was necessary but not sufficient.** **The cards on `/programmes` still looked flat because they were using `shadow-[var(--shadow)]` — an arbitrary-value Tailwind class pointing to a CSS variable.** **Tailwind cannot decompose `var()` inside arbitrary values for the shadow utilities, so the designed shadow never rendered. No error, no warning, no CSS, no visual change.**

**This is a different code path from the opacity modifiers, but the same class of silent failure.** **The opacity modifiers fail because Tailwind can't inject alpha into a `var()`. The shadow fails because the arbitrary value `shadow-[var(--shadow)]` doesn't generate the expected `box-shadow` rule.** **Both are `var()`-opaque to the compiler; both are dropped without a trace.**

**Fix:** **`shadow-[var(--shadow)]` → `shadow-ds-shadow` in `card.tsx` and `TutorFAB.tsx`. The designed shadow now renders on every Card in the app (used in 20 files). The FAB shadow changes too.**

**The lane also implemented engaging content for `/programmes`** — card facts (duration, lesson count, strand count), outcomes as a checklist, badges (level, "2 free lessons", "Certificate on completion"), icons (Clock, BookOpen, Layers, Check), heading change ("Programmes" with no number, "Every price is shown in full", "Start now" button for live programmes). Commit a398db8, 3 files, +97 −13. No `.tsx` beyond these three.

**Still open:** **`text-accent-text` is used 99 times across 36 files and has no rule — not 3 sites as previously noted. The lane's count is more comprehensive.** **`bg-surface/92` in `AppShell.tsx` still generates no rule.**

## WHAT THE FOUNDER CHECKS, LIVE

**One screen, two things:**

1. **A card that previously looked flat now has a tinted surface or a visible hairline where one was designed.** **`/programmes` is the right screen — it has the most cards.**
2. **Nothing has become garish.** **A third of the product's depth arriving at once is the largest visual change in this arc; if it reads as "too much", the alphas were tuned for surfaces that were never painted, and the tuning is now a decision rather than an inheritance.**

---

## WHY THIS CANNOT WAIT FOR `M3`

**`M3`'s acceptance is "the same screens, breathing evenly; no card narrower than its neighbour; nothing clips".**

**"Breathing" is partly spacing and partly depth.** **Judging geometry on a product missing a third of its surfaces means the geometry gets tuned against a look that will change the moment the depth arrives.**

**So this ships between `M2` and `M3`, on its own tag, with its own rollback.** **It is not a milestone; it is a repair that has to happen before one.**

---

## M2.5 RESULT — 495 OCCURRENCES, 97 OF 98 TOKENS REPAIRED, ONE RESIDUAL

**The lane counted 495 opacity-modified class occurrences across 98 distinct tokens — not 443.** **The earlier figure came from a narrower name list. The 495 is the number to use.**

**14 channel partners added** — paper, surface, surface-2, ink, line-soft, accent, accent-tint, tutor, tutor-tint, success, success-tint, err, err-tint, credential. The other 7 hex tokens have no partner because they never take an alpha: ink-soft, ink-faint, line, accent-hover, advance, on-advance, on-credential.

**Guard: `scripts/check-token-pairs.cjs`, wired as `npm run check:tokens`.** **It fails on a channel triplet that doesn't match its hex, a channel token with no hex partner, and a `rgb(var(--x-rgb))` reference in the config with no matching token. Hex tokens without a partner are reported but don't fail.** **The guard caught one false positive during development — the config comment quoted the syntax, so the check was updated to ignore comments.** **Negative control (changing `--accent-rgb` from 231 to 232) exited 1 with `MISMATCH --accent: hex #862fe7 is rgb(134 47 231) but --accent-rgb is 134 47 232`. Orphan control (removing the `--accent` hex) exited 1 with `orphan channel token --accent-rgb has no hex partner`.**

**Four checks passed.** **`after.css` is 100,837 bytes against `before.css` at 87,243 — a delta of +13,594 bytes (+15.6%), the CSS that was missing.** **`.border-accent/30` now emits `border-color:rgb(var(--accent-rgb) / 0.3)`. Solid `.bg-accent` is unchanged in colour. The guard exits 0.**

**97 of 98 tokens now have a rule.** **The one still missing is `bg-surface/92` in `src/components/ui/AppShell.tsx:128`. Tailwind's default opacity scale has no 92, so it generates nothing, and channel tokens don't fix it. Fixing it means changing the component or the opacity scale — outside this scope. This is a pre-existing defect, not introduced by M2.5.**

**No `.tsx` file changed. Hex grep: 0. The stash, `VITE_API_BASE_URL`, typecheck errors, and the build guard were not touched.**

**Stale comment in `src/styles/globals.css`:** it says `tokens.css` is "the verbatim ratified token source." That is no longer true. Not changed in this commit.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.3 | 2026-11-05 | **`r23` is deployed — shadow fix + engaging content live.** **`.shadow-ds-shadow` present in live CSS. Old arbitrary shadow rules: 0. `/programmes` SSR returns "Programmes" heading and "Every price is shown in full."** **Test note: 3 tests time out at the default 5s under arm64 emulation (1.2–7.2s observed). They pass with `--testTimeout=20000`. Not a code failure.** **Still open: `text-accent-text` 99 uses across 36 files. `bg-surface/92` no rule. Eyebrow repeats "Programmes" and uses undefined `text-accent-text`.** | masterpod (Strategy & Capital) |
| v1.2 | 2026-11-05 | **Shadow was also silently broken.** **The M2.5 opacity repair was necessary but not sufficient — the cards on `/programmes` still looked flat because `shadow-[var(--shadow)]` never rendered. Tailwind cannot decompose `var()` inside arbitrary values for shadow utilities. Same class of silent failure, different code path.** **Fix: `shadow-[var(--shadow)]` → `shadow-ds-shadow` in `card.tsx` and `TutorFAB.tsx`. The designed shadow now renders on every Card (used in 20 files).** **The lane also implemented engaging content for `/programmes`: card facts, badges, icons, heading change, "Start now" button. Commit a398db8, 3 files, +97 −13.** **Still open: `text-accent-text` used 99 times across 36 files (not 3 sites as previously noted). `bg-surface/92` in `AppShell.tsx` still generates no rule.** | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-05 | **M2.5 deployed as `r22`.** **495 occurrences across 98 distinct tokens. 14 channel partners added. Guard script wired. 97 of 98 tokens now emit. One residual: `bg-surface/92`.** | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Written within the hour of `BUILD-FE-030` B2b finding 443 class tokens that compile to nothing. **Tailwind cannot apply an opacity modifier to a `var()` holding a hex, so every `border-accent/30`, `bg-surface/90` and `bg-tutor-tint/10` is discarded silently — no error, no invalid CSS, no rule.** **The fix is channel tokens beside the hex, because replacing the hex outright would break every direct `var()` read**, and the two representations are made acceptable by **a guard script that exits non-zero when a hex and its channel partner disagree** — with the guard itself shown failing before passing. **Explains what this retroactively explains:** the product's austere flatness, why `M2`'s tint work will be partly invisible, and that **`AUDIT-FE-002`'s "12 of 31 tokens read" now has a companion — a token can be read and still produce nothing.** Placed between `M2` and `M3` because **geometry tuned against missing depth is geometry tuned twice.** | masterpod (Strategy & Capital) |
