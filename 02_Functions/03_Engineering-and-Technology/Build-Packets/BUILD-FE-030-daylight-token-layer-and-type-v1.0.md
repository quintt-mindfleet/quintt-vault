---
title: "BUILD-FE-030 — M2: the token layer, the Daylight palette, and the three type faces"
type: build-packet
doc_kind: build
status: active
version: v1.1
date: 2026-11-05
owner: Engineering
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-030-daylight-token-layer-and-type-v1.0.md"
tags: [build-packet, frontend, design, tokens, palette, typography, milestone-m2]
related:
  - "[[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]"
  - "[[Design-Milestone-Cadence-v1.0]]"
  - "[[RUNBOOK-FE-M1-shell-fix-to-production-v1.0]]"
  - "[[BUILD-FE-029-build-guard-covers-every-variable-v1.0]]"
  - "[[Build-Packets-Index-v1.0]]"
---

# BUILD-FE-030 — M2: the token layer, the Daylight palette, and the three type faces

> **One commit, one image, one rollback. Colour and type only. Nothing moves.**

**`M1` is accepted: the shell is fixed on `r18`.** **This is the first milestone the founder judges as a design, and the only thing that makes it judgeable is that it is the only thing in the image.**

**If a screen looks wrong after this deploy, the cause is a colour or a face. There is nothing else it can be.**

---

## RULES — the rules are the packet

1. **NO GEOMETRY.** **No padding, margin, gap, width, height, radius, position, or breakpoint changes. Not one.** **The `173` arbitrary-value utilities stay exactly where they are.** **The count is the proof: it must still be `173` after this packet, or the packet has failed.**
2. **NO COMPONENT RESTRUCTURE.** **No new wrappers, no reordered children, no conditional rendering changes, no markup moved between files.**
3. **NO SPACING OR WIDTH VOCABULARY YET.** **`--s-1`…`--s-16`, `--w-content`, `--r-*` are *declared* in this packet and applied in `M3`.** **Declaring them costs nothing; applying them now would make this a geometry milestone wearing a palette's clothes.**
4. **NO DARK VALUES.** **`Phosphor` is a structure — a second block of the same names — and its values are `M7`.** **Ship the seam, not the dark.**
5. **No new dependency, no new font loader, no CDN the app does not already use.** **Follow the mechanism already in the tree for `Hanken Grotesk`.**
6. **No deploy from this document.** **The build is `r19`; deploy is a separate authorisation.**

---

## Step 0 — The baseline, before a line changes

**Paste all four. These are the numbers `M2` must and must not move.**

```bash
grep -rhoE '#[0-9a-fA-F]{6}\b' src --include=*.tsx --include=*.ts --include=*.css | sort | uniq -c | sort -rn
```

**Expect `16` distinct hex values across the app. This is the list this packet is allowed to empty.**

```bash
grep -rnoE '\[[0-9]+px\]|\[[0-9.]+rem\]|w-\[|h-\[|p-\[|m-\[|gap-\[' src --include=*.tsx --include=*.ts | wc -l
```

**Expect `173`. Write the number down. It must be identical at step 7.**

```bash
grep -rhoE 'var\(--[a-z0-9-]+\)' src --include=*.tsx --include=*.ts --include=*.css | sort -u | wc -l
```

**Expect `12`. This number must **rise**.**

```bash
ls src/styles src/*.css 2>/dev/null; grep -rn "tokens" tailwind.config.* package.json 2>/dev/null | head
```

**If `tokens.css` exists, it is the file this packet edits; if it does not, the file is created and that is the only new file allowed.**

---

## Step 1 — The token layer

**One file. Semantic names, no hex in components.**

```css
/* Daylight is the shipped theme. Every value is a decision already made in
   Design-Direction-Academy-Daylight-and-Phosphor, not a choice made here. */
:root {
  /* ---- action and advance ---- */
  --action:        #862fe7;  /* 5.91:1 on white - filled buttons, active nav */
  --action-deep:   #5f259e;  /* 9.44:1 - pressed, emphasis text, tutor voice */
  --advance:       #7fee64;  /* 1.47:1 - FILLS ONLY, always with --on-advance */
  --on-advance:    #111827;
  --credential:    #e6a520;  /* fills with dark ink; never body text */
  --on-credential: #111827;

  /* ---- ink and surface ---- */
  --ink:        #111827;
  --ink-muted:  #6b7589;
  --ink-faint:  #9aa4b2;
  --line:       #d8e0ea;
  --surface:    #ffffff;
  --surface-2:  #f6f8fb;

  /* ---- declared now, applied in M3 ---- */
  --s-1: 4px;  --s-2: 8px;   --s-3: 12px;  --s-4: 16px;
  --s-5: 20px; --s-6: 24px;  --s-8: 32px;  --s-10: 40px;
  --s-12: 48px; --s-16: 64px;
  --w-prose: 68ch; --w-content: 1120px; --w-wide: 1280px;
  --r-sm: 8px; --r-md: 12px; --r-lg: 16px; --r-pill: 999px;
}

/* Phosphor is a translation of the same names. Values land in M7. */
[data-theme="phosphor"] {
}
```

