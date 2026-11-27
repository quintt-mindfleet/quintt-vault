---
title: "BUILD-FE-011 — the shell: stop the watermark, use the width, apply the palette"
type: sop
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-frontend
changes_repository: true
estimated_minutes: 240
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-011-shell-and-palette-v1.0.md"
tags: [build-packet, frontend, design-system, palette, wcag, governance, opencode]
related:
  - "[[AI-Governance-Experience-v1.0]]"
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
---

# BUILD-FE-011 — the shell: stop the watermark, use the width, apply the palette

Track B, steps **B0 and B1**. One repository, `academy-frontend`, one branch, one PR.

This is the packet that makes the product stop looking unfinished. It is **not** the redesign — the catalogue, the lesson experience and the governance diagrams are B2, B3 and B4. This is the seven defects measured on the live dashboard on 30 October, plus the one thing none of them are: **the palette is now specified and has never been applied.**

## What the live dashboard actually does wrong

Measured on `https://learn.quintt.co.in/dashboard`, 30 October:

| # | Defect | Severity |
|---|---|---|
| **D-1** | The watermark "Q" loop **renders above the content layer** — it sits on top of cards and CTAs, and degrades the contrast of whatever lands under it | **Fix first.** This is a layering bug, not a taste call |
| **D-2** | About **400 px of dead space** to the right of the main column on a desktop viewport | High |
| **D-3** | Three identical padlocked tiles occupy the largest block on the page | High |
| **D-4** | The identity card spends prime space on a single letter | Medium |
| **D-5** | A **4 px** progress bar at 20% with no milestone, no label, no next step | Medium |
| **D-6** | **Twelve** sidebar items rendered for a learner role | Medium |
| **D-7** | **Zero governance artefacts on the page** — in a governance programme | *The strategic one; B4 owns it* |

This packet takes **D-1 through D-6** and B0. B1 is the whole reason to do it: a visitor who cannot read the CTA because a decorative letter is on top of it has formed an opinion before the curriculum gets a chance.

## RULES

1. **One step per turn.** Run it, paste the output, stop.
2. **`academy-frontend` only.** Do not touch `academy-platform`, `academy-api`, `academy-tutor` or `academy-infra`. Step 1 checks this rather than trusting it.
3. **The design system is read-only.** `03_Verticals/02_Academy/Archive/Legacy-Reference/05_Design/Design-System.md` v0.3 is vault-governed and marked read-only in `AGENTS.md`. **Do not edit it.** The two missing values become frontend tokens and are recorded in the vault — this is tracked as `N-78`.
4. **No behaviour change.** This is presentation. If a fix requires an API change, **stop** — that is a different packet and it collides with R-1.
5. **No new dependency** without saying so first. A motion library is a B6 decision, not a B1 one.
6. **Stop on conflict.** Do not redesign a component that the packet did not name.
7. **Screenshot every step.** Before and after, the same viewport. A visual change that is not visible in a screenshot did not happen.

## The palette, and the three rules that are not negotiable

Measured with the WCAG relative-luminance formula, against the official Quintuple palette:

| Colour | on `#fff` | on Platinum 50 | white on it | Platinum 900 on it |
|---|---|---|---|---|
| Platinum 900 `#2b2e33` | 13.62 ✅ | 12.59 ✅ | — | — |
| Amethyst 500 `#9b6fc4` | 3.84 ⚠️ | 3.55 ⚠️ | 3.84 ⚠️ | 3.55 ⚠️ |
| Topaz 500 `#e6a520` | **2.15 ❌** | **1.99 ❌** | **2.15 ❌** | **6.34 ✅** |
| Verdant 500 `#5da87a` | **2.86 ❌** | **2.64 ❌** | **2.86 ❌** | 4.77 ✅ |
| Crimson 500 `#c74d4d` | 4.57 ✅ | 4.22 ⚠️ | 4.57 ✅ | **2.98 ❌** |
| Signal blue `#3b82f6` | 3.68 ⚠️ | 3.40 ⚠️ | 3.68 ⚠️ | 3.70 ⚠️ |

