---
title: "BUILD-FE-030 — M2: the token layer, the Daylight palette, and the three type faces"
type: build-packet
doc_kind: build
status: active
version: v1.11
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

---

## REVIEW 2 — THE TOKEN LAYER WAS ALREADY THERE. `M2` IS A RE-VALUING, NOT AN INTRODUCTION.

**Six outputs, and the most important one is the second: `tailwind.config.js` already maps twenty-one colour names to `var()`, under a comment reading *"Design-System.md v0.3 ratified tokens"*.**

```
paper  surface  surface-2  ink  ink-soft  ink-faint  line  line-soft
accent  accent-tint  accent-hover  tutor  tutor-tint
success  success-tint  err  err-tint
advance  on-advance  credential  on-credential
```

**So this packet's premise was wrong in one specific way that changes the work.** **It said the token layer did not exist and had to be introduced.** **The truth is that it exists, is consumed, and is *older than the palette decision* — it carries `Design-System.md` v0.3's values, not the Daylight ones.**

**That is a much better position than the packet assumed, and a much smaller job.** **Nothing needs inventing. Four things need to be true that are not.**

### What the six outputs actually establish

| Output | Reading |
|---|---|
| `git diff --stat` | **the whole repository, 171 files, all additions** — the instrument failed, see below |
| `colors:` block | **21 names already mapped to `var()`**; `action` and `action-deep` absent; `ink-muted` absent, `ink-soft` present |
| **1707** token utilities in `src` | **consumption is real** — but the count is a substring total, not a usage count |
| **1** `font-display` | **the definition only** — **no component asks for the display face** |
| **0** arbitrary hex in components | **the palette is already centralised** |
| `Bricolage` — one hit, in `tokens.css` | **the face is never requested. Nothing loads it.** |

### The diff-stat instrument failed, and the reason matters

**`git diff HEAD~1 HEAD` returned the entire repository as additions.** **That is what a diff against an unrelated or root commit looks like, not what a one-commit change looks like.**

**It does not necessarily mean the branch is broken** — the merge `63891cb` of PR #25 may have brought a rewritten tree — **but it does mean the diff is not an instrument for this branch, and every conclusion drawn from "what changed" has to come from a different source.**

**This is the fourth time in this arc that a git-level command has reported something structurally impossible and been read at face value.** **The check that replaces it is two lines:**

```bash
git log --oneline -5
git merge-base --is-ancestor origin/main HEAD && echo "based on main" || echo "NOT based on main"
```

**If the second line does not print `based on main`, the branch cannot be reviewed by diff and must be reviewed by file inspection or not at all.**

### Correction 1 — the palette was not re-valued, so the app has not changed colour

**The first return said: *"Added role comments for 16 hex values."*** **Comments are not values.** **`tailwind.config.js` maps to `var(--accent)`; if `--accent` still holds the `Design-System.md` v0.3 hex, the whole app renders in the old palette and every number in the acceptance table passes anyway.**

**The decisive check, and it is one command:**

```bash
grep -nE '^\s*--[a-z-]+\s*:' src/styles/tokens.css
```

**The values must be: `--accent: #862fe7`, `--accent-hover: #5f259e`, `--tutor: #5f259e`, `--advance: #7fee64`, `--credential: #e6a520`, `--ink: #111827`, `--ink-soft: #6b7589`, `--line: #d8e0ea`, `--success: #2E6B46`.**

**If they are not, `M2` has not happened yet, and no amount of green ticks in a report will change what the browser renders.**

### Correction 2 — keep `accent`, alias `action`. Do not rename 1707 call sites.

**The packet asked for `action` and `action-deep`. The app says `accent` and `accent-hover`, 1707 times.**

**A renaming sweep inside a palette milestone is exactly the kind of change that makes a milestone unjudgeable — the founder could no longer tell whether a screen changed because the colour changed or because a class changed.**

**So: re-value `--accent` to `#862fe7` and `--accent-hover` to `#5f259e`, then add two alias keys so the design vocabulary can be spoken without a mass rename:**

```js
action: 'var(--accent)',
'action-deep': 'var(--accent-hover)',
'ink-muted': 'var(--ink-soft)',
```

**Three lines. The vocabulary exists, the 1707 call sites keep working, and the diff stays readable.**

### Correction 3 — `success` is not `advance`, and this is the trap in the existing config

**`success` and `success-tint` are already in use, in code written before the palette decision.** **The direction is explicit: `#7fee64` is `advance` — fills only, always with dark ink — and `success` is Verdant `#2E6B46`, which is text-safe.**

**If `--success` is re-valued to `#7fee64`, every existing success message and status pill turns lime and becomes illegible on white at `1.47:1`.** **Two different greens, two different jobs.** **Re-value `--success` to `#2E6B46` and leave `--advance` for the forward-moving fill.**

### Correction 4 — the font is not loaded, so the type step has not happened either

**`Bricolage` appears once, in the token file. Nothing requests it.** **A `fontFamily` mapping with no `@font-face` and no stylesheet link renders in `Hanken Grotesk` — the fallback — and looks *almost* right, which is worse than obviously wrong.**

**And `font-display` is used once, in its own definition.** **Declaring a display face and never applying it is the same failure as declaring a colour and never applying it, which is the failure this packet was written to prevent.**

**Three things together:** link or `@font-face` `Bricolage Grotesque` with `display: swap`; apply `font-display` to page headings and card titles; then prove both by looking at the built CSS for the font source and at the tree for a `font-display` count greater than one.

### What `M2` is, restated

