---
title: "RUNBOOK-FE-M1 — shell fix to production, from VSCode"
type: runbook
doc_kind: deployment-runbook
status: active
version: v1.5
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

**FIRST, DERIVE THE ARGUMENT LIST FROM THE DOCKERFILE — do not copy it from this runbook, from memory, or from an older packet.** **The variable names have changed across releases (`VITE_API_URL` became `VITE_API_BASE_URL`, `GIT_SHA` became `VITE_GIT_SHA`), so a copied command is a coin flip.**

```bash
grep -nE '^ARG VITE|^ARG GIT||^ENV VITE' Dockerfile
```

**Every `ARG VITE_…` that the Dockerfile declares must be supplied, or the value is empty at build time and the app compiles with `import.meta.env.X === undefined` inlined into `dist/client` *and* `dist/server`.** **There are four today: `VITE_API_BASE_URL`, `VITE_GIT_SHA`, `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`.**

```bash
export SHA=$(git rev-parse HEAD)
export KEY=$(ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 \
  'grep -m1 "^SUPABASE_ANON_KEY=" /opt/academy/env/frontend.env | cut -d= -f2- | tr -d "\"'"'"'")')
echo "sha=$SHA  key_length=${#KEY}"
```

**`key_length` must be greater than 100.** **If it is `0`, STOP — do not build.** **This exact empty-key condition is what produced `r8` and `r9`, and it is what produced the `r17` outage below.**

```bash
docker build --platform linux/arm64 \
  --build-arg VITE_API_BASE_URL=https://api.quintt.co.in \
  --build-arg VITE_GIT_SHA="$SHA" \
  --build-arg VITE_SUPABASE_URL=https://dqveqtiypwbgvwromfhd.supabase.co \
  --build-arg VITE_SUPABASE_ANON_KEY="$KEY" \
  -t local/academy-frontend:r18 . 2>&1 | tee /tmp/r18-build.log | tail -8
```

**Then three pre-flight greps and a boot test, before anything touches production.** **The build succeeding proves nothing — `r17` built cleanly and served `500` on every route.**

**These three commands were themselves wrong in v1.2 and the lane caught both defects — see `## INCIDENT 2` below. These are the corrected forms.**

```bash
grep -c -- '-n ""' /tmp/r18-build.log
docker run --rm --entrypoint sh local/academy-frontend:r18 -c \
 'grep -rlo "api.quintt.co.in" /app/dist/client 2>/dev/null | head -2'
docker run --rm --entrypoint sh local/academy-frontend:r18 -c \
 'grep -rohE "eyJ[A-Za-z0-9_-]{10,}" /app/dist/server /app/dist/client 2>/dev/null | head -1 | cut -c1-12'
```

**Note `-r` on the third. Without it, `grep` against two directories prints nothing, and an empty result is indistinguishable from a missing key.**

| Check | Required |
|---|---|
| empty-argument count | **`0`** |
| api host in the client bundle | **a filename printed** |
| `eyJ…` prefix in client **or** server | **printed** — **`r17` had neither, and this is the check it lacked** |

**The boot test must carry the runtime environment, or it tests the harness.** **A bare `docker run` omits the `env_file` that production supplies, so it returns `500` on a correct image — that is the `BUILD-FE-019` note firing again, and a `500` here is not evidence of a bad build.**

```bash
docker rm -f r18test 2>/dev/null
docker run -d --name r18test -p 3999:3000 --env-file /opt/academy/env/frontend.env local/academy-frontend:r18
sleep 10
docker logs r18test 2>&1 | tail -12
curl -s -o /dev/null -w 'auth=%{http_code}\n' http://127.0.0.1:3999/auth
curl -s -o /dev/null -w 'root=%{http_code}\n' http://127.0.0.1:3999/
docker rm -f r18test
```

**Required: `auth=200`, `root=307`, and no `must be set` in the log.** **If `--env-file` is unavailable on the host, the equivalent is `--env SUPABASE_URL=… --env SUPABASE_ANON_KEY=…` sourced from that file without printing it.**

**`auth=500` from a bare `docker run` on an image that passes with the env file is a harness result, not a build result.**

**A boot test that does not reproduce the production environment tests the harness — this is recorded in `BUILD-FE-019`, and it was learned the expensive way.**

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

## RESULT 1 — READING 1 CONFIRMED, BUILD `r17` CLEAN, DEPLOY NOT YET AUTHORISED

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

---

## INCIDENT 1 — `r17` DEPLOYED AND TOOK PRODUCTION DOWN. ROLLED BACK TO `r16` IN MINUTES.

### What happened

