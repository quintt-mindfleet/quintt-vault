---
title: "RUNBOOK-FE-M1 — shell fix to production, from VSCode"
type: runbook
doc_kind: deployment-runbook
status: active
version: v1.0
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

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-05 | Initial runbook. Written because `BUILD-FE-028` shipped a one-line change that was never measured, after Arena was asked to open a browser it could not install. **Two readings, taken from a console on the live site, before and after one deploy** — with explicit stop conditions for each unexpected value, the build arguments that make `/build.json` prove the deploy, the rollback target recorded before the container moves, and the offender-finder for the case where the number does not fall to zero. | masterpod (Strategy & Capital) |