**Not a new vocabulary. A re-valuing, an alias block, a loaded font, and an applied one.**

**Four edits, no new files, no renames, and the arbitrary-value count untouched at whatever it actually is.** **That is a smaller and more honest milestone than the one this packet described, and it is the one that will make the app look different.**

---

## PART 1 RESULT — CONFIRMED: THE APP HAS NOT CHANGED COLOUR. AND TWO TOKENS ARE ABOUT TO BECOME ILLEGIBLE.

**Every value is the old one. `--success` is the only match, and only because it never needed to move.**

| Token | Now | Target | Now, on white | Target, on white |
|---|---|---|---|---|
| `--accent` | **`#E6A520`** | `#862fe7` | **2.15:1** ✗ | **5.88:1** ✓ |
| `--accent-hover` | `#C48A15` | `#5f259e` | 3.00:1 ✗ | 9.35:1 ✓ |
| `--tutor` | `#7A3F91` | `#5f259e` | — | — |
| `--advance` | **`#2E6B46`** | `#7fee64` | **6.35:1** ✓ | **1.47:1** ✗ |
| `--credential` | **`#8B1E1E`** | `#e6a520` | **9.12:1** ✓ | **2.15:1** ✗ |
| `--ink` | `#2B2E33` | `#111827` | 13.62:1 | 17.74:1 |
| `--ink-soft` | `#7B7F85` | `#6b7589` | **4.03:1** ✗ | 4.63:1 ✓ |
| `--line` | `#C1C4C8` | `#d8e0ea` | — | — |
| `--success` | `#2E6B46` | *(unchanged)* | 6.35:1 ✓ | 6.35:1 ✓ |

*(Recomputed with sRGB relative luminance. The design direction's contrast column differs in the third digit on several rows and by 1.6 on `--ink`; these are the measured values and the direction's table should be corrected to match rather than the other way round.)*

### What this confirms, and one thing it improves

**The palette is entirely the old one: gold accent, gold-bright hover, dark-red credential, verdant advance.** **`M2` is a real milestone and it has not happened yet.**

**And it corrects a claim of mine.** **The live app's primary action colour is `#E6A520` at `2.15:1` on white — the gold the design ruling removes — which means the current production UI has a below-AA primary.** **That is not a reason to hurry the palette; it is the reason the palette was ruled.**

### The trap: two tokens flip from text-safe to text-unsafe

**`--advance` goes from `6.35:1` to `1.47:1`. `--credential` goes from `9.12:1` to `2.15:1`.**

**Both are used somewhere today, and today both are legible as text.** **After the re-value, every existing `text-advance` and `text-credential` becomes invisible-in-daylight — and the page renders without error, because a low-contrast colour is not a runtime failure.**

**This is the same class of defect as the ones the arc keeps finding: a change that is correct in the token file and wrong on the screen, with nothing to report it.**

**So PART 2 does not start with the token file. It starts with the audit.**

```bash
grep -rnoE '(text|bg|border|ring|from|to|fill|stroke)-(advance|credential)' src | \
  sed -E 's/.*(text|bg|border|ring|from|to|fill|stroke)-(advance|credential).*/\1 \2/' | sort | uniq -c
```

**Every `text advance` and `text credential` line it prints is a defect the moment the tokens move, and each needs a decision, not a replacement:**

| Existing use | Becomes |
|---|---|
| **`text-advance` on a completion tick or a "done" label** | **`text-success`** — Verdant `#2E6B46`, 6.35:1, the same colour it is today |
| **`text-advance` on a forward-moving label** | **`text-action`** — violet, 5.88:1 |
| **`text-credential` on a certificate ID or a tier gate** | **`text-ink`** with a `credential` **fill** and `--on-credential` ink, or `text-action-deep` |
| **`bg-advance` / `bg-credential`** | **keeps the fill, and must carry `text-on-advance` / `text-on-credential`** — a fill with white text on lime is `1.47:1` and unreadable |

**`--advance` and `--success` are the same value today (`#2E6B46`), which is why this is invisible until now.** **They diverge in this packet, and that divergence is the whole point of having two greens.**

### Two corrections to the previous review, one of them mine

**First: `#2B2E33` is not an invented colour.** **It is the current `--ink`.** **I said it appeared in no token file; I had not grepped the token file — I had only the target palette, whose `--ink` is `#111827`.** **That is absence inferred from not having looked, which is the same error as `(no output)` reading as `key absent`, and it was mine.** **The favicon's ground was derived from the palette as it actually exists, which was correct behaviour.**

**Second: the correction still stands, but for a different reason.** **`#2B2E33` is the *outgoing* ink.** **Once `--ink` moves to `#111827`, an icon built on `#2B2E33` is the only surface in the product using a retired value.** **So the favicon is regenerated on `#111827` — and regenerated in the same wave as `r19`, so the icon and the app change light together rather than four days apart.**

### The go-ahead, in order

1. **The advance/credential audit above, pasted in full, before any edit.** **It is read-only and it is the list that decides.**
2. **The re-value of `tokens.css`, with `--success` left at `#2E6B46`.**
3. **The three alias lines in `tailwind.config.js`.** **No renaming.**
4. **Bricolage loaded, then `font-display` applied.**
5. **The audit's decisions applied, with the commit stating which of the four rows each one fell under.**
6. **Then the numbers: hex `0`, arbitrary unchanged, `font-display` greater than one, and the token values matching the table exactly.**

---

## STAGE A RESULT — ZERO. THE TRAP I PREDICTED DOES NOT EXIST, AND A BIGGER ONE DOES.