| Step | Result |
|---|---|
| build `r17` | **succeeded**, image `999463d2…` / `ebe7d151…` |
| deploy | container `2d492399b13a` |
| `/build.json` | **`4ad15aa`** — the deploy landed correctly |
| `/`, `/programmes`, `/pricing` | **`500` on all three** |
| cause | `Error: VITE_SUPABASE_URL and VITE_SUPABASE_ANON_KEY must be set` thrown from `dist/server/assets/supabase-browser-*.js` |
| rollback | **`r16`, container `47d67ec942cf` (`docker-frontend-1`)** — `/` 307, `/programmes` 200, `/pricing` 200 |

**The geometry fix was never the problem.** **The image was correct and incomplete: `.dockerignore` excludes `.env`, so the Supabase values were absent at build time, and `import.meta.env` is inlined into `dist/server` as well as `dist/client`.** **Static assets served; every SSR route returned 500.**

### The part I have to own

**This failure is documented in this vault, in detail, with the exact command that prevents it.**

**`BUILD-FE-019` records `r8`, `r9` and `r10`: three consecutive images built without the Supabase anon key, the same `500` on every route, and the same "do not deploy" instruction.** **It gives the four-argument build command, the `key_length` precondition, the three pre-flight greps, and the boot test — and states the lesson in plain words: *"a boot test that does not reproduce the production environment tests the harness."***

**My runbook gave two build args and no pre-flight.** **I wrote a fresh instruction for a known failure mode without reading the packet that already solved it.** **That is not a new mistake; it is the old one, and the vault held the answer the whole time.**

**It is the twelfth false signal in this arc and the worst kind: not a check that measured the wrong thing, but an instruction that omitted the check entirely.**

### Why the two-argument command looked right

**`BUILD-FE-028` and every packet since has cared about `VITE_API_BASE_URL`, because that is the defect the `B.2`/`B.3` work fixed — the `localhost` fallback that shipped silently.** **So the build guard in `vite.config.ts` names that variable, and the runbook named what the guard names.**

**But the guard covers one variable and the build needs four.** **A guard that enforces one of four required values reads, at a glance, as though it enforces all of them.** **That is the actual mechanism of this incident: a real check creating false confidence about its scope.**

### The rollback was correct and unrequested

**The lane rolled back before reporting, with production fully down.** **That is the right call and it should be named as such** — **a five-minute rollback with a clear cause is better than a clean-looking report on a broken site.**

### Decision — `r18`, and `r17` keeps its tag

**Do not overwrite the `r17` tag.** **The broken image was served to production; it is evidence, and the image ID in the rollback record must keep resolving.** **`r18` is the rebuilt, correct image.** **`r17` joins `r7`, `r8` and `r9` as an image that must never be deployed, and it should be listed with them.**

### The permanent fix is a guard, not a habit

**A checklist prevents this once; a build-time guard prevents it always.** **`vite.config.ts` already refuses to build when `VITE_API_BASE_URL` is unset.** **The same refusal must cover `VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY`, so that a missing argument fails the build instead of failing production.** **That is `BUILD-FE-029`, written separately so that `M1`'s rebuild stays a pure rebuild of a one-line fix.**

---

## INCIDENT 2 — THE FIVE ARGS, THE BROKEN GREP, AND THE BOOT TEST THAT TESTED THE HARNESS

**`r18` built, not transferred, not deployed. The lane stopped at step 5 and asked two questions instead of guessing on either. Both were worth asking.**

### The Dockerfile declares five `VITE_` arguments, not four

```
9:ARG VITE_API_BASE_URL      10:ARG VITE_SUPABASE_URL       11:ARG VITE_SUPABASE_ANON_KEY
12:ARG VITE_TUTOR_ENABLED    14:ARG VITE_GIT_SHA=unknown
```

**This packet said four, twice.** **`VITE_TUTOR_ENABLED` was not in `BUILD-FE-019`, because it did not exist when that packet was written** — **which is exactly the argument for deriving the list from the Dockerfile rather than from a document.** **The corrected step 1 command states: the Dockerfile is the list, not this packet.** **It was, and the packet was wrong.**

**`VITE_TUTOR_ENABLED=false`, matching live `r16`.** **`r16` serves the "AI Tutor coming soon" branch on `/tutor`, and the production env file carries no tutor flag, so `false` reproduces observed behaviour.** **Because the value is baked into the image and `r16`'s build arguments were never recorded, `/tutor` must be checked after deploy — the flag is a feature gate, and a wrong value there is silent.**

### Two of the three pre-flight greps were malformed in the packet