1. **Topaz is a fill, never a text colour.** 2.15:1 fails even the 3:1 UI-component threshold. It cannot be text, an icon stroke, or a thin border. Gold fills take **dark text** (6.34:1) — white on gold is 2.15 and must never appear.
2. **Verdant cannot carry white text.** 2.86 fails. Verdant fills take dark text (4.77) or use the darker step `#2E6B46` (6.35 with white).
3. **Crimson carries only white text.** White on crimson is 4.57 ✅; dark on crimson is 2.98 ❌. Use `#8B1E1E` when a darkened crimson is needed (9.12 with white).

Darker steps that already exist in `Design-System.md` v0.3 and all clear AA: `#7A3F91` (7.12), `#2E6B46` (6.35), `#8B1E1E` (9.12). **There is no usable darker Topaz** — `#C48A15` measures 3.00, which is right at the UI threshold and unsuitable for text. That absence is not a gap to fill; it is confirmation that gold is structurally an accent.

**Two values are missing from the design system entirely** and must be added as frontend tokens: **`#9B6FC4`** (Royal Amethyst 500, the brand primary) and **`#3B82F6`** (signal blue). The other five palette values and their darker steps are already there.

**The rendered ground is currently cream** — neither Platinum 50 nor any step of the official ramp. Changing it is part of B0, and it is the single largest visual change in this packet.

---

## Step 1 — Census the frontend, before changing anything

Every instruction below names *what* to change, not *which file*. The file names come from this step.

```bash
cd /path/to/academy-frontend
git fetch --all --prune --quiet
git switch main && git pull --ff-only
echo "=== HEAD ==="; git log --oneline -1
echo "=== no dirty state ==="; git status --short | head

echo "=== stack ==="
jq -r '.dependencies | keys[]' package.json 2>/dev/null | tr '\n' ' '; echo
grep -l "tailwind" package.json tailwind.config.* 2>/dev/null

echo "=== where do tokens live ==="
ls -1 tailwind.config.* app/globals.css src/styles/*.css 2>/dev/null
find . -name "*.css" -not -path "./node_modules/*" -not -path "./.next/*" | head -10

echo "=== is #9b6fc4 or #3b82f6 present anywhere ==="
grep -rniE "9b6fc4|3b82f6|amethyst|signal" --include="*.css" --include="*.ts" --include="*.tsx" --include="*.js" . 2>/dev/null | grep -v node_modules | head

echo "=== the seven defects, by evidence ==="
grep -rn "watermark\|Watermark\|z-\[\|zIndex" --include="*.tsx" --include="*.css" app/ src/ 2>/dev/null | grep -v node_modules | head -20
grep -rn "max-w-\|maxWidth" --include="*.tsx" app/dashboard src/ 2>/dev/null | head -20
grep -rn "Padlock\|Lock\|locked" --include="*.tsx" app/ src/ 2>/dev/null | head -10
grep -rn "sidebar\|Sidebar\|nav" --include="*.tsx" app/ src/ 2>/dev/null | head -10
```

**Record the token file path, the Tailwind config (or its absence), and every file that touches the watermark, the dashboard column width, the locked tiles, and the sidebar.**

**Stop if** `package.json` shows a CSS-in-JS system rather than Tailwind. That changes Step 2's shape — not its intent — and the packet should be re-read rather than improvised around.

Then start the branch:

```bash
git switch -c feat/shell-palette-and-defects origin/main
npm ci && npm run build   # prove green BEFORE you change anything
```

A build that was already broken is a fact worth knowing before it is attributed to this packet.

---

## Step 2 — B0: the tokens

Add the two missing palette values and re-point the ground. Nothing else changes in this step — no component, no layout. Tokens only, so that a bad colour decision is one revert away.

If Tailwind, in the config's `theme.extend.colors`:

```js
// palette — official Quintuple ramp, with measured contrast noted
platinum: { 50: '#f5f6f7', 900: '#2b2e33' },
amethyst: { 500: '#9b6fc4', 700: '#7a3f91' },   // 500 is 3.84 on white — large text and fills only
topaz:    { 500: '#e6a520' },                    // FILL ONLY — 2.15 on white. dark text on it = 6.34
verdant:  { 500: '#5da87a', 700: '#2e6b46' },   // 500 cannot carry white text
crimson:  { 500: '#c74d4d', 700: '#8b1e1e' },   // 500 carries WHITE text only
signal:   { 500: '#3b82f6' },
```

If CSS variables instead, mirror the same names and hex values. **The names matter more than the mechanism** — later steps and later packets refer to them.