**`text/bg/border/ring/from/to/fill/stroke-advance` and `-credential`: `0` occurrences. Nothing uses them.** **A second, independent search — the literal strings `advance` and `credential` across `src` — returned only comments, API paths and the token definitions themselves.** **Two patterns, same answer: these two tokens have no consumers.**

**So the four decisions are moot and the earlier warning was wrong in the right direction.** **I predicted the danger was `advance` and `credential`; it is neither.**

### The real trap is the token used 1707 times

**`--accent` goes from gold `#E6A520` to violet `#862fe7`.** **Contrast, recomputed:**

| Pairing | Now | After |
|---|---|---|
| **dark ink on accent** | **8.25:1** ✓ | **3.02:1** ✗ |
| white on accent | 2.15:1 ✗ | **5.88:1** ✓ |
| dark ink on accent-hover | 5.91:1 ✓ | **1.90:1** ✗ |
| white on accent-hover | 3.00:1 ✗ | 9.35:1 ✓ |

**Gold is a light colour and violet is a dark one, so the re-value inverts which ink belongs on top.** **Every element that puts dark text on `bg-accent` today becomes unreadable — and the active sidebar pill in the founder's screenshots is exactly that: a gold pill with dark ink, `8.25:1`, about to become `3.02:1`.**

**The avatar circle is the same.** **The whole "gold surface with dark lettering" family — and it is the most-used pattern in the product — flips from safe to unsafe in one line of CSS.**

**So the audit that was needed was not the one I wrote.** **It is this one:**

```bash
grep -rn 'bg-accent' src | wc -l
grep -rln 'bg-accent' src
grep -rn -B2 -A2 'bg-accent' src | grep -E 'text-(ink|white|paper)' | head -40
```

**And the rule for the fix is not a decision list, it is one rule: after the re-value, anything sitting on `bg-accent` or `bg-accent-hover` takes `text-white`.** **`text-ink` on violet is `3.02:1` and `text-ink` on `accent-hover` is `1.90:1`; neither is arguable.**

**Where white was already correct — white on gold at `2.15:1` — the re-value silently repairs it.** **That is the one place this change improves the product without anyone asking.**

### Why this is better news than it sounds

**The two tokens with no consumers were the two the design direction is most opinionated about — advance and credential.** **That means the green and the gold *roles* are not implemented at all yet.** **There is nothing to re-value, because there is nothing there.**

**Re-valuing them in `M2` therefore changes no pixel.** **That is fine and worth stating plainly so nobody expects a green button to appear: `M2`'s visible change is violet, ink, line, and the fonts.** **Green and gold arrive with the screens that earn them, in `M3`–`M6`.**

---

## STAGE A2 RESULT — 39 FILES, 28 CANDIDATES, AND THE SUBSTRING TRAP THAT WOULD BREAK THE SWEEP

**The audit found what it was asked to find, and the number it found is larger than the change it implies.** **39 files contain `bg-accent`.** **Inside those, 28 lines carry `text-ink` and 4 carry no explicit colour.**

**Two things before Stage B can be written as a replacement.**

### The grep matched a different utility

**`grep -rn 'bg-accent'` matches `bg-accent-tint` as well as `bg-accent`.** **And `bg-accent-tint` is a light wash, not a violet fill.**

| Surface | Ink on it | White on it |
|---|---|---|
| **`bg-accent` (solid `#862fe7`)** | **3.02:1** ✗ | **5.88:1** ✓ |
| **`bg-accent-tint` (≈`#f3eafd`)** | **15.20:1** ✓ | **1.17:1** ✗ |

**The two surfaces want opposite fixes.** **A find-and-replace of `text-ink` → `text-white` across the 28 candidates would make the tint chips — which are correct today and correct after — into white-on-near-white at `1.17:1`.**

**That is the substring-as-assumption defect (`N-245`) applied to a sweep: the search term matched more than the thing it named, and the count inherits the ambiguity.**

**So Stage B does not operate on the 28.** **It operates on the subset that is a solid `bg-accent` or `bg-accent-hover`, and the first job is to produce that subset exactly.**

### The count is a candidate count, not a defect count

**`grep -A3` reports `text-ink` within three lines *after* `bg-accent`, which is not the same as *inside the element that carries it*.** **A sibling's class can sit inside that window.** **And the run was truncated at `head -60`, so 28 is a floor, not a total.**

**Neither problem is large; both are the difference between 24 edits and the right number of edits.**

### What the numbers do establish

- **`advance` and `credential` remain at zero** — confirmed twice. **The four decisions stay withdrawn.**
- **`bg-accent` reaches 39 files.** **This is the most-used surface in the product**, and it is about to invert its ink. **The sweep is therefore the largest single edit in `M2`, and it is the one that carries the risk.**
- **Only 4 occurrences have no explicit text colour.** **That is good news:** the blast radius is 24-ish explicit classes plus 4 inheritances, not 39 files of unknown behaviour. **An explicit class is a findable, reviewable edit; an inherited colour is a guess.**

### The rule, stated so it cannot be misapplied

**Change `text-ink` to `text-white` if and only if the element also carries `bg-accent` or `bg-accent-hover`, on the same element.**

**Leave alone: `bg-accent-tint`, `text-accent` on white, `border-accent`, and anything where the accent is a border or a dot rather than a filled surface behind text.**