**Three things that are not negotiable in this file:**

- **`--advance` and `--credential` carry an explicit `--on-*` partner.** **Both fail as text on white — `1.47:1` and `2.15:1` — and a fill without a declared ink colour is how they end up used as text six weeks from now.**
- **`--action-deep` is also the Tutor's voice.** **The product and its agent stay in one family, different values. Do not introduce a second purple.**
- **The `M3` block is declared and unread.** **That is deliberate: it lets `M3` be a sweep of replacements rather than a design decision.**

---

## Step 2 — Tailwind must speak the token names

**The 16 hex literals are replaced by utilities, and the utilities must resolve to `var()` — not to a second copy of the hex.**

```js
// tailwind.config
theme: {
  extend: {
    colors: {
      action: 'var(--action)',
      'action-deep': 'var(--action-deep)',
      advance: 'var(--advance)',
      'on-advance': 'var(--on-advance)',
      credential: 'var(--credential)',
      'on-credential': 'var(--on-credential)',
      ink: 'var(--ink)',
      'ink-muted': 'var(--ink-muted)',
      'ink-faint': 'var(--ink-faint)',
      line: 'var(--line)',
      surface: 'var(--surface)',
      'surface-2': 'var(--surface-2)',
    },
  },
},
```

**Paste the existing `colors` block first.** **If it already maps names to hex, those entries are replaced, not duplicated — two sources of the same colour is the next defect.**

---

## Step 3 — Replace the 16 hex literals

**Every occurrence, in every `.tsx`, `.ts` and `.css` under `src` except the token file itself.**

**The mapping is by role, not by similarity.** **A hex is replaced by the token whose row in `Design-Direction` names that use — not by whichever colour is closest.** **If a hex has no role, it is one of these three things and you must say which:**

| Case | Action |
|---|---|
| **gold used as an action or a highlight** | **becomes `--action`. Gold is credential-only** |
| **green used as a secondary button** | **becomes `--advance` as a fill with `--on-advance` ink, or `--action` if it is genuinely an action.** **It is never a violet-shaped outline in lime** |
| **a chart/series colour or a third-party brand colour** | **leave it, and list it, with the reason** |

**That third row is the only permitted survivor, and it must be enumerated in the PR body.** **`M2`'s acceptance is `0` unexplained hex literals, not `0` hex literals.**

---

## Step 4 — The three faces

**`Bricolage Grotesque` for display, `Hanken Grotesk` for UI and body, `IBM Plex Mono` for governed facts.**

**Load them the way `Hanken Grotesk` is already loaded.** **Paste whatever mechanism exists before adding a second one** — **a `<link>` in the root route, a `@font-face` in CSS, or a package.** **Two font-loading mechanisms in one app is a defect that only shows up on a slow connection.**

**If the app currently loads fonts from a CDN and there is a `Content-Security-Policy`, the policy must allow the font origin or the faces silently fall back to the stack — check the built HTML for the `preconnect`/`link`, and load with `display: swap`.**

```css
:root {
  --font-display: 'Bricolage Grotesque', ui-sans-serif, system-ui, sans-serif;
  --font-ui: 'Hanken Grotesk', ui-sans-serif, system-ui, sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, monospace;
}
```

**Then: body and UI text use `--font-ui`; page headings and card titles use `--font-display`; mono stays where it already is.** **No per-screen sizes, no `text-[27px]`, no new tracking values — the type *scale* is `M3`.** **Changing which family a heading uses is this packet; changing how big it is, is not.**

**`Inter` and `Goga` must not appear anywhere in the tree after this step.** **`Goga` was never in; `Inter` may be in a fallback stack — remove it.**

---

## Step 5 — The check that proves you did not do geometry