Then:

- Body and page ground → **`#f5f6f7`** (Platinum 50). The cream ground goes.
- Primary text → **`#2b2e33`** (Platinum 900).
- Primary brand surface / active state → **`#9b6fc4`**.
- Primary CTA fill → **`#e6a520`** with **`#2b2e33` text**. If the current CTA is white-on-gold, that is a defect and this is the step that fixes it.

```bash
npm run build && npm run lint
```

**Expect:** build green, and a screenshot of any page showing the new ground. **Nothing else should have moved** — if the layout shifted, a token was doing two jobs and that is worth knowing now.

Screenshot, commit, push.

---

## Step 3 — D-1: the watermark comes out of the content layer

The watermark "Q" loop currently paints **above** the content. Cards and CTAs land underneath it, which is both a layering bug and a contrast problem that will get worse as the page gets denser in B2–B4.

Two acceptable fixes, in order of preference:

1. **Take it out of the content stacking context entirely** — position it on the page shell behind everything, with `position: fixed`, `z-index: 0`, `pointer-events: none`, and the content wrapper at `z-index: 1` with a solid or near-solid ground. This keeps the brand mark and fixes the layering.
2. **Remove it from authenticated pages.** A governance product for colleges and government buyers does not need a decorative loop behind a dashboard.

**Not acceptable:** lowering its opacity until the overlap is merely less visible. That is hiding the bug, and it will come back the moment a card lands there.

```bash
grep -rn "watermark\|Watermark" --include="*.tsx" --include="*.css" app/ src/ | grep -v node_modules
```

Fix, then verify by measurement rather than by eye — take a screenshot with the element's bounding box and confirm **no interactive element's box intersects it**, or that the watermark's stacking index is below the content wrapper's:

```bash
# in the browser console on the live dev server
const wm = [...document.querySelectorAll('*')].find(e => getComputedStyle(e).zIndex !== 'auto' && /watermark|logo-mark/i.test(e.className));
console.log(wm && getComputedStyle(wm).zIndex, wm && wm.getBoundingClientRect());
```

**Expect:** the watermark reports a z-index below the content wrapper, or is gone from the page. Screenshot before and after, same viewport. Commit, push.

---

## Step 4 — D-2: use the viewport

Roughly **400 px of dead space** to the right of the main column at desktop width. The content is capped at a narrow width and the grid does not expand.

Do not simply raise `max-w-4xl` to `max-w-7xl`. Fix the grid:

- The dashboard becomes a **two-column layout at ≥1280 px**: content column (fluid, `minmax(0, 1fr)`) and a narrower rail for the identity card, progress and next-step — which is also where D-4 and D-5 get resolved properly.
- Below 1280 px it collapses to one column, full width, with the rail items moving inline.
- The content column must be `minmax(0, 1fr)` and not `1fr`, or long lesson titles will blow the grid out.

```bash
grep -rn "grid-cols\|max-w-" --include="*.tsx" app/dashboard src/ 2>/dev/null | head -20
```

**Expect:** at 1440 × 900, the right edge of the content column is within **~80 px of the page gutter** — measured, not eyeballed. Screenshot at 1440, 1280 and 390. Commit, push.

---

## Step 5 — D-3, D-4, D-5: the three largest blocks of wasted space

**D-3 — three identical locked tiles occupying the biggest block.** Replace with **one** locked-state block that says what unlocks, when, and why:

```
🔒  Next block unavailable
    Completes when all 4 lessons in Fundamentals are done — 2 of 4 complete
    [ Locked ]  ← Verdant 500 fill, Platinum 900 text (never white)
```

The three tiles were conveying one fact three times. One block conveys it once, with a reason and a remaining count.

**D-4 — the identity card spends prime space on one letter.** An avatar with a single letter is a placeholder, not an identity. Show: full name, college, cohort, programme, and current block. The initial stays only if it is smaller than the name — never as the card's subject.

**D-5 — a 4 px bar at 20%.** Give progress a hierarchy:

- Bar height to **8 px**, rounded, with the track in a Platinum 900 tint at 12% opacity.
- **Fill in Amethyst 500** — not Topaz, not Verdant. Progress is a neutral-positive state, and this avoids the gold-fill/dark-text constraint on a thin element.
- **Label it**: `20% · 5 of 25 lessons`.
- **Name the milestone**: `Next: Fundamentals complete (needs 2 more)`.