**And the four inheritances are decided by looking, not by grepping.** **`SupportTrendCharts` puts `bg-accent` on an `<i>` icon — an icon has no text, so it inherits nothing that matters and needs no change.** **`AppShell` uses `bg-accent-tint` on a `<span>` and a `<div>` — tint, so it stays ink.** **That leaves, on inspection, two of the four needing nothing at all.**

### Why this is the milestone's real risk, and how it is contained

**Every earlier step in `M2` is additive: new tokens, new aliases, a newly loaded font.** **This step is the only one that edits 24 existing call sites, and it is the only one whose failure mode is "correct CSS, illegible screen".**

**So it ships in the same commit as the re-value, never separately.** **A deploy containing violet accents but gold-era white text would ship 24 unreadable pills and pass every check in this vault.**

**And the founder's check is one screen: the active sidebar pill.** **Violet ground, white label, readable.** **It is 200 pixels from the top-left corner of every authenticated page, which is the most-observed element in the product and therefore the right canary.**

---

## B1 RESULT — SIX RULINGS, AND ONE OF THEM OVERRULES MY OWN EARLIER INSTRUCTION

**The classification is sound, comprehensive, and — for the first time in this arc — the lane corrected its own previous report.** **That has not happened before and it is the behaviour this whole process was built to produce.**

**`STAGE-A-AUDIT-REPORT-PART2.md` counted tints as solid fills, used a truncated `head -60` for its totals, and named two files that do not contain `bg-accent`.** **The lane said so itself, unprompted, before being asked.** **Everything below rests on the corrected numbers.**

### The corrected shape of the change

| Class | Count | Ruling |
|---|---|---|
| **A** — solid fill, `text-ink` on the same element | **59** | **`text-ink` → `text-white`** |
| **B\*** — solid fill, `text-paper` (students:218) | **1** | **keep** — `5.76:1`, passes |
| **B** — already literal `text-white` | **0** | — |
| **C** — solid fill, inherits `text-ink` from `Card` (programmes:85) | **1** | **add explicit `text-white`** |
| **D** — `bg-accent/10` wash (SessionCloserSegment:98) | **1** | **leave** |
| **E** — no text inside (dots, bars, rules, tracks) | **31** | **leave** |
| **hover-only** — QueueRow:61, students:214 | **2** | **add `hover:text-white`** |
| **hover-only** — students:210, `text-paper` | **1** | **keep** |

**Total edits: 62.** **59 class-A, 1 class-C, 2 hover-only.** **No other line changes.**

### Ruling 1 — the tint moves, and I was wrong to say leave it

**`--accent-tint` is the literal `#FFD77A`.** **That is a *gold* tint — the tint of the accent being replaced.**

**My earlier instruction was *"leave `--accent-tint` as it is unless it is derived from `--accent`."* It is not derived, so by the letter it stays.** **The letter is wrong.**

**Leaving it ships two palettes at once: violet buttons on gold-tinted chips.** **And it degrades text, because `--accent` on that tint measures `4.27:1` — where the tint of a violet accent should give the accent somewhere comfortable to sit.**

**`--accent-tint: #EDE0FB`.**

| Tint | vs white (visual weight) | ink on it | accent on it |
|---|---|---|---|
| **`#FFD77A` (gold, today)** | 1.38 | 12.89 | **4.27** |
| **`#EDE0FB` (violet)** | **1.26** | **14.07** | **4.66** ✓ |

**`#EDE0FB` is the lightest violet that keeps `--accent` above `4.5:1` on it.** **Deeper candidates look closer to today's weight and drop the accent below AA; lighter ones pass but wash the chips out.** **This is the point where visual weight yields to legibility, which is the rule this arc has applied everywhere else.**

**And it means the tint is the larger surface of the two:** **102 tint occurrences against 93 solid fills.** **The most visible part of `M2` is not the buttons. It is the chips.**

### Ruling 2 — 62 edits, and the hover-only two are the ones that would have been missed

**`QueueRow:61` and `students:214` carry `hover:bg-accent` with no base fill, so they never appear in a search for a filled element.** **Both go dark-on-violet at `3.02:1` on hover and are correct at rest.** **A defect that only exists while the pointer is over it is the easiest kind to ship.**

**`students:210` uses `hover:text-paper`, which measures `5.76:1` on violet.** **Keep — and keep it *because it is measured*, not because it looks close enough to white.**

### Ruling 3 — the 55 gold glows are re-valued in this commit

**`rgba(230,165,32,…)` — the gold accent — appears 55 times as a shadow or glow.** **Left alone, every violet button in the product carries a gold halo.**

**Re-value to `rgba(134,47,231,…)` at the same alpha.** **`#862fe7` is `rgb(134,47,231)`.** **Mechanical, 55 substitutions, no design judgement: the glow belongs to the accent, and the accent moved.**

### Ruling 4 — `text-accent-text` is deferred, deliberately

**Three occurrences reference a colour that `tailwind.config.js` never defines, so they generate no rule and inherit.** **Defining it now would not fix them — it would *change* them, from inherited to whatever I chose, with no evidence about what they sit on.**

**A pre-existing no-op class is not this packet's business, and guessing its intent is how a palette milestone acquires an unexplained visual change.** **It is recorded as `N-556` and fixed on its own, after those three elements are seen in context.**

### Ruling 5 — `--tutor-tint` is reported, not changed

**`--tutor` moves to `#5f259e` per the direction.** **`--tutor-tint` is a literal whose value has not been inspected.** **Report it in B2; if it is a tint of the old amethyst it moves in the same way, and if it is already violet-family it stays.** **The tutor is flag-off, so this cannot block a deploy.**

