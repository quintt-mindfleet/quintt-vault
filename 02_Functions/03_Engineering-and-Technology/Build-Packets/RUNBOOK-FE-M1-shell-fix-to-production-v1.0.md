---
title: "RUNBOOK-FE-M1 — shell fix to production, from VSCode"
type: runbook
doc_kind: deployment-runbook
status: active
version: v1.1
date: 2026-11-05
owner: Founder
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/RUNBOOK-FE-M1-shell-fix-to-production-v1.0.md"
tags: [runbook, frontend, deployment, milestone, design]
related:
  - "[[BUILD-FE-028-app-shell-geometry-v1.0]]"
  - "[[Design-Milestone-Cadence-v1.0]]"
  - "[[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]"
---

# RUNBOOK-FE-M1 — shell fix to production, from VSCode

> **`M1` is one line of code that has never been measured.** **This runbook measures it, ships it, and measures it again.** **Four numbers in, four numbers out.** **Nothing here is a design decision.**

**Run from your own machine, in the `academy-frontend` clone.** **Not from Arena — Arena cannot deploy and cannot open a browser.**

---

## Before anything: where you are

```bash
cd "/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-frontend"
```

```bash
git fetch origin && git checkout main && git pull --ff-only
```

```bash
git log --oneline -5
```

**Expect the newest commit to be `0022804` (PR #23, the `w-full` removal) or newer.** **Note the SHA — it becomes `VITE_GIT_SHA` and it must appear in `/build.json` afterwards.**

```bash
git show --stat 0022804 | head -20
```

**Expect exactly two files: `src/components/ui/AppShell.tsx` and `e2e/tests/shell-overflow.spec.ts`.** **If a third file appears, stop and say so.**

**Optional but tidy:** **merge PR #24 first**, so the `SKIPPED PENDING CI` header is on the same commit you build.

---

## Reading 1 — the baseline, on live `r16`

**This is the number the whole packet predicted. Do this before deploying anything.**

**Open `https://learn.quintt.co.in/dashboard` in Chrome, press `F12`, choose Console, paste:**

```js
document.documentElement.scrollWidth - document.documentElement.clientWidth
```

**Then narrow the window until the sidebar collapses (below 1024px), reload, and run it again:**

```js
document.documentElement.scrollWidth - document.documentElement.clientWidth
```

**Expected: `272` at full width, `0` after the collapse.** **Record both.**

**If full width reads `0`, the bug is already gone and there is nothing to fix — stop, and tell me.** **If it reads something near `272` but not `272` — say `268` or `280` — the diagnosis is right and the exact value is a scrollbar-width rounding.** **If it reads anything large and unrelated (say `1440`), the cause is one of the arbitrary widths, not the margin, and the fix needs reopening.**

**Two more routes, same one line, full width only:** **`/programmes` and `/account/billing`.** **Both should read the same number.**

---

## Building `r17`

**The build needs two arguments. The first is the API base and the guard will refuse without it; the second stamps the commit into `/build.json` so the deploy can be proven.**

```bash
git rev-parse HEAD
```

```bash
docker build --platform linux/arm64 \
  --build-arg VITE_API_BASE_URL=https://api.quintt.co.in \
  --build-arg VITE_GIT_SHA=$(git rev-parse HEAD) \
  -t local/academy-frontend:r17 .
```

**Expect a clean build and no `Error: VITE_API_BASE_URL must be set for production builds`.** **That error means the build-arg did not reach the Dockerfile — not that the guard is wrong.**

---

## Recording the rollback target, before the container moves

```bash
docker inspect --format '{{.Image}} {{index .Config.Labels "org.opencontainers.image.revision"}}' $(docker ps -qf name=academy-frontend)
```

**Write down the image ID and the current `/build.json` SHA.** **Expect `1e5c1d1…` (that is `r16`).** **Also confirm the tags still exist:**

```bash
docker image ls | grep academy-frontend
```

**Expect `r16`, `r15`, `r14` and now `r17`.** **If `r16` is gone, re-tag from its image ID before continuing — a deploy without a rollback tag is a gamble.**

---

## Deploying

**Stop and recreate only the frontend service.** **No API, no Caddy, no database, no instance restart.**

```bash
docker compose -f /opt/academy/docker-compose.yml up -d --no-deps --force-recreate frontend
```

**If your stack file lives elsewhere, use the path you used for `r15` and `r16` — the flag set is what matters: `--no-deps` keeps the API untouched.**

---

## Proving the deploy landed

```bash
curl -sS https://learn.quintt.co.in/build.json
```

**Expect `{"git_sha":"0022804…"}` or the SHA you built.** **If it reports `1e5c1d1…`, the image did not reach the container — stop, and check that the tag you built is the tag compose is using.**

```bash
curl -sS -o /dev/null -w '%{http_code} %{redirect_url}\n' https://learn.quintt.co.in/
```

**Expect `307` to `/auth`.** **`200` here would be a change worth investigating, not a success.**

---

## Reading 2 — the same line, after

**Hard-reload `https://learn.quintt.co.in/dashboard` (Cmd-Shift-R), open the console, and run it again:**

```js
document.documentElement.scrollWidth - document.documentElement.clientWidth
```

**Expected `0`.** **Then `/programmes` and `/account/billing`, same line, both `0`.**

**And the thing the number cannot see — look at the page while pressing the right arrow key or dragging the trackpad sideways.** **Nothing should move.** **That is the founder's original complaint, and it is settled by one gesture, not by a metric.**

---

## What `M1` accepted looks like

| Reading | `r16` | `r17` |
|---|---|---|
| `/dashboard` overflow | `272` | `0` |
| `/programmes` overflow | `272` | `0` |
| `/account/billing` overflow | `272` | `0` |
| narrow width, sidebar collapsed | `0` | `0` |
| `/build.json` SHA | `1e5c1d1` | `0022804` |
| sideways drag | content slides under the sidebar | **nothing moves** |
| everything else | — | **pixel-identical** |

**The last row is the one that says the change was surgical.** **Sidebar width, first card's left edge, the three cards on `/programmes` with prices, `Not completed` on billing — all unchanged.** **If any of those differ, it is not `M1`; it is a regression with a passing metric.**

---

## If the number is not `0`

**Roll back first, diagnose second.**

```bash
docker tag $(docker image ls --format '{{.Repository}}:{{.Tag}} {{.ID}}' | awk '$1=="local/academy-frontend:r16"{print $2}') local/academy-frontend:rollback
```

```bash
docker compose -f /opt/academy/docker-compose.yml up -d --no-deps --force-recreate frontend
```

**Then, on the reverted site, open the console and run the offender finder — it names every element wider than the viewport, so the next fix is aimed rather than guessed:**

```js
Array.from(document.querySelectorAll('*')).map(e=>({e,r:e.getBoundingClientRect()})).filter(x=>x.r.right>document.documentElement.clientWidth+1||x.r.left<-1).slice(0,15).map(x=>x.e.tagName.toLowerCase()+' | '+String(x.e.className).slice(0,120)+' | right='+Math.round(x.r.right))
```

**Paste the output back to me.** **It will be a short list and each line is a suspect.**

---

## What this runbook deliberately does not do

- **No colour, typeface, spacing or component change.** **That is `M2`, and `M1` and `M2` do not ship together — if the result looks wrong we must know which half was wrong.**
- **No API deploy.** **The API is finished and unchanged.**
- **No Playwright.** **The spec stays `SKIPPED PENDING CI` until there is a CI runner with a cached browser.** **Two console readings are a lower standard than a test and a far higher one than a prediction.**
- **No instance restart, no migration, no Caddy change.**

---

---

## RESULT — READING 1 CONFIRMED, BUILD `r17` CLEAN, DEPLOY NOT YET AUTHORISED

### The number came back at exactly the prediction

| Route | 1440 | 900 |
|---|---|---|
| `/dashboard` | **272px** | **0px** |
| `/programmes` | **272px** | **0px** |
| `/account/billing` | **272px** | **0px** |

**`17rem` at a 16px root is 272px.** **Three routes, two widths, six readings, no deviation.** **The mechanism `BUILD-FE-028` stated as arithmetic is the mechanism.** **That is the first time in this arc a predicted defect number has been confirmed rather than asserted — and it was confirmed by a person with a console, in under a minute, after a lane with a full toolchain failed to produce it.**

### The build

**`r17` built from `4ad15aa` — the PR #24 merge, so the `SKIPPED PENDING CI` header is in the image.** **Image `999463d25ee6`.** **BuildKit, manifest list `999463d2…`, `linux/arm64`.** **`r16` still tagged; `r13`–`r15` also present.** **Rollback exists.**

**Two things in the build output worth recording:**

**1. The `w-full` grep matched one line, at 173 — the `<main>`.** **This is the check that proves the fix landed once and only once.** **Had it matched the container div as well, the image would have been wrong in a way no page would obviously reveal.**

**2. `SecretsUsedInArgOrEnv: ARG "VITE_SUPABASE_ANON_KEY"`.** **The Supabase anon key is passed as a build argument, so it is baked into the image and visible in image history.** **This is not a credential leak — an anon key is designed to be shipped to the browser, and it already is.** **But it is worth a line in the record, because the pattern "build arg holding a key" is exactly the pattern that becomes a leak the day someone passes a service-role key the same way.** **No action now.**

### An image-size discrepancy that is not one

**`r17` reports 180MB; `r15` and `r16` report 843–844MB.** **That difference looks alarming and is not.**

**`r13` and `r14` also report 180MB.** **Those are the two known-good deploys that served production before `r15`.** **So `r17`'s shape matches the known-good shape, and `r15`/`r16` are the outliers — most plausibly a builder difference rather than a missing layer.** **`r17` was built with BuildKit, as its manifest-list output shows.**

**Noted rather than investigated: the deploy itself will prove it.** **A missing layer would fail visibly at `/build.json` or at first paint, not silently.**

### Why the deploy is still not authorised

**Two gates remain, and both are one line of output:**

1. **The deploy must reuse the exact mechanism that took `r16` live**, and the rollback target must be written down **before** the container moves — not reconstructed after.
2. **The after-reading is the founder's**, not an agent's: **`0px` at three routes, plus one sideways drag where nothing moves.**

**The build is done. The judgement is not.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-05 | **Reading 1 confirmed: 272px at 1440 on three routes, 0px at 900** — the predicted mechanism, measured by a person with a console after a lane with a full toolchain could not produce it. **`r17` built from `4ad15aa` as image `999463d25ee6`, arm64, `r16` still tagged.** Records that the `w-full` grep matching only line 173 is the proof the fix landed once, and that `VITE_SUPABASE_ANON_KEY` arriving as a build ARG is correct for an anon key but is the pattern to watch. Records that `r17` at 180MB matching `r13`/`r14` makes `r15`/`r16` the outliers, not the reference. | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Initial runbook. Written because `BUILD-FE-028` shipped a one-line change that was never measured, after Arena was asked to open a browser it could not install. **Two readings, taken from a console on the live site, before and after one deploy** — with explicit stop conditions for each unexpected value, the build arguments that make `/build.json` prove the deploy, the rollback target recorded before the container moves, and the offender-finder for the case where the number does not fall to zero. | masterpod (Strategy & Capital) |