```bash
grep -rn "h-1\b\|height: 4px\|progress" --include="*.tsx" app/dashboard src/ | head
```

Screenshot each of the three before and after. Commit, push.

---

## Step 6 — D-6: twelve sidebar items for a learner

A learner cannot act on twelve destinations. Reduce to **what a learner does**, not what the platform contains:

- **Learn** (current programme and lessons)
- **Progress** (their own record, certificates)
- **Resources** (faculty guide exception protocol, reference material)
- **Profile**

Everything else — admin, cohorts, colleges, analytics, governance configuration — is out of the learner's remit and moves behind a role check. **Do not delete routes.** Hide them by role; a hidden route that someone can still navigate to is a role bug, so confirm the server enforces it too:

```bash
grep -rn "role\|isAdmin\|permission" --include="*.ts" --include="*.tsx" middleware.* src/ 2>/dev/null | head -20
```

**Stop if** the only thing preventing a learner from loading `/admin` is the missing sidebar link. That is an authorisation defect in `academy-api`, outside this packet — record it and continue with the navigation change only.

**Expect:** four items for a learner, and the twelve still present for an admin role. Screenshot both. Commit, push.

---

## Step 7 — Prove it, then PR

```bash
npm run build && npm run lint
npm run test --if-present 2>&1 | tail -20
git push -u origin feat/shell-palette-and-defects
gh pr create --base main --title "feat(shell): palette tokens, watermark layering, dashboard grid, learner nav" \
  --body-file /tmp/pr-body.md
```

**The PR body must contain the seven before/after screenshots and the contrast table from this packet.** A presentation PR reviewed without pictures is a guess reviewed by a guess.

Before opening it, walk the accessibility check that actually applies here:

```bash
# every text/background pair on the changed pages must clear 4.5:1 (body) or 3:1 (large/UI)
# the three that fail by construction, and must not appear:
#   Topaz 500 as text         2.15
#   white on Verdant 500      2.86
#   Platinum 900 on Crimson   2.98
grep -rn "topaz\|#e6a520" --include="*.tsx" --include="*.css" . | grep -v node_modules | grep -iE "text-|color:"
grep -rn "text-white" --include="*.tsx" . | grep -v node_modules | grep -i "verdant"
```

Both greps must return **nothing**. If either returns a hit, that is white-on-gold or white-on-verdant and it fails AA.

**Do not deploy.** Merging to `main` is not deploying; the deploy is `BUILD-AWS-010` Step 7. Do not dispatch any deploy workflow — R-1 is still open and any migration-carrying deploy will fail.

---

## What this packet deliberately excludes, and why

| Excluded | Where it belongs | Why not here |
|---|---|---|
| **B2 — programme catalogue redesign** | `BUILD-FE-012` | A different page and a different PR. Mixing them makes both unreviewable |
| **B4 — governance diagrams** | later FE packet | Three days of hand-authored SVG. The highest-value work in Track B, and it needs the shell settled first |
| **B6 — motion system** | later FE packet | Motion on an unsettled layout is polish applied to a defect |
| **B7 — demo seed data: 3 colleges, rosters, one issued certificate** | **`academy-platform`, not the frontend** | Seed data is database work. Writing it in this repository would break the one-repo-at-a-time relay rule. Separate packet, run after this one |
| **D-7 — no governance artefacts on the page** | B4 | Removing the watermark does not put a governance diagram on the dashboard. Nothing in B1 substitutes for B4 |

## What "done" means for this packet

1. `#9b6fc4` and `#3b82f6` exist as tokens; the ground is Platinum 50, not cream
2. No interactive element sits under the watermark
3. The dashboard uses the viewport at 1280 px and above — dead space under 80 px
4. Locked state is one block with a reason and a count, not three identical tiles
5. Progress is 8 px, labelled, with a named next milestone
6. A learner sees four navigation items
7. Every new text/background pair clears AA, and the three known-failing combinations appear nowhere
8. Seven before/after screenshots in the PR body

**This is not a redesign.** It is the difference between a product that looks unfinished and one that looks deliberate — which, for a buyer evaluating governance software, is the same thing as looking trustworthy.