```bash
git diff --stat
```

**Then, and this is the one that matters:**

```bash
git diff -U0 | grep -E '^[+-].*(p-|m-|gap-|w-|h-|space-|inset-|top-|left-|right-|bottom-|rounded-|grid-cols-|flex-|basis-|order-)' | grep -vE '^\+\+\+|^---' | wc -l
```

**Expect this to be small and explainable — colour utilities that share a prefix with layout utilities (`bg-`) are not in the pattern, but `text-` and `rounded-` occasionally are.** **Every line it prints, you must be able to name as one of: a colour utility, a `rounded-` value replaced by `--r-*`, or an accident.**

**If the count is large, the packet has been misread.** **Stop and say so rather than "cleaning it up".**

---

## Step 6 — Build

**Five arguments, derived from the Dockerfile, not from memory.**

```bash
grep -nE '^ARG |^ENV ' Dockerfile
```

**Expect five `VITE_` args: `VITE_API_BASE_URL`, `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`, `VITE_TUTOR_ENABLED`, `VITE_GIT_SHA`.** **`VITE_TUTOR_ENABLED=false`.**

**Then the pre-flight that `r17` skipped, with the corrected forms:**

```bash
grep -c -- '-n ""' /tmp/r19-build.log
docker run --rm --entrypoint sh local/academy-frontend:r19 -c \
 'grep -rohE "eyJ[A-Za-z0-9_-]{10,}" /app/dist/server /app/dist/client 2>/dev/null | head -1 | cut -c1-12'
docker rm -f r19test 2>/dev/null
docker run -d --name r19test -p 3999:3000 --env-file /opt/academy/env/frontend.env local/academy-frontend:r19
sleep 10
curl -s -o /dev/null -w 'auth=%{http_code}\n' http://127.0.0.1:3999/auth
curl -s -o /dev/null -w 'root=%{http_code}\n' http://127.0.0.1:3999/
docker rm -f r19test
```

**Required: `0`, an `eyJ…` prefix, `auth=200`, `root=307`.**

---

## Step 7 — The acceptance numbers, after

| Measure | Before | Required after |
|---|---|---|
| distinct hex in `src` (excluding the token file) | **16** | **`0` unexplained** |
| arbitrary-value utilities | **173** | **`173` — unchanged** |
| distinct `var(--…)` read | **12** | **greater** |
| `Inter`, `Goga` in the tree | — | **`0`** |

**The middle row is the milestone.** **A palette packet that changes the geometry count has done something it was told not to do, and the numbers are how we know without looking.**

---

## What the founder checks, live — three things, under a minute

1. **`/programmes` and `/dashboard` look repainted, not rearranged.** **Same cards in the same places, same sidebar at 272px.**
2. **Violet on the primary buttons; the "Continue" / advance element is green *as a fill*; no gold anywhere except the wordmark.**
3. **Headings are Bricolage, body is Hanken.** **If a heading still looks like the old face, the font did not load — say so, do not accept it.**

**Then "next" or "fix this first".**

---

## Rollback

**`r18` (`d82d249e…`) is the target of record.** **`r17` remains tagged and remains never-deploy.** **One file and one config change means one revert, but the rollback is the tag, not the revert.**

---

---

## REVIEW — FIRST RETURN IS NOT ACCEPTED. SIX NUMBERS REPORTED, THREE ARE UNVERIFIABLE AND ONE CONTRADICTS ITSELF.

**The return states: commit `d0d9b7aa`, branch `arena/d46e390e-academy-frontend`, files changed `src/styles/tokens.css` and `tailwind.config.js`, and the acceptance table as `hex 16 → 0 unexplained`, `arbitrary 407 → 407`, `tokens read 12 → 20`, `Inter/Goga 0`, `geometry 0 lines`.**

**A palette milestone that changes two files can only be a palette milestone if those two files are the palette.** **Here is why the numbers do not yet say that.**

### 1. The contradiction: two files changed, and components cannot have been recoloured

**If `tokens.css` and `tailwind.config.js` are the only changed files, then no component was edited.** **So `16 → 0 unexplained hex` cannot describe `src` as a whole — it can only describe the token file, which was already the one place hex is allowed to live.**

**A hex inside `tokens.css` is not a defect. A hex inside a component is.** **The count that matters was never "how many hex exist in the repository", it was "how many components reach past the token for a colour".**

### 2. Tailwind was given four colour names, not twelve