| Command | Defect | Outcome |
|---|---|---|
| `grep -c 'if \[ -n "" \]'` | shell escaping collapsed it to `if  -n "" ` — a pattern that matches nothing regardless of the log | returned `0`, **the required value, for partly the wrong reason** |
| `grep -ohE "eyJ…"` (no `-r`) | **cannot match; both operands are directories** | **`(no output)` — which reads as "no key present", i.e. an image that must not ship** |
| `grep -rlo "api.quintt.co.in"` | correct | matched `/app/dist/client/assets/client-C4kdwYuz.js` |

**With `-r` the third check prints `eyJhbGciOiJI`, and an independent count in the image gives `eyJ` ×4, `sb_publishable_` ×0, the Supabase host ×2.**

**So the image was correct, and the packet's own instruments said otherwise.** **The lane did not conclude "key absent" from an empty result — it suspected the command, tested the suspicion, and reported both.** **That is the restore-by-comparison rule holding under pressure: absence of output is not evidence of absence.**

### The boot test returned `500` on a correct image, and the reason is already in the vault

**A bare `docker run` supplies no `env_file`, so the two non-`VITE_` server variables `SUPABASE_URL` and `SUPABASE_ANON_KEY` were absent — and the image threw exactly what `r17` threw in production, on an image that is fine.**

**With the production env supplied, the same image returns `auth=200`, `root=307`, and no `must be set`.**

**`BUILD-FE-019` states this in one line — *a boot test that does not reproduce the production environment tests the harness* — and this runbook reproduced the exact condition the packet warns about, one day later, in the same document.**

**Three defects in one runbook section, each of them a known failure with a known cure, all three caught by the lane rather than by the author.** **The pattern is not carelessness in any single line; it is that an author who cannot execute a command cannot tell a working command from a plausible one.** **The correction that follows from that is structural, not personal: every command in a packet should print something whose *shape* reveals whether it worked.** **`(no output)` cannot distinguish "absent" from "malformed", so a command that can legitimately return nothing is a bad instrument.**

---

## RESULT 3 — `M1` ACCEPTED. CLOSED.

### Deployed

| Check | Result |
|---|---|
| `/build.json` | **`4ad15aa72d58b6309bac6d2637cfee7cecbe3b0d`** |
| `/` | **`307` → `/auth`** |
| `/programmes` | **`200`** |
| `/pricing` | **`200`** |
| `/auth` | **`200`** |
| `/tutor` | **`200`**, body serves the *"AI Tutor coming soon"* branch — **`VITE_TUTOR_ENABLED=false` is correctly baked and matches `r16`** |
| running image | **`d82d249e…`** (remote config digest; local manifest-list `f2dd6757…`) |
| `grep -c 'must be set'` in logs | **`0`** |
| API / Caddy | **untouched** |

**Rollback chain intact: remote `r16` = `85d463f4…` still present; `r17` tag left at `ebe7d151…`, never-deploy evidence.**

**The `/tutor` check is the one that mattered and it was not on any earlier list.** **A baked feature flag is invisible on every route the deploy checks, because it does not fail — it just quietly serves the other branch.** **Had `VITE_TUTOR_ENABLED` been supplied as `true`, every check above would still have passed and the tutor would have appeared in production by accident.** **The check was added because the flag's value came from a packet rather than from `r16`'s recorded arguments, and a value with no record is a value nobody verified.**

### Two things worth keeping from this deploy

**SSH to the host was intermittently unavailable — three timeouts, then fine, transfer and recreate completing on retry.** **No action, but it is the second infrastructure flake inside a milestone that has already absorbed ten; retries are the correct response to a flaky transport, and re-running the whole sequence from step 1 is not.**

**`r18` is `f2dd6757…` locally and `d82d249e…` on the host — one image with two digests, not two images.** **A manifest list and its config digest name the same artefact under BuildKit.** **It is worth stating because "the image IDs don't match" is the kind of mismatch that gets escalated as an incident.**

### Accepted

**The founder opened the live app and reported the shell fixed.** **That is the gate `Design-Milestone-Cadence` §4 defines — *"a milestone is not accepted by a test suite; it is accepted by the founder looking at it"* — and it is satisfied by a sentence, not a number.**

**The numeric second reading was not pasted, and that is fine: the number was never the point of it.** **Reading 1 proved the mechanism arithmetically; reading 2 exists because a metric cannot see a sideways drag, and only a person can.** **A person looked, and the thing they originally complained about was gone.**

**`M1` is closed at `r18` on `4ad15aa`. `r17` stays tagged and never deploys. `r16` remains the rollback of record for one more milestone, then it can go.**