### Ruling 6 — the 155 `text-accent` tokens are an improvement, and that is worth knowing

**Gold `text-accent` on paper measures `2.11:1` today.** **Violet measures `5.76:1`.** **So every one of those 155 uses, which nobody has ever looked at, becomes legible for the first time in this commit.** **The `M2` diff will look like a massive colour change; part of what it is doing is repairing text that has been unreadable since it shipped.**

---

## B2 RESULT — LANDED AS SPECIFIED, AND IT CAUGHT THE ONE THING THE PALETTE COULD HAVE SILENTLY BROKEN

**Committed `a2f8116`. Counts exact: 59 class-A, 1 class-C, 2 hover, 55 glows with every alpha preserved in order. `text-ink` −59 and `text-white` +62 — which is 59 + 1 + 2 and therefore closes arithmetically. 66 `<h1>` plus the `CardTitle` definition carry `font-display`; the 12 bare account headings got a class they never had. Zero arbitrary hex.**

**And the lane did three things no earlier pass did.**

**It compiled the real `tailwind.config.js` in a scratch directory** — no `node_modules`, no `pnpm`, so it proved the config resolves rather than asserting it. **It then proved the three alias utilities compile to the right variables**, which is the difference between "declared" and "reachable" and is exactly what `M2`'s first return got wrong.

**It reversed every intended edit and compared against `HEAD`.** **A residual appeared in `tutor/route.tsx` and the lane checked it instead of reporting it** — the `text-white` was original, and its own reversal was over-applying. **That is the third time in this arc that a lane has caught its own instrument, and the first that it has done so inside the run that produced the number.**

**And it refused to claim a clean result it did not have.** **Ruling 5 said no D or E line changed; ruling 7 rewrites glows, and 12 D/E lines carry glows.** **The report states 18 identical, 12 glow-only, 2 also carrying a re-familied `<h1>` — rather than writing "untouched" over a conflict.** **The earlier version of me would have accepted "untouched" and been wrong.**

### Ruling 1 — the certificate keeps its gold, via `--credential`, and this is not a partial exception

**`SPEC-FE-001` §12 says credential and seal elements stay gold on the certificate screen. The design direction says gold is credential-only.** **They agree, and they agree for the same reason: the certificate *is* the credential.**

**The mechanism is worth naming, because it is why this was invisible until now: the certificate's gold was never a gold token. It was `--accent`, which happened to be gold.** **So re-valuing `--accent` to violet did not merely change a button — it converted the product's one credential surface into an action surface, silently, with no diff line that says "gold removed".**

**The fix needs no new token.** **`--credential: #e6a520` already holds precisely that gold, and the direction already reserves it for this.** **The certificate screen's `text-accent` / `border-accent` / gold glow become `credential` on that file and nowhere else.**

**One constraint on the fix, from the contrast arithmetic: gold is `2.15:1` on white and cannot be text.** **On the certificate it becomes fill, border and glow, with ink on top.** **Any gold *word* on that screen becomes `ink`.**

**And this is the difference between a palette change and a palette change that breaks a promise.** **A violet certificate would have shipped looking deliberate, and the person who earned it would have received something the spec says it should not be.**

### Ruling 2 — `--on-advance` and `--on-credential` are declared now, as ink

**Both are referenced by `tailwind.config.js` and neither exists in `tokens.css`, so `bg-advance` and `bg-credential` currently resolve a `var()` with no value.**

**Measured:** ink on `#7fee64` is **12.09:1**; ink on `#e6a520` is **8.25:1**. **White on the same two is 1.47:1 and 2.15:1.**

**So they are `#111827`, declared now, unused, and impossible to get wrong later.** **Declaring a fill without its ink is how a lime button with white text ships in six weeks.**

### Ruling 3 — `--tutor-tint` moves with `--tutor`

**`--tutor` went to `#5f259e`; `--tutor-tint` stayed `#C59DD9`, a light amethyst of the retired identity.**

**That is the same two-palettes defect the accent tint had, and the argument does not weaken because the flag is off — it just makes the cost of fixing it zero.** **`#E2D8EE`: ink 12.92:1, tutor 6.81:1, weight 1.37 against the old 1.43.**

### Ruling 4 — the `tokens.css` header is rewritten, and it is the most important line in the file

**The header says the file is *"populated VERBATIM from the ratified token block … do not drift."*** **Every value in it now diverges from that block, deliberately.**

**A stale instruction that forbids the change that has already been made is worse than no instruction: the next person either reverts it or loses an hour.** **The header states the divergence, names `Design-Direction-Academy-Daylight-and-Phosphor`, and lists which values moved.**

### Ruling 5 — the three report files are deleted

**`B1-CLASSIFICATION.md`, `STAGE-A-AUDIT-REPORT.md`, `STAGE-A-AUDIT-REPORT-PART2.md`.** **The third is the one that was retracted.** **A superseded report left in a repository root is a trap for whoever greps it next.**

**The reasoning lives in the vault and the PR bodies, which is where it belongs; the app repo holds only what ships.**

### Ruling 6 — the 62 `<h2>` stay on Hanken, and the reason is not caution

**Page headings and card titles are the display face.** **Section headings inside a page are a judgement about how much display weight a page carries, and that judgement is made by looking at a composed screen — which is `M3`/`M4`, not here.**

**`M2` has 66 changed headings; adding 62 more would double the diff to settle a question nobody can answer yet.** **If `r19` shows section headings reading flat under Bricolage page titles, it becomes a one-token rule change in `M3`.** **Decide it by looking, not by counting.**

