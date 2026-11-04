---
title: "BUILD-FE-025 — r12: the dashboard shows two programmes, and stops calling completion mastery"
version: v1.0
status: active
date: 2026-11-04
owner: Engineering
agent_scope: internal-exclude
supersedes: none
related:
  - "[[BUILD-FE-023-catalogue-d-add-v1.0]]"
  - "[[BUILD-COMMIT-022-commit-and-deploy-v1.0]]"
  - "[[BUILD-CATALOGUE-021-two-programmes-and-pricing-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
tags: [build, frontend, dashboard, catalogue, r12, event]
---

# BUILD-FE-025 — `r12`

**RUNS ON: `academy-frontend` only.** **One paste. Commits. Then a separate build-and-deploy block.**

---

## Why these four edits and not the route

**`r11` is live and passed its test.** `D-ADD` (`2c2f9c6`) built `/programmes`, `/programmes/fde` and `/programmes/fde/enrol` correctly — **and nobody will reach them**, because the dashboard's catalogue grid was never connected to the new nav entry.

**What the live dashboard actually shows, measured from a screenshot at 16:05:**

```
YOUR LEARNING · Programme catalogue
"One live programme, and the governed learning paths being built next."

LIVE PROGRAMME · Available now
AI Governance Programme            7 of 25 lessons · 28% mastery     ← the word is wrong
[Continue →] [VIEW PROGRAMME →]

FUTURE ACADEMY · More programmes are coming
"This preview is not available to enter yet."
[New programme — announcing soon · PREVIEW ONLY · LOCKED]  ×3          ← three identical placeholders
```

**Three copies of one placeholder is the most unfinished-looking element on the page, and it is the exact slot the FDE card was designed for.** **Replacing one of them with a real programme removes a placeholder and adds a whole second programme in a single edit.**

**So `r12` is four small edits, each in one file, each reversible by a single revert.**

---

## The four edits

| # | What | Where | Why it matters tomorrow |
|---|---|---|---|
| **1** | `mastery` → `complete` | **the dashboard's programme card** — *not* `module/$moduleId/index.tsx`, which `A.2` already fixed | the founder reads this word daily; it is the number's own name |
| **2** | **One of the three locked placeholders becomes the real FDE card**, linked to `/programmes/fde` | the dashboard catalogue grid | **a second programme on screen, and one fewer "announcing soon"** |
| **3** | **`cited` stops being a global claim** | the badge component | 2 of 25 lessons carry a citation; the badge currently implies 25 |
| **4** | `D-ADD` as committed | — | the syllabus and enrolment screen behind the new card |

### The copy for edit 2, verbatim

```
Forward Deployed Engineer                              [View programme →]
36 lessons · 5 strands · 120 hours · 1 capstone
Rs 15,000 + GST (Rs 2,700) · Enrolment opens at launch
```

**No launch date. No discount code. No "up to".** **The minutes and lesson counts are the values the syllabus module already asserts (`36 / 5 / 7200`), so the card cannot disagree with the page it links to.**

### The rule for edit 3

**Render `grounded · cited · audited` unchanged on a lesson that has at least one external citation; on every other surface render `grounded · audited`.**

**That keeps the word `cited` in the product and makes it earned, which is what criterion 5 asks for.** **Do not delete the word and do not leave it as a global claim.**

---

## PROMPT — paste this whole block into a chat window that sees `academy-frontend` only