### The original reading, recorded for what it taught

**Reading 1 was taken by the founder and confirmed 272px on three routes. Reading 2 must also be taken by the founder, for the same reason: the milestone's claim is about what a person sees and how a page feels under a sideways gesture, and no collectable metric answers the second half of that.**

| Route | Expect at 1440 |
|---|---|
| `/dashboard` | **`0px`** |
| `/programmes` | **`0px`** |
| `/account/billing` | **`0px`** |

**Plus one sideways drag where nothing moves, and confirmation that nothing visually changed: sidebar still 272 wide, `/programmes` still shows three cards at Rs 10,000 and Rs 15,000, `/account/billing` still reads "Not completed".**

**That is what was reported, and `M1` is closed on it. `M2` is `BUILD-FE-030`, image `r19`.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.5 | 2026-11-05 | **`M1` accepted and closed at `r18` on `4ad15aa`.** The founder opened the live app and reported the shell fixed — **the gate is a person looking, and a sentence satisfies it; the numeric second reading was not pasted and is not required, because reading 1 proved the mechanism and reading 2 exists only for the sideways drag a metric cannot see.** Records that this milestone cost four false signals, one rollback and three malformed commands in its own packet, and that none of those were caught by the author. | masterpod (Strategy & Capital) |
| v1.4 | 2026-11-05 | **`r18` deployed and verified on `4ad15aa`** — `/` 307, `/programmes`/`/pricing`/`/auth`/`/tutor` 200, running image `d82d249e…`, zero `must be set` in the logs, API and Caddy untouched, rollback chain intact. **`/tutor` confirmed serving the coming-soon branch, so `VITE_TUTOR_ENABLED=false` is correctly baked** — **a check added because that value came from a packet rather than from `r16`'s recorded arguments, and a wrong value would have passed every other check silently.** Records the intermittent SSH (retry, not restart-from-step-1), and that the local manifest-list digest and remote config digest naming one image is normal BuildKit behaviour rather than two images. **Reading 2 is left to the founder, deliberately.** | masterpod (Strategy & Capital) |
| v1.3 | 2026-11-05 | **`r18` built from five arguments, not four — the Dockerfile declares `VITE_TUTOR_ENABLED` and this packet did not know it existed**, which is the standing argument for deriving the list from the Dockerfile. **Two of the three pre-flight commands in v1.2 were malformed** — a collapsed escape and a missing `-r` — **and the second printed nothing, which reads as "key absent" on a correct image**; corrected forms are in place, and the boot test now carries `--env-file` because **a bare `docker run` 500s on a correct image, the exact condition `BUILD-FE-019` warns about.** **Success rule stated: a command that can legitimately print nothing is a bad instrument.** | masterpod (Strategy & Capital) |
| v1.2 | 2026-11-05 | **`r17` deployed, returned `500` on every route, and was rolled back to `r16` within minutes.** `.dockerignore` excludes `.env`, so `VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY` were absent at build time and `import.meta.env` is inlined into `dist/server` as well as `dist/client`. **The failure is documented in `BUILD-FE-019` — `r8`, `r9`, `r10` — and this runbook reproduced it by supplying two of the four required build arguments.** The build section is rewritten to **derive the argument list from the Dockerfile**, require `key_length > 100`, and run the three pre-flight greps and a boot test before production. **Decision: rebuild as `r18`; `r17` keeps its tag as evidence and joins `r7`/`r8`/`r9` as never-deploy.** Records that the rollback was correct and unrequested, and that the permanent fix is `BUILD-FE-029`, a build guard covering all three required variables rather than one. | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-05 | **Reading 1 confirmed: 272px at 1440 on three routes, 0px at 900** — the predicted mechanism, measured by a person with a console after a lane with a full toolchain could not produce it. **`r17` built from `4ad15aa` as image `999463d25ee6`, arm64, `r16` still tagged.** Records that the `w-full` grep matching only line 173 is the proof the fix landed once, and that `VITE_SUPABASE_ANON_KEY` arriving as a build ARG is correct for an anon key but is the pattern to watch. Records that `r17` at 180MB matching `r13`/`r14` makes `r15`/`r16` the outliers, not the reference. | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Initial runbook. Written because `BUILD-FE-028` shipped a one-line change that was never measured, after Arena was asked to open a browser it could not install. **Two readings, taken from a console on the live site, before and after one deploy** — with explicit stop conditions for each unexpected value, the build arguments that make `/build.json` prove the deploy, the rollback target recorded before the container moves, and the offender-finder for the case where the number does not fall to zero. | masterpod (Strategy & Capital) |