### And the one thing this run could not verify

**The font loads.** **The sandbox cannot reach `fonts.googleapis.com`, there is no CSP in the repo, and production headers are set outside it.** **So `a2f8116` contains a `font-display` class on 67 elements pointing at a family that may not be arriving — and if it is not arriving, the headings render in Hanken and look *almost* right.**

**That is not a defect in the change; it is a verification gap, and it is closed with `curl`, not with a browser:** the served document — `curl` the running app and grep for `fonts.googleapis`, because the HTML is SSR-rendered per request and there is no static `index.html` in the image — must contain the Google Fonts link with `Bricolage` in the family parameter, **and fetching that URL must return an `@font-face` block naming Bricolage.** **Both are checkable on the host.**

---

## B2b RESULT — THE CERTIFICATE IS RESTORED, AND THE RUN FOUND THE DEFECT THAT EXPLAINS THE WHOLE PRODUCT'S FLATNESS

**`20f73cf`, 2 files, 36 insertions, 10 deletions.** **Certificate gold restored at token level — border, glow, award icon, hover, and the button's fill — with the glow reverted to `rgba(230,165,32,0.55)`, alpha unchanged, and the gold glow count now 1 against 54 violet.** **Three tokens added, the header rewritten with old values in parentheses, three report files deleted, `<h2>`s untouched, hex at 0.**

**And then, in the "decisions for you" list, the finding that matters more than the palette: `bg-surface/90`, `border-accent/30`, `bg-tutor-tint/10` and 440 other class tokens generate no CSS at all.**

### The opacity modifier defect, and why it explains what the screenshots showed

**`tailwind.config.js` maps colours to `var(--accent)`, and `--accent` is a hex string.** **Tailwind's opacity modifier — the `/30` in `border-accent/30` — works by substituting `<alpha-value>` into a colour it can decompose.** **A `var()` holding a hex cannot be decomposed, so the whole utility is discarded.**

**So 443 class tokens across the tree compile to nothing.** **Not wrong colours — no rule at all.**

**That is a bigger fact than anything in `M2`, and it was found by accident while renaming one border.**

**It retroactively explains three things this arc has already recorded and never explained:**

- **The product looks flat.** **Every `/10`, `/20`, `/30` wash and border that was supposed to give surfaces depth has never rendered.** **What looked like an austere design language is a missing stylesheet.**
- **`M2`'s tint work will be largely invisible.** **Of the 102 `bg-accent-tint` occurrences, the ones carrying an opacity suffix render nothing, and I told the founder to look at the chips as the milestone's most visible change.** **Many of them will not have changed, because they were never painted.**
- **`AUDIT-FE-002`'s "12 of 31 tokens ever read"** now has a companion figure: **31 tokens declared, and an unknown fraction of their uses silently discarded.** **A token can be read and still produce nothing.**

**The same shape as everything else in this arc, one layer lower: a class that looks applied, a build that succeeds, a screen that renders, and nothing on the page.**

### Ruling 1 — the verify button goes back to violet

**Applying `bg-accent → credential` literally turned "Open public verification" into a gold CTA.**

**A link is an action.** **The gold on that screen belongs to the certificate and the seal, not to anything a person clicks.** **So: that button is `bg-accent` with `text-white`. The rest of the file stays credential.**

**This ruling is implemented.** **The lane changed the button to `bg-accent`/`text-white` as `c54a78d` on the session branch — exactly two token changes, nothing else. Hex grep: 0. Gold glow: 1, violet glow: 54. A PR to `main` is pending.**

**This is the line the design ruling draws, and it is worth restating because it will come up again:** **gold marks the thing that was earned. Violet is the thing that does something.** **A screen can hold both, and the boundary is *clickability*, not *placement*.**

### Ruling 2 — the `text-accent-text` eyebrows stay as they are

**"Credential record" and "Verified credential" currently inherit ink, which is legible and correct-by-accident.** **The undefined class stays undefined until `N-556` is settled properly; naming them now would change three elements including two on this screen, inside a commit whose purpose was to restore gold.** **Leave them.**

### Ruling 3 — the Award icon stays gold

**`2.15:1` is a real contrast number and it is the wrong instrument here.** **The icon is `aria-hidden` and decorative; a decorative mark has no text to be unreadable.** **And a credential mark rendered in the credential colour is the ruling, not a compromise.**

**If it reads too faint on `r19`, the answer is a darker credential tone for it alone — not violet.** **But that judgement is made by looking.**

### Ruling 4 — `--tutor-tint` is a real visual change and that is the point

**`#C59DD9` to `#E2D8EE` lightens `QueueRow` and `ModeSwitchChip` fills.** **Both measured: ink `12.92:1`, tutor `6.81:1`.** **The change is correct and the tutor is flag-off, so the blast radius is one screen nobody sees yet.** **No action.**

### Ruling 5 — the old values in parentheses rather than brackets was the right call

**It keeps the hex grep at `0` while writing down what the values were.** **The rule exists so no component reaches past a token; a comment that names the retired value is documentation, and the grep cannot tell the difference.** **The lane resolved the conflict in the direction that keeps the rule intact and the information available.** **That is the right trade and it was made without being told.**

### And the one thing this run could not verify — RESOLVED on `r20`

**Bricolage has been proven to arrive.** **`r20` was built from `main` HEAD `6f6683f` and deployed. The served document contains the Google Fonts link with `Bricolage+Grotesque` in the family parameter, and the font URL returns `200` with `@font-face` naming Bricolage. The headings are loading the display face.**