```
You are working in the academy-frontend repository. You will make FOUR small edits, each in one file, and commit them. You will not redesign anything, you will not add a dependency, and you will not deploy.

Context: r11 is live and its test passed. A catalogue route already exists at /programmes with an FDE syllabus at /programmes/fde, but the dashboard does not link to it. The dashboard still calls a completion count "mastery". The badge claims "cited" globally while two lessons of twenty-five carry a citation.

STEP 1. Print the branch, the last two commits, and git status --short.
Then run these greps and print the output of each, so we can see every place a fix must land:
  grep -rn "mastery" src/ --include=*.tsx --include=*.ts
  grep -rn "grounded" src/ --include=*.tsx --include=*.ts -i
  grep -rn "announcing soon" src/ -i
  grep -rn "PREVIEW ONLY" src/ -i
Read the files you find. Do not edit anything yet.

STEP 2 — EDIT 1, the label.
In the component that renders the dashboard's programme card (the one showing "N of 25 lessons · NN% mastery"), change the visible word mastery to complete. Change the rendered string only. Do not rename a variable, a type, or a column. If the same string also appears in a translation or copy file, change it there too and say so.
Also check whether module/$moduleId/index.tsx already says "complete" (a previous commit changed it). If it still says mastery anywhere, report it but do not change it — it is out of scope for this commit.

STEP 3 — EDIT 2, the programme card.
Find the grid of three identical locked placeholder cards under the heading about future programmes. Replace EXACTLY ONE of them — the first — with a real card for the second programme. Leave the other two as they are.
The card must render, in this order:
  title:      Forward Deployed Engineer
  meta:       36 lessons · 5 strands · 120 hours · 1 capstone
  price:      Rs 15,000 + GST (Rs 2,700)
  status:     Enrolment opens at launch
  action:     View programme →      linking to /programmes/fde
Import the lesson count, strand count and minutes from the syllabus module at src/lib/curriculum/fde-syllabus.ts rather than hard-coding them, so the card can never disagree with the page it links to. Import the price from src/lib/curriculum/programmes.ts (the fde entry, listMinor and gstRate), and format it with the existing price formatter if one exists; if none exists, format minor units by dividing by 100 and using Indian digit grouping.
Do not print a launch date. Do not print any discount or coupon code.

STEP 4 — EDIT 3, the badge.
Find the component that renders the pill reading grounded · cited · audited.
Change it so that:
  - it accepts a prop indicating whether the surface has at least one external citation;
  - when true it renders "grounded · cited · audited" as it does today;
  - when false it renders "grounded · audited".
On the dashboard and the auth page, pass false. On a lesson page, pass true only if that lesson's rendered sources block contains at least one line with an http link; otherwise pass false.
If threading a prop through is not possible without touching more than three files, STOP and report — do not refactor.

STEP 5. Run the build FIRST, then typecheck, in this order (route types are generated at build time):
  npm run build        → must exit 0
  npx tsc --noEmit     → must exit 0
Print both exit codes.

STEP 6. Print the complete diff: git diff --stat and git diff for each changed file.
Confirm the diff contains ONLY the three components from steps 2, 3 and 4 (plus routeTree.gen.ts if the build regenerated it). If any file outside those appears, STOP and report.

STEP 7. Commit with this message:
"dashboard: show the second programme, and stop calling completion 'mastery'

Replaces one of three identical placeholder cards with the real Forward
Deployed Engineer card, reading its counts and price from the modules that
already assert them, so the card cannot disagree with /programmes/fde.

The dashboard's programme card called a completion count 'mastery'; it now
says complete, which is what the number is. A previous commit fixed the same
word on the module page and left this one.

The badge claimed 'cited' on every surface while two lessons of twenty-five
carry a citation. It now renders 'grounded · cited · audited' only where a
source with a link is actually shown, and 'grounded · audited' everywhere
else."

STEP 8. Push: git push origin HEAD
If rejected because the remote advanced, STOP and report. Do not force, do not rebase without telling me.

STEP 9. Print this bundle:
(a) branch, commit sha, push confirmation
(b) the four grep outputs from STEP 1 and, for each, which file you changed
(c) the exact strings the new card renders, as literal text
(d) the two exit codes from STEP 5
(e) git diff --stat and confirmation of which files changed
(f) what the badge renders on the auth page, the dashboard, and one lesson with sources

Rules: one file per edit. No new dependency. No emoji. No launch date. No discount code. Do not touch the lesson route, the module route, the checkout, or any pricing logic. If a step fails, stop and report; do not fix forward.
```

---

## The build block — after the commit lands

**Paste this second block in the same window, once STEP 8 reports a sha.**

```
Build and deploy r12 from the commit you just pushed. Do not build from HEAD if HEAD has moved.

STEP 1. Print git rev-parse HEAD and git log --oneline -3. Record the sha you are building.
STEP 2. Print the rollback target before building:
  docker images --format '{{.Repository}}:{{.Tag}}\t{{.ID}}' | grep academy-frontend
State which tag is serving traffic; it must be r11. That is the rollback.
STEP 3. Validate the four build arguments by shape only — print length and shape, never a value:
  the Supabase URL starts https:// and contains .supabase.co
  the anon key is a three-segment JWT starting eyJ, over 100 characters
  reject empty, placeholder words, or angle brackets
The fourth declared argument is VITE_TUTOR_ENABLED — keep it at its default (off), as r11 did.
STEP 4. Build the image for linux/arm64 from the pushed commit into a clean temp directory (git archive), tagging local/academy-frontend:r12.
STEP 5. Boot-test BEFORE deploying: run it on a spare port, curl /auth, and confirm 200, that the bundle contains the Supabase URL, and that no placeholder string survives. Then curl /programmes/fde and confirm 200 — in r12 the catalogue IS included, which is the opposite of r11's check.
STEP 6. Deploy r12, then print docker ps and the HTTP status of /, /dashboard and /programmes/fde.
STEP 7. Print the bundle: sha built, rollback tag, the four validations, the boot-test results including /programmes/fde, docker ps, and the three HTTP statuses.
Do not deploy r6, r7, r8, r9 or r10. If the boot test fails, stop and leave r11 serving.
```

---

## Acceptance, in the founder's terms

| # | Check | Pass |
|---|---|---|
| 1 | Dashboard reads **"… · 28% complete"** | the word changed, the number did not |
| 2 | Dashboard shows **Forward Deployed Engineer · 36 lessons · 5 strands · 120 hours · Rs 15,000 + GST** | one card |
| 3 | Clicking it opens the syllabus, and a lesson click lands on the enrolment screen | no lesson body is served |
| 4 | The dashboard badge reads **"grounded · audited"**; a lesson with sources reads **"grounded · cited · audited"** | the word is earned |
| 5 | Two placeholder cards remain, not three | one fewer "announcing soon" |
| 6 | Nothing else on the page moved | the diff is three components |

---

## What this packet deliberately does not do

- **It does not run the mastery backfill, the strip migration, or any SQL.**
- **It does not add the bundle SKU to checkout** (`D-MONEY` — after the event, and it touches the paywall).
- **It does not touch the lesson route, the module route, or the checkout.** **Edit 3 reads a lesson's sources block; it must not change how that block is produced.**
- **It does not delete the remaining placeholders.** **Two locked cards after a real one reads as "more coming"; zero reads as a finished catalogue, which it is not.**