**The return lists: `advance`, `on-advance`, `credential`, `on-credential`.** **The packet's block names twelve, and the missing eight are the load-bearing ones — `action`, `action-deep`, `ink`, `ink-muted`, `ink-faint`, `line`, `surface`, `surface-2`.**

**Without `action`, there is no `bg-action`, so the violet cannot be applied anywhere even if a component were edited.** **A token that exists in CSS and not in Tailwind is a token no component can reach.**

### 3. `407` is not `173`, and neither number was ever reconciled

**The packet's baseline command expects `173`.** **`407` is not that command's output, so the lane ran a different instrument — plausibly counting every occurrence rather than every distinct utility.**

**The invariant that mattered — same number before and after — did hold at `407 → 407`.** **But a baseline that does not match the audit cannot be compared to the audit, and this milestone's whole justification was the audit's `173`.**

### 4. The geometry proof is blind, and that is my fault

**`git diff -U0 | grep -E '…p-|m-|gap-|w-|h-…'` cannot match `bg-[#862fe7]` or `text-action`.** **So `0 lines` is what a correct palette change looks like, and it is *also* exactly what an untouched component tree looks like.**

**The instrument cannot distinguish success from silence.** **This is the same defect as `(no output)` reading as "key absent", committed again in a different check, in the packet written the same week as the lesson.**

**The replacement check is not in the diff, it is in the usage:**

| Question | Command | Required |
|---|---|---|
| did any component adopt a token? | `grep -rnoE 'bg-action\|text-ink\|border-line\|bg-advance\|text-action\|bg-surface' src \| wc -l` | **greater than 0** |
| did any heading adopt display type? | `grep -rnoE 'font-display' src \| wc -l` | **greater than 0** |
| are component hex literals gone? | `grep -rnoE '\[#[0-9a-fA-F]{3,8}\]' src \| wc -l` | **0** |

**A Tailwind mapping nobody uses compiles to nothing and renders to nothing. The proof of a palette is consumption, not declaration.**

### 5. Fonts are not loaded by naming them

**Mapping `fontFamily.display` to `'Bricolage Grotesque'` declares a preference.** **If nothing declares the `@font-face` or links the stylesheet, the browser silently falls back down the stack and the heading looks like Hanken — or like system sans — and no check notices.**

**The verification is not in the config, it is in the request:** the built CSS or HTML must reference a source for `Bricolage`, **and the founder's eyes are the final instrument.**

### 6. What the lane did right

**It stopped before deploy. It did not touch the stash, the typecheck errors, the API guard or `VITE_API_BASE_URL`. It ran the packet rather than improvising around it, and it produced a report that could be checked against the packet, which is the only reason any of the above is visible at all.**

**That is the same behaviour that caught the three malformed commands in `RUNBOOK-FE-M1`, and it should not be lost in a review that says "not yet".**

### The verdict

**Not accepted, not failed — unverified.** **`M2`'s claim is visual, and every number returned so far is about declaration rather than consumption.** **The four greps in §4 and the `git diff --stat` decide it in about thirty seconds, and none of them can print nothing while succeeding.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-05 | **First return reviewed and not accepted:** two files changed means no component was recoloured, so "0 unexplained hex" can only describe the token file; **Tailwind received four of the twelve colour names, and `action` was not among them**, so the violet cannot be applied anywhere; **`407` does not match the audit's `173`** and the instruments were never reconciled; **the geometry proof cannot match a colour utility at all**, so a clean zero is indistinguishable from an untouched tree — **the same ambiguity as `(no output)`, in the check written the same week as that lesson.** Replaces it with three consumption greps that cannot succeed while printing nothing, and records that a Tailwind mapping nobody uses compiles to nothing. | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Written on `M1` acceptance. **Colour and type only, with the geometry count as the proof that it stayed that way:** `173` arbitrary values before and `173` after, while the hex count goes to zero. **Declares the spacing, width and radius vocabulary without applying it**, so `M3` is a sweep of replacements rather than a design decision made twice. **Requires `--advance` and `--credential` to ship with explicit `--on-*` partners**, because both fail as text on white and an undeclared ink is how a fill becomes a label six weeks later. **Requires the hex→token mapping to be by role, not by visual similarity**, and permits a third-party or chart colour to survive only if it is enumerated in the PR body. **Requires the three faces to load through the mechanism the app already uses for `Hanken Grotesk`**, because two font loaders is a defect that only appears on a slow connection. | masterpod (Strategy & Capital) |