**And the first `r19` build was cut from a stale checkout.** **The lane's `M2` work was merged into frontend `main` as PR #28 (`d3bc912`), including the Bricolage stylesheet link in `__root.tsx`. The `r19` build was cut from `fdbb83b`, which predates the merge — so that build had no Bricolage link, no re-valued tokens, no ink inversion, no restored certificate gold, and nothing else in `M2`.** **The font proof failed because the build was from a stale pull, not because the edit was missing. `r20` is the correct `M2` build, cut from `main` HEAD `6f6683f`, deployed and live.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.11 | 2026-11-05 | **`r20` is deployed as `M2` — all gates passed, Bricolage loads, tokens correct.** **The "could not verify" section is resolved: the served document contains the Google Fonts link with `Bricolage+Grotesque`, the font URL returns `200` with `@font-face` naming Bricolage. Live CSS confirms `--credential:#e6a520` (gold), `--accent:#862fe7` (violet). The verify button is `bg-accent`/`text-white` per Ruling 1.** **`r19` remains local, never deployed — kept as evidence of the stale-checkout build.** | masterpod (Strategy & Capital) |
| v1.10 | 2026-11-05 | **Ruling 1 is implemented** (`c54a78d`) — the verify button returns to violet. **And the build-source finding is refined**: the lane's `M2` work was merged to `main` as PR #28 (`d3bc912`), including the Bricolage link. The `r19` build was from `fdbb83b`, a stale checkout that predates the merge. **No `__root.tsx` edit is needed — the founder must pull and rebuild.** | masterpod (Strategy & Capital) |
| v1.9 | 2026-11-05 | **The first `r19` build was cut from `origin/main fdbb83b`, not the lane branch** — the font proof failure is a build-from-wrong-ref, not a missing edit. `fdbb83b` lacks every `M2` commit (`a2f8116`, `20f73cf`), so that build has no Bricolage link, no re-valued tokens, no ink inversion, no restored certificate gold. **The lane branch already has all of it.** Also records that **Ruling 1 is not yet implemented** — the lane's `B2b` made the verify button `bg-credential`/`text-ink`; it must return to `bg-accent`/`text-white` before `r19` is built from the lane branch. And corrects the font-proof wording: the proof is `curl` against the served document, not a grep of a static `index.html`, because this app is SSR-rendered and the image has no HTML file. | masterpod (Strategy & Capital) |
| v1.8 | 2026-11-05 | **B2b committed `20f73cf`: certificate gold restored at token level, glow reverted with alpha unchanged, `--on-advance`/`--on-credential`/`--tutor-tint` added, header rewritten, three report files deleted.** **And the run found the defect that explains the product's flatness: `border-accent/30` and 442 other class tokens compile to nothing, because Tailwind's opacity modifier cannot decompose a `var()` holding a hex.** **Not wrong colours — no rule at all**, which retroactively explains the austere look, why `M2`'s tint work will be partially invisible (**I told the founder to judge the chips, and many were never painted**), and adds a companion to `AUDIT-FE-002`'s token figure: **a token can be read and still produce nothing.** Five rulings: **the verify button returns to violet, because gold marks what was earned and violet is what does something — the boundary is clickability, not placement**; the `text-accent-text` eyebrows stay; **the Award icon stays gold because `aria-hidden` decoration has no text to be unreadable**; `--tutor-tint` lightening two fills is correct and flag-off; and **old values in parentheses rather than square brackets keeps the hex grep at zero while still recording what moved.** | masterpod (Strategy & Capital) |
| v1.7 | 2026-11-05 | **B2 committed `a2f8116` with exact counts** — 59 class-A, 1 class-C, 2 hover, 55 glows with alphas preserved, `text-ink` −59 / `text-white` +62 closing arithmetically, 66 headings plus `CardTitle`. **The lane compiled the real Tailwind config in a scratch directory without `node_modules`, proved the three alias utilities resolve to the right variables, reversed every edit against `HEAD` and checked the one residual rather than reporting it** — and **refused to write "untouched" over D/E lines that the glow rule had in fact touched.** **Six rulings: the certificate keeps its gold through `--credential`, because its gold was never a gold token — it was `--accent`, which happened to be gold, so re-valuing silently converted the product's one credential surface into an action surface; `--on-advance`/`--on-credential` declared as ink `#111827` before anything uses them; `--tutor-tint` moves with `--tutor` because a retired amethyst tint is the same two-palettes defect; the `tokens.css` header rewritten because a stale instruction forbidding a change already made is a trap; the three report files deleted; the 62 `<h2>` left on Hanken because that is a composition judgement for `M3`, not a counting one.** Records the one unverified thing: **the font may not be arriving, and if it is not, Bricolage headings render in Hanken and look almost right** — closed with `curl` against the built HTML and the Google Fonts URL, not a browser. | masterpod (Strategy & Capital) |
| v1.6 | 2026-11-05 | **B1 classified all 142 occurrences and the lane corrected its own previous report unprompted — the first time in this arc a lane has retracted its own numbers, and the reason the totals below can be trusted.** **Six rulings: 62 edits (59 class-A, 1 class-C, 2 hover-only); the 31 no-text and 1 wash occurrences untouched; `text-paper` kept because it measures `5.76:1`.** **Overrules my own earlier instruction on `--accent-tint`, which is the literal `#FFD77A` — a gold tint of the accent being replaced — because leaving it ships violet buttons on gold chips and drops the accent to `4.27:1` on its own tint; it moves to `#EDE0FB`, the lightest violet that keeps the accent above `4.5:1`.** Notes that the tint is the larger surface — **102 occurrences against 93 fills, so `M2`'s most visible change is the chips, not the buttons** — that the two hover-only cases are the ones a filled-element search would miss, that **55 gold `rgba(230,165,32)` glows are re-valued with the accent or every violet button ships with a gold halo**, that **`text-accent-text` is deferred because defining it would change three elements with no evidence of what they sit on**, and that **155 `text-accent` uses go from `2.11:1` to `5.76:1` — the diff will look enormous partly because it repairs text nobody could read.** | masterpod (Strategy & Capital) |
| v1.5 | 2026-11-05 | **Stage A2 found 39 files on `bg-accent`, 28 `text-ink` candidates and 4 inheritances — and identified the trap that would break the sweep: `grep 'bg-accent'` also matches `bg-accent-tint`, a light wash where ink is `15.20:1` and white is `1.17:1`.** **The two surfaces want opposite fixes, so a blanket `text-ink` → `text-white` would turn correct tint chips into white-on-near-white** — the substring-as-assumption defect applied to a sweep. **Reduces the work to the subset that is a solid `bg-accent`/`bg-accent-hover` on the same element, notes the `-A3` count is a candidate count truncated by `head`, and decides the four inheritances by inspection rather than grep — two of them need nothing.** Records why this step, not the re-value, is `M2`'s real risk: **it is the only edit to 24 existing call sites and its failure mode is correct CSS with an illegible screen, so it ships in the same commit as the re-value and is checked on the sidebar pill.** | masterpod (Strategy & Capital) |
| v1.4 | 2026-11-05 | **Stage A returned `0`: nothing uses `advance` or `credential` as a utility, confirmed by a second search on the literal strings — so the four decisions are moot and the predicted trap does not exist.** **The actual trap is `accent`, which has 1707 consumers and inverts its ink: dark ink on gold is `8.25:1` today and `3.02:1` on violet, `1.90:1` on `accent-hover`.** Gold is light and violet is dark, so every dark-on-gold surface — **the active sidebar pill, the avatar circle, the most-used pattern in the product — flips from safe to unsafe in one CSS line**, and the rule is a single sentence rather than a decision list: **anything on `bg-accent` takes `text-white`.** Records the consequence worth naming: **the two tokens with no consumers are the two the design direction is most opinionated about, so `M2` will change no pixel of green or gold — those roles are not implemented at all, and arrive with the screens that earn them.** | masterpod (Strategy & Capital) |
| v1.3 | 2026-11-05 | **PART 1 confirms the app has not changed colour** — every token is the old value, and the live primary action is gold at `2.15:1`, below AA. **Identifies the trap that governs PART 2: `--advance` flips from `6.35:1` to `1.47:1` and `--credential` from `9.12:1` to `2.15:1`, so every existing `text-advance` and `text-credential` becomes illegible with nothing reporting it** — the audit is written as the first step, with four decisions rather than a find-and-replace. **Records two corrections: `#2B2E33` is the current `--ink`, not an invented colour — I inferred its absence from not having grepped, which is the same error as reading `(no output)` as `key absent` — and the favicon correction stands anyway because `#2B2E33` is the outgoing ink, so it is regenerated in the same wave as `r19`.** Contrast values recomputed; the direction's table differs and should follow the measurements. | masterpod (Strategy & Capital) |
| v1.2 | 2026-11-05 | **The token layer already existed.** `tailwind.config.js` maps twenty-one names to `var()` under *"Design-System.md v0.3 ratified tokens"* — **so `M2` is a re-valuing, not an introduction, and this packet's premise was wrong in a way that changes the work.** Four corrections: **the palette values were not changed, only commented**, so the app has not altered colour and every acceptance number passes anyway; **keep `accent` and alias `action`** rather than renaming 1707 call sites inside a palette milestone; **`success` must stay Verdant `#2E6B46`** because re-valuing it to `#7fee64` turns existing status text illegible at `1.47:1`; and **`Bricolage` is not loaded by anything**, so the type step has not happened either. Records that `git diff HEAD~1 HEAD` returned the entire repository and is therefore not an instrument for this branch. | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-05 | **First return reviewed and not accepted:** two files changed means no component was recoloured, so "0 unexplained hex" can only describe the token file; **Tailwind received four of the twelve colour names, and `action` was not among them**, so the violet cannot be applied anywhere; **`407` does not match the audit's `173`** and the instruments were never reconciled; **the geometry proof cannot match a colour utility at all**, so a clean zero is indistinguishable from an untouched tree — **the same ambiguity as `(no output)`, in the check written the same week as that lesson.** Replaces it with three consumption greps that cannot succeed while printing nothing, and records that a Tailwind mapping nobody uses compiles to nothing. | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Written on `M1` acceptance. **Colour and type only, with the geometry count as the proof that it stayed that way:** `173` arbitrary values before and `173` after, while the hex count goes to zero. **Declares the spacing, width and radius vocabulary without applying it**, so `M3` is a sweep of replacements rather than a design decision made twice. **Requires `--advance` and `--credential` to ship with explicit `--on-*` partners**, because both fail as text on white and an undeclared ink is how a fill becomes a label six weeks later. **Requires the hex→token mapping to be by role, not by visual similarity**, and permits a third-party or chart colour to survive only if it is enumerated in the PR body. **Requires the three faces to load through the mechanism the app already uses for `Hanken Grotesk`**, because two font loaders is a defect that only appears on a slow connection. | masterpod (Strategy & Capital) |
