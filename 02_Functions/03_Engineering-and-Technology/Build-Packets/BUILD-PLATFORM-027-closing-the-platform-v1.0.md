---
title: "BUILD-PLATFORM-027 — Closing the platform: the dashboard fault, the API-driven catalogue, onboarding v2, and the account screens"
version: v2.7
status: active
date: 2026-11-05
owner: Engineering
agent_scope: internal-exclude
related:
  - "[[BUILD-PLATFORM-026-programme-identity-and-account-surfaces-v1.0]]"
  - "[[BUILD-CATALOGUE-021-two-programmes-and-pricing-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
tags: [build, platform, dashboard, catalogue, onboarding, account]
---

# BUILD-PLATFORM-027

**RUNS ON: `academy-frontend`** (A, B, D in part) · **`academy-api`** (A, B, D) · **`academy-platform`** (C, migration only).
**Every layout decision is deferred to the design workstream, which runs after this packet closes.** **No card, spacing, breadcrumb or accordion decision is in here.**

---

## PART 0 — The state this packet starts from

| Object | State |
|---|---|
| Migration `20261104225141` | **applied and verified** |
| API | **`r3` live at `aa239d9a`** — programmes, syllabus, interest, preferences, billing, admin re-trigger, profile fields |
| Frontend | **`r13` live** — the GST claim is gone from every surface, `0` matches on all three public routes |
| Build provenance | **closed** — `/build.json` emits the commit |
| Database | 2 programmes · 16 enrolments (15 `grandfathered`, 1 pending) · 20 profiles at `onboarding_version` 1 · 80 consent events |

**Five things remain. They are listed in the order they must be done, not the order they are interesting.**

---

## PART A — The dashboard fault, diagnosed before it is fixed

### A.1 — What is known, and what that already excludes

**Observed:** signed in, `/dashboard` returns 200, the programme prices do not render. **The only error text seen is `Missing or invalid Authorization header` from API calls.**

**One inference is available without any further evidence, and it is decisive about the class of fault:**

> **The FDE price on the dashboard renders from `FDE_ENTRY` in `src/lib/curriculum/programmes.ts` — a static constant compiled into the bundle. It has no dependency on any fetch.**

**Therefore a missing FDE price cannot be a data problem.** **It means the section never reached render.** **Two mechanisms produce that, and they are distinguishable by reading code:**

1. **The component returns early or an error boundary swallows the tree** when an authenticated fetch rejects — so everything below the failure point is absent, including static content.
2. **The section renders, but a conditional gate above it is false** — e.g. it is wrapped in a `data ? … : null` whose `data` is the failed fetch.

**Both are session-related, both are frontend, and neither requires a Network tab to identify.** **`PART A` is a code-reading task first.**

### A.2 — The four things to read, in this order

| # | Where | What the answer rules out |
|---|---|---|
| 1 | the dashboard route component | **whether anything above the price section can fail closed** |
| 2 | the fetch wrapper / API client | **whether a missing token is silently swallowed rather than surfaced** |
| 3 | the configured API base URL | **whether it points at `api.quintt.co.in` or at a relative path that Caddy does not proxy** |
| 4 | `ALLOWED_ORIGINS` on the API | **whether the request is being refused at CORS, which presents as a failed fetch, not a 401** |

**A CORS refusal and a missing token produce the same empty page and different console output.** **Reading `ALLOWED_ORIGINS` against the browser origin settles which, without asking anyone to open a developer tool.**

### A.3 — Acceptance

- **A named cause, quoted from the code**, not a hypothesis.
- **The fix touches one file where possible.**
- **Static content must not depend on a network call.** **If the price section is gated behind fetched data, that gate is the bug** — a price compiled into the bundle never needs permission to render.

---

## PART A.0 — MEASURED: THERE IS NO SESSION FAULT

**Founder ran the page's own resource timings on `/dashboard`, signed in:**

```
performance.getEntriesByType('resource').filter(r=>r.name.includes('/v1/')).map(r=>r.responseStatus)
(32) [200, 200, 200, ... 200]
```

**Thirty-two of thirty-two authenticated calls returned `200`.** **No `401`. No `0`. No failed request.**

**Therefore Part A is not:**
- a session fault — **the token exists and is attached**
- a CORS fault — **a refused request never produces a 200 status**
- a data fault — **the data arrived**

**And the `Missing or invalid Authorization header` text that drove two rollbacks was the headless harness, which had no session.** **It was never a product fault.**

### A.0.1 — The expectation that created the defect

**Part A originally read "confirm both programme prices render on `/dashboard`."** **That was wrong, and it is the root of this entire episode.**

**`/dashboard` carries one price: the FDE card inside the "More programmes are coming" section, alongside two locked placeholders.** **There is no AI Governance price on that page — that belongs to the catalogue and to the learner's own programme panel.**

**So a person asked to confirm two prices on a page that shows one reports "both prices missing," and every downstream action followed from that.**

**This is the third time a prompt in this workstream created the defect it then chased:**

| Prompt | Assumed | Reality |
|---|---|---|
| RLS probe | tenant at top level | `current_tenant_id()` reads `app_metadata` |
| Dashboard check | a headless run has a session | it does not |
| Price confirmation | two prices on `/dashboard` | one price, two placeholders |

**The pattern is consistent: asking a tool to confirm an outcome that was assumed, rather than to describe what it observed.** **Every one of the three cost between one and three deploys.**

### A.0.2 — What Part A becomes

**Part A is now a source check, not a diagnosis.** **Two questions, both answerable by reading one file:**

1. **Does the FDE card on `/dashboard` render a price from `FDE_ENTRY` today?** **If it does, there is no defect and Part A closes.**
2. **If it does not, what gates it?** **Static content that fails to render while 32 calls return 200 has exactly one shape: a conditional whose value is not what the JSX expects.**

**Acceptance for Part A is therefore downgraded from "fix the dashboard fault" to "confirm the dashboard price renders, and if it does not, name the gate in one quoted line."** **A part that starts by assuming a fault should be allowed to conclude there isn't one.**

## PART A.1 — CLOSED, NO DEFECT

**The dashboard price line, quoted verbatim:**

```tsx
<p className="mt-3 font-sans text-t-base font-semibold text-ink">{FDE_ENTRY ? formatPrice(FDE_ENTRY) : null}</p>
```

**`FDE_ENTRY` comes from the static `CATALOGUE` constant, not from fetched data.**

**Therefore: the dashboard price is correct, it always rendered, and there was never a fault to diagnose.**
The only conditional in that line is a null guard on a compile-time constant — it cannot evaluate false.

### A.1.1 — What Part A cost, itemised

| Consequence | Cause |
|---|---|
| `r13` rolled back twice | a headless check with no session was treated as evidence about the build |
| Four deploys to ship one string | the same check gated a change it could not describe |
| `N-421` escalated from a note to an exposure | the public catalogue route was treated as newly dangerous while the dashboard was being investigated |
| A week of suspicion at the session layer | a `401` that no real browser ever produced |

**All of it traces to one sentence in one prompt: "confirm both programme prices render on `/dashboard`."**

### A.1.2 — What survives, and it is not nothing

**`32 of 32` authenticated calls at `200` on `/dashboard`.** **That is the first end-to-end proof that a real learner session works against `r3` with `r13` in front of it.** **That fact had never been established — every prior check of it was either headless or a `psql` simulation.**

**Part A is recorded as `CLOSED-NO-DEFECT`, not as "fixed".** **A part that opens by assuming a fault must be allowed to close without finding one, or it will manufacture work.**

## PART B — The catalogue leaves the constants file

### B.1 — Why this is now the highest-value item

**`/v1/programmes` is live and authoritative. `academy-frontend` still imports `CATALOGUE` from `programmes.ts`.** **Nothing reads the table.**

**The original defect was never "the price is wrong."** **It was that a constants file was the only source, so surfaces disagreed.** **The table exists so a price changes in one place — and it is not yet read.** **Every day this stays open, the two can drift, and the database becomes a third opinion rather than the source.**

### B.2 — The change, scoped

| Surface | Today | After |
|---|---|---|
| `/programmes` cards | `CATALOGUE` constant | `GET /v1/programmes` |
| dashboard FDE card | `FDE_ENTRY` constant | `GET /v1/programmes` |
| `/programmes/fde` syllabus | `FDE_STRANDS` constant | `GET /v1/programmes/fde/syllabus` |
| `/programmes/fde/enrol` price | `FDE_ENTRY` constant | `GET /v1/programmes/fde` |

**What stays a constant, deliberately:** **the FDE syllabus titles and chapter IDs have no other home** — they live in `fde-syllabus.ts` on the API side and are served from there. **The frontend should stop owning a second copy.**

**The fallback rule:** **if the API is unreachable, the page must render a stated unavailable state, not a stale price.** **A stale price is the defect this part exists to remove.**

### B.3 — Acceptance

- **One source.** **`grep` must show no price literal anywhere in `src/`.** **A hard-coded `1000000` or `1500000` in a component is a regression, not a shortcut.**
- **A price change made in the database appears on the site after the cache window, with no deploy.**
- **Removing the constants file's price fields does not break `tsc`.**

---

## PART B.1 — STEP 2 IS BUILT: `dee4f5f` / PR #19

**Five surfaces read the catalogue from the API now, not the four the packet named.**

| Surface | Reads |
|---|---|
| `/programmes` | `GET /v1/programmes` |
| `/dashboard` FDE card | `GET /v1/programmes` |
| `/programmes/fde` | `GET /v1/programmes/fde/syllabus` |
| `/programmes/fde/enrol` | `GET /v1/programmes/fde` |
| **`/pricing` and checkout** | **the same — added because the inventory found price literals there too** |

**That widening is correct.** **The packet named four call sites from a grep of `CATALOGUE`; the implementation grepped for price literals and found two more.** **The second method is the right one** — **a literal is the defect, not an import.**

**Verified:** `build` and `typecheck` pass · **zero matches for `listMinor`, `formatPrice`, `formatMinor`, `1000000`, `1500000` in `src`** · the unavailable state observed in a browser with the API down, showing `Price unavailable` and a retry, with no crash and no fallback price.

### B.1.1 — The acceptance check, honestly

**The packet asked: change a price in the database, reload, see it without a rebuild. That was not run — both local PostgreSQL instances lack `public.programmes`, and the local API is unavailable.**

**It is structurally satisfied anyway.** **With zero price literals anywhere in `src`, there is no value the page could render except the one the API returned.** **That is stronger than a single demonstration, because it holds for every surface rather than one.**

**A runtime demonstration is still worth having, and there is exactly one safe way to do it:**

> **`fde` is `status = 'locked'` and not purchasable.** **Change `1500000` to `1499900`, load `/programmes`, confirm the FDE card shows the new figure, revert, confirm it returns. Keep the window under a minute.**

**Doing this on `ai_governance` would mean a live, sellable programme briefly advertising a wrong price — the exact fault this workstream spent a week removing.** **If the founder prefers not to touch production at all, the check is recorded as NOT RUN with its reason, never as passed.**

### B.1.2 — The pre-merge gate nobody has checked

**`VITE_*` variables are baked into the bundle at build time. They are not read at runtime.**

**`/opt/academy/env/frontend.env` contains `NODE_ENV`, `PORT`, `SUPABASE_URL`, `SUPABASE_ANON_KEY`.** **No API base URL.**

**So if the implementation introduced `VITE_API_BASE_URL` and the Docker build does not receive it, production renders `Price unavailable` on every surface while local development works perfectly.** **Pages load, cards render, prices say unavailable — a quiet failure that hides behind a green build.**

**Check before merging:** **grep the built bundle for the API host**, or confirm the Dockerfile takes it as a build argument the way `VITE_GIT_SHA` now does. **Either answer is fine; not knowing the answer is not.**

## PART B.2 — THE BUILD GATE IS CLOSED, AND THE MERGE HAS A SECOND HAZARD

### B.2.1 — Check 1, proven by grep

| Build | `api.quintt.co.in` in `dist` |
|---|---|
| `VITE_API_BASE_URL=https://api.quintt.co.in` | **found** — `dist/client/assets/client-DUcS9jdE.js` and `dist/server/assets/client-B21pFY9Z.js` |
| unset | **absent** |

**Wiring is now present:** `Dockerfile` declares `ARG VITE_API_BASE_URL` and sets `ENV` before the build; `publish.yml` passes `--build-arg VITE_API_BASE_URL=https://api.quintt.co.in`.

**That is the right proof** — **not "we set it", but "it is in the artefact, and here is the artefact without it".**

### B.2.2 — The fallback is the remaining weakness

```ts
import.meta.env.VITE_API_BASE_URL || 'http://localhost:3099'
```

**A localhost URL, not a relative path.** **So a build that loses the argument does not fail loudly and does not fall back to something safe: it ships a bundle that points at a developer's machine, and every price reads `Price unavailable` in production behind a green build.**

**The grep proof covers today's build.** **It does not cover tomorrow's.**

**The honest fix is one line and it belongs in this packet:** **in production mode (`import.meta.env.PROD`), treat an unset `VITE_API_BASE_URL` as a build error rather than a default.** **A build that cannot reach an API should not produce an artefact.**

**Not urgent, because the wiring is correct today.** **Worth doing, because the failure mode is invisible and this workstream has now met three invisible failure modes in a week.**

### B.2.3 — The second hazard, and it is more serious

**Copilot reports that `VITE_GIT_SHA` wiring is absent from `build-027-step2`'s `Dockerfile` and `publish.yml` — and that it searched specifically in order to mirror it.**

**That fix was merged as `dd6432a9` and closed `N-432`.** **Both PRs are in `academy-frontend`.**

**Most likely explanation: `build-027-step2` branched from `main` before `dd6432a9` landed**, so it edits a `Dockerfile` that predates the provenance argument.

**Why that matters at merge time:** **both PRs touch the same two files.** **An auto-merge that keeps the new `VITE_API_BASE_URL` argument and drops the `GITHUB_SHA` one would silently reopen `N-432` — on the day that fix is most needed, because the deploy it protects is the next one.**

**Also unexplained and worth naming rather than assuming additive: PR #19's head is now `0c5e7f6`; the earlier report named `dee4f5f`.** **Two commits on one branch is fine. Not saying why is how a merge acquires a surprise.**

**Before merging #19:**

1. **Confirm the branch contains `dd6432a9`** — or rebase it onto `main`.
2. **After the merge, grep for BOTH:** `ARG VITE_GIT_SHA` **and** `ARG VITE_API_BASE_URL` in `Dockerfile`; **both** `--build-arg` lines in `publish.yml`.
3. **Build once and confirm `/build.json` still reports the commit.** **If it 404s or is empty, `N-432` has reopened and the merge should be reverted.**

### B.2.4 — Check 2, closed

**Live API:** `ai_governance` **1,000,000** / `live` · `fde` **1,500,000** / `locked`.
**Local page rendered exactly:** `Rs 10,000` and `Rs 15,000`, **no tax wording, no additional price.**

**Established:** the page reads the API, formats minor units correctly, distinguishes live from locked, and renders nothing the API did not send. **The only unestablished link is a live database edit, deliberately not performed on a sellable programme.**

**Incidental and worth keeping:** **port 5174 was refused by `ALLOWED_ORIGINS` while 5173 succeeded.** **The allowlist is origin-exact — correct behaviour, and it means any future preview port must be added deliberately rather than hoped for.**

## PART B.3 — BOTH GATES CLOSED, AND THE HAZARD WAS REAL

### B.3.1 — The branch did predate the provenance fix

**Confirmed before merging:** **`build-027-step2` did not contain `dd6432a9`.** **Merging `origin/main` (`e3d3706`) produced conflicts in exactly the two files predicted — `Dockerfile` and `publish.yml` — and nowhere else.**

**That is the whole argument for checking ancestry before a merge rather than after.** **Had it auto-merged cleanly, one build argument would have survived and the other would not, and nothing would have reported it.**

**Merge commit `0f31e750`. Ancestry now reads `contains dd6432a9`.**

### B.3.2 — Both arguments, greppable

```
Dockerfile
  9   ARG VITE_API_BASE_URL
 13   ENV VITE_API_BASE_URL=${VITE_API_BASE_URL}
 14   ARG VITE_GIT_SHA=unknown
 15   ENV VITE_GIT_SHA=$VITE_GIT_SHA
 20   && printf '{"git_sha":"%s"}\n' "$VITE_GIT_SHA" > dist/client/build.json

publish.yml
 19   docker build --build-arg VITE_API_BASE_URL=https://api.quintt.co.in \
                 --build-arg VITE_GIT_SHA="$GITHUB_SHA" -t "$IMG" . && docker push "$IMG"
```

**Both names in both files.** **Neither replaces the other.**

**`ARG VITE_GIT_SHA=unknown` is the correct default** — **a local build reports `unknown` rather than asserting a commit it cannot know.** **Honest absence beats a confident guess.**

### B.3.3 — Provenance proven by construction

**A build of the `builder` stage reported:**

```json
{"git_sha":"0f31e7500e69f0f69bb1af66190e38c1ef9aedf4"}
```

**Its own merge commit.** **The image can now name what it was built from — which is the difference between a rollback and archaeology.**

### B.3.4 — The localhost fallback is now a build failure

**In production, an unset `VITE_API_BASE_URL` exits `1` with `Error: VITE_API_BASE_URL must be set for production builds`.** **Set, the build succeeds.** **`localhost` survives only as a development fallback, which is the only place it is safe.**

**This closes the quiet-failure class from B.2.2 properly.** **A build that cannot reach an API now produces nothing, instead of producing a site whose every price says unavailable.**

### B.3.5 — Where the packet stands

| # | Step | State |
|---|---|---|
| **1** | Dashboard fault | **CLOSED — no defect** |
| **2** | Catalogue reads from the API | **BUILT, gates closed — PR #19 safe to merge** |
| **3** | Onboarding v2 + version constant, one release | **next** |
| **4** | Profile · Preferences · Billing, functional and unstyled | open |
| **5** | `N-421` — global or per-tenant catalogue | **the founder's decision** |

**What this stretch added, in one line: the database is the only source of a price, the build cannot ship a bundle pointing at localhost, and an image can name the commit it came from.**

**None of the three is visible to a learner. All three are the difference between a platform that can be trusted to change and one that cannot be changed safely.**

## PART B.4 — `r14` IS LIVE: THE CATALOGUE HAS ONE HOME

| Fact | Value |
|---|---|
| Merge commit | **`540a1165cede68c3823583cf0501061d81c9d2e3`** |
| `build.json` | **`{"git_sha":"540a1165…"}`** |
| Client bundle | **`api.quintt.co.in` present** |
| Live image | `sha256:6f1720f6…` (`linux/arm64`), container `9c1fe986e0e3` |
| `/build.json` | **200**, expected SHA |
| `/programmes` · `/pricing` · `/programmes/fde/enrol` | **200 · 200 · 200** |
| `GST` matches | **0 · 0 · 0** |
| `Price unavailable` matches | **0 · 0 · 0** |
| Founder | **three cards, Rs 10,000 / Rs 15,000 / Rs 15,000, no GST wording, a price on every card** |

**Steps 1 and 2 are closed and deployed.** **The catalogue has read from the database on production for the first time.**

### B.4.1 — What actually changed

**The visible change is that GST disappeared.**

**The structural change is that the price has one home.** **Before today the database held two programme rows that nothing read — which made it a third opinion, not a source.** **The chain is now closed end to end:**

```
programmes table -> GET /v1/programmes -> five surfaces -> rendered price
```

**No price literal anywhere in `src`. A build that refuses to exist without an API URL. An image that names the commit it came from.** **The catalogue workstream was opened because three surfaces disagreed about a price; they now have one to disagree about.**

### B.4.2 — The false rollback, and why it is worth recording

**A case-insensitive `grep -i GST` matched lowercase `gst` inside `gstatic`** — the Google static-asset host that any page with a web font will reference. **It reported matches, the deploy was reversed, and the case-sensitive check then showed zero on the same page.**

**`grep -i` is not a stricter test than `grep`. It is a different test, and on a page that loads Google assets it is a wrong one.**

**This is the fourth false signal in this workstream** — after the top-level tenant claim, the headless dashboard check, and the two-prices expectation. **All four were checks that looked more thorough than they were.** **The pattern is worth naming because the next check will feel equally responsible at the moment it is written.**

## PART B.5 — THE `r15` ROLLBACK WAS TRIGGERED BY CHECKS THAT WERE NEVER BASELINED

**`r15` built, stamped its own SHA, contained `api.quintt.co.in`, and then failed four smoke checks and was rolled back.**

| Check | Result | Actually a failure? |
|---|---|---|
| `/build.json` | **200**, `d69b4f9` | **pass — the artifact is the code** |
| `/` | **307** | **unknown — an app's own redirect, and curl without `-L` reports it as a status** |
| `/programmes` | **200**, no price text in raw body | **unknown — never measured on `r14`** |
| `/pricing` | **200**, no price text in raw body | **unknown — never measured on `r14`** |
| `/login` | **404** | **unknown — I invented that path** |

**Zero of the four failures is proven.** **Every one of them is a check whose expected value I wrote from memory, against a baseline I never captured.**

### B.5.1 — This violated a rule already written down

**The standing constraint in this workstream is explicit: *do not roll back on a check the baseline also fails.***

**I wrote the gate in `PART B.4`'s pattern and then checked it against nothing.** **`r14` was verified by the founder *in a browser* — three routes, three prices, zero `GST`.** **It was never verified by `curl`.** **So `/` returning 307 on `r14` is entirely likely and I have no idea either way.**

**A 307 from `/` is what a signed-out visitor is *supposed* to get from a dashboard-first app.** **`/login` returning 404 is what a wrong path returns.** **Both were predictable, and both were predicted wrong by the checklist rather than by the code.**

### B.5.2 — The three signals that the artifact was sound

**These are stronger than the four that failed, and they were available before the rollback:**

1. **`/build.json` returned the exact commit that was built** — the `VITE_GIT_SHA` stamp worked, which is the defect `PART B.3` closed.
2. **The client bundle contained `api.quintt.co.in`** — the build-arg reached the artifact, which is the defect `PART B.2` closed.
3. **`/programmes` and `/pricing` both returned 200** — the routes exist and resolve.

**The rollback discarded a build that had done the two things the previous two parts of this packet were written to fix.**

### B.5.3 — Why prices missing from raw HTML proves nothing

**`r14`'s prices were confirmed by a human looking at a rendered page.** **Whether they appear in the server-rendered shell depends on whether the catalogue is fetched at render time or after hydration — and nobody has ever measured that.**

**So "no price text in the raw body" is a statement about the rendering strategy, not about the price.** **It is the `gstatic` mistake again in a new costume: a check whose result depends on something other than what it claims to test.**

### B.5.4 — The method that should have been used, and now must be

**Baseline first, deploy second, diff third.**

1. **Capture the live `r14` responses** to the exact URLs the gate will use — status codes, with and without `-L`, and the redirect `Location` header.
2. **Record `/login`'s actual path** by finding it in the router, not by guessing it.
3. **Deploy `r15`.**
4. **Diff against the baseline.** **Only a *difference* is a failure.** **A check that fails on both is not a regression — it is a wrong expectation, and it was always wrong.**

**Seventh false signal in this workstream, and the second consecutive one that was self-inflicted rather than environmental.** **The pattern is now unmistakable: I keep writing checks that measure my memory of the system instead of the system.**

## PART B.6 — `r15` IS LIVE, AND THE BASELINE GATE WAS THE WHOLE FIX

**The gate that worked is the one that compares, not the one that asserts.**

| Path | `r14` baseline | `r15` post-deploy | Result |
|---|---|---|---|
| `/` | **307** → `/auth` | **307** → `/auth` | **SAME — pass** |
| `/programmes` | 200 | 200 | **SAME — pass** |
| `/pricing` | 200 | 200 | **SAME — pass** |
| **`/auth`** | **200** | **200** | **SAME — pass** |
| `/build.json` | 200, `540a1165…` | 200, **`d69b4f9…`** | **changed, as required** |

**`/` was 307 all along.** **`/auth`, not `/login`, was the sign-in route all along** — defined in `src/routes/auth/route.tsx`, and found by reading the router rather than by guessing. **The previous rollback was triggered by two checks that a five-minute baseline would have refuted.**

**With `-L`, `/` resolves to 200 through `/auth`:** **the redirect is the app working, not failing.**

**Prices, verified the way they were verified the first time:** **the live API returned two rows at `1,000,000` and `1,500,000` minor units, and the `r15` browser rendered Rs 10,000 and Rs 15,000 on `/programmes` and ₹10,000 on `/pricing`.** **Rendered, in a browser. Not inferred from HTML.**

**Rollback intact: `r14` `sha256:6f1720f6…`, `r13` `sha256:03bf9506…`.** **API still `r4`, Caddy untouched.**

### B.6.1 — The onboarding gate: what is now live and what is still unproven

**`r15` is live, so the version-2 gate is live.** **Every profile in the database is at version 1; the re-ask therefore begins the moment any completed learner signs in.**

**What is proven:** the API accepts `version: 2` and returns `onboarding_required: false`, version 2, a later completion, preserved `onboarding_previous`, and a working admin re-trigger — **all measured against `r4` on a real profile.** **The frontend's gate predicate was tested four ways and submits through the same endpoint.**

**What is not proven:** **the two halves composing in a browser, live.** **No authenticated session was available as the test learner, and the available QA logins do not match that profile.**

**This is the right way to be stuck.** **The alternative — borrowing a real learner's session to complete a wizard on their behalf — would have proved the loop doesn't occur by changing someone's answers to find out.** **Declining it was correct, and it is the one place in this packet where "not verified" is genuinely better than the verification.**

**The residual risk is narrow and named:** **if the frontend gate mis-evaluates, a learner can be sent to onboarding repeatedly.** **Both halves are individually proven, the failure mode is visible within one sign-in, and recovery is a single `UPDATE` on `onboarding_version` — but it is a loop, and loops are what `N-423` was written about.**

**So: the first real learner to sign in after `r15` is the test.** **Someone should be watching, and it should be today.**

## PART B.7 — THE THIRD CARD DID NOT BREAK. `PART B.2` DELETED IT, AND I WROTE `PART B.2`.

**The founder looked at `/programmes` and saw two cards.** **The heading above them reads "Three ways to enrol."** **The page is asserting a card it no longer has.**

### B.7.1 — The mechanism, exactly

**Two decisions in this vault collided, and both were mine:**

| Decision | Source | Consequence |
|---|---|---|
| **`/programmes` cards render from `GET /v1/programmes`** | **`PART B.2` scope table** | **the table has two rows, so the page has two cards** |
| **the bundle is two enrolments, not a third programme** | **`BUILD-CATALOGUE-021` A.1, ruled** | **the bundle is not, and must not become, a row in `programmes`** |

**Together: the third card had no source.** **It was a constant in `programmes.ts`, the constants file was removed, and nothing replaced it because the ruling says it does not belong in the table the replacement reads.**

**And the acceptance criterion made it illegal to restore the obvious way:** ***"`grep` must show no price literal anywhere in `src/`."*** **The bundle's price could not be a literal, and could not be a programme row.** **The card had nowhere left to live.**

### B.7.2 — Why no check caught it

**Every gate in `PART B.2` measured a thing that got better:**

- **no price literal** → **it passed, precisely because the third card was gone**
- **one source** → **it passed, precisely because the third card was gone**
- **a price change appears without a deploy** → **passed, for the two cards that remained**

**The card was deleted by a change that satisfied every criterion written for it.** **This is the eighth false signal in this packet and the first that removed a feature while turning a test from red to green.** **A gate that can only be satisfied by deletion will eventually be satisfied by deletion.**

**And the tell was on the page the whole time, in the heading I did not re-read: "Three ways to enrol."** **Copy that states a count is a cheap invariant. Nobody checked that the count matched the cards.**

### B.7.3 — The fix: an offer is not a programme, and needs its own row

**The bundle needs a home that is neither a constant nor a programme.** **It is an offer: something sold, composed of programmes, priced on its own.**

**Created 5 Nov, applied and verified:**

```sql
create table public.offers (
  sku text primary key, label text not null, tagline text,
  price_minor integer not null check (price_minor >= 0),
  currency text not null default 'INR', includes text[] not null default '{}',
  status text not null default 'draft' check (status in ('draft','live','locked')),
  sort_order integer not null default 0,
  created_at timestamptz not null default now(), updated_at timestamptz not null default now()
);
alter table public.offers enable row level security;
create policy offers_read_all on public.offers for select using (status <> 'draft');
grant select on public.offers to anon, authenticated;
insert into public.offers values
  ('bundle','Both programmes','AI Governance included free',1500000,'INR',
   array['ai_governance','fde'],'live',3, now(), now());
```

**Verified after applying:** **one row** — `bundle` / `Both programmes` / `AI Governance included free` / **`1500000`** / `INR` / `includes {ai_governance, fde}` / `live` / `sort_order 3` — **and one policy, `offers_read_all`, `using (status <> 'draft')`, `select` granted to `anon` and `authenticated`.**

**Global, for the same reason the catalogue is: nobody owns it.** **No `tenant_id`, and none should be added.**

**Price `1500000` is not invented — it is `BUILD-CATALOGUE-021` D.1's ruled bundle price, the same figure the card showed before the constants file was removed.** **GST stays off the card, per the 5 Nov ruling.**

### B.7.4 — The three cards, restored, and the invariant that would have caught it

| Card | Source | Price | Action |
|---|---|---|---|
| **AI Governance** | `programmes` row, `live` | **Rs 10,000** | **Start now** |
| **Forward Deployed Engineer** | `programmes` row, `locked` | **Rs 15,000** | **View syllabus** |
| **Both programmes** | **`offers` row, `live`** | **Rs 15,000** | **Enquire → Support** |

**New gate, and it is the one that was missing:** **the number of cards rendered must equal the number the heading claims.** **"Three ways to enrol." rendered above two cards is a defect detectable without a database, a deploy or a session — and it survived two releases because nobody compared a sentence to a count.**

### B.7.5 — The card is built: frontend PR #22, API PR #18

**`GET /v1/offers` exists and was proven unauthenticated against the live database — `200`, a direct array, one offer: `bundle`, `1500000`, `includes ["ai_governance","fde"]`.** **Frontend fetches programmes and offers together, reuses the programme price formatter, and links Enquire to `/support`.**

**The rendered check is the one that matters, and it is the one that was missing all along:** **heading "Three ways to enrol.", three cards, ordered AI Governance → FDE → Both programmes, Enquire to `/support`.**

**The failure path was exercised rather than assumed:** **with offers unavailable the grid renders three entries including "Offer unavailable", both programme cards survive, and no guessed price appears.** **The stated-unavailable rule from `B.2` holds on the third card too.**

**Deployment order is the API's:** **`/v1/offers` must be live before the frontend card ships, or the card renders its unavailable state in production.** **Graceful, not broken — and still the wrong order.**

### B.8 — `r5` AND `r16` ARE LIVE: THE PAGE THE FOUNDER COMPLAINED ABOUT NOW HAS THREE CARDS

**The defect that started `PART B.7` is closed in production.**

| | Before | After |
|---|---|---|
| `/programmes` cards | **2** | **3** — AI Governance, Forward Deployed Engineer, **Both programmes** |
| heading | "Three ways to enrol." | **"Three ways to enrol."** |
| cards vs heading | **3 claimed, 2 rendered** | **3 and 3** |

**API `r5` = `c421a60`; frontend `r16` = `1e5c1d1`.** **Rollbacks kept: API `r4` `sha256:530c4a4d…`, `r3`; frontend `r15` `sha256:a666f73c…`, `r14`, `r13`.** **Only the two services were recreated — no migration, no database write, no Caddy change.**

**`GET /v1/offers` went from `404` at baseline to `200` after:**

```json
[{"sku":"bundle","label":"Both programmes","tagline":"AI Governance included free",
  "price_minor":1500000,"currency":"INR","includes":["ai_governance","fde"],
  "status":"live","sort_order":3}]
```

### B.8.1 — The one change that was reported instead of waved through

**`/v1/programmes` gained `sort_order` on each row — additive, from PR #18, needed to order programme and offer cards together.** **The executor reported it as a difference rather than marking the route "Same".**

**That is the gate working exactly as `PART B.5` and `B.6` designed it:** **baseline, deploy, diff — and then *state* the difference instead of rounding it.** **An additive field is the benign kind of change, but "benign" is a judgement that should be made by the person reading the diff, not by the person summarising it.**

**One thing to watch and not to fix:** **`sort_order` is now served to the browser on programme rows and it is also what orders the grid.** **A programme whose `sort_order` collides with `bundle`'s `3` will order unpredictably.** **Today the two programmes carry their own values and the grid rendered in the intended order, so this is a note rather than a defect.**

### B.8.2 — What is closed, and what is not, in the catalogue

**Closed:** the third card exists, reads from a table, has no price literal, reuses the shared formatter, links Enquire to `/support`, and degrades to a stated "Offer unavailable" line rather than a guessed price.

**Not closed, and deliberately:** **Enquire goes to Support rather than a checkout.** **A bundle that cannot yet be bought must not present a Buy button** — the same reasoning that makes FDE's card say "View syllabus".

---

## PART C — Onboarding v2, and the version bump that rides with it

### C.1 — Why the two cannot be separated

**`CURRENT_ONBOARDING_VERSION` is `1` today, deliberately.** **All 20 profiles are at version 1, so raising the constant to 2 asks every learner to re-answer.** **The constant is the wizard's release note.** **Bumping it without a wizard produces the unbreakable loop that `N-423` records.** **Bumping it with the wizard produces the single re-ask the founder ruled for.**

### C.2 — The wizard's shape

**Question one is the branch. It is not a nicety — the live data has 13 enterprise-flavoured and 4 education-flavoured profiles, and the education questions are the minority case.**

| Branch | Asks | Does not ask |
|---|---|---|
| **Individual** | role title, industry (enum), experience band, goal, AI familiarity | company, team size, institution, year |
| **Organisation** | organisation name, industry (enum), team size, role, management level, goal | institution, year, stream |
| **Student** | institution name, institution type (enum), year, stream, goal | company, team size, management level |

**Every enumerable answer is an enum.** **`Other` requires a typed value — no bare `Other` rows, because `It` / `IT` / `test` is what free text produced.**

### C.3 — What the save must do

**Through `POST /v1/profile/onboarding`, which already exists and was proven:**
- **copies the existing answers into `onboarding_previous`**
- **merges the new answers**
- **sets `onboarding_completed_at = now()` and `onboarding_version = 2`**
- **never clears `onboarding_requested_at`** — completion later than the request is what satisfies it
- **appends consent events, never updates them**

**A pre-filled prior answer is shown, not hidden.** **The learner is being asked to correct, not to start over.**

### C.4 — The deployment pair

**One release contains: the wizard, and `CURRENT_ONBOARDING_VERSION = 2`.** **Not two releases.** **Not a migration.**

### C.5 — Acceptance

- **A learner at version 1 sees the wizard once, answers it, and is never asked again.**
- **`onboarding_required` returns `false` after completion, and `onboarding_previous` holds the prior answers.**
- **`GET /v1/profile` returns the collected fields where the profile screen can display them.**
- **A learner at version 2 is not asked at all.**
- **The admin re-trigger makes exactly one learner see it again.**

---

## PART C.1 — ONBOARDING V2 IS MERGED, AND ONE THING ABOUT IT IS UNPROVEN

**Frontend `d69b4f9` / PR #20 · API `4bea973` / PR #16. Both merged, API first.**

| What | Detail |
|---|---|
| Shape | **single screen, enum-backed, question one branches** |
| Prefill | existing answers shown, branch preselected from what the data implies |
| Submit | the existing `POST /v1/profile/onboarding` — **no client-side copy of that logic** |
| Gate | missing completion **or** version below current **or** a request later than completion |
| API change | **the version constant, and nothing else** |

**The merge order is load-bearing and was correct.** **A frontend posting `version: 2` to an API that clamps to 1 would complete the wizard, write the answers, and leave the learner `onboarding_required: true` — the loop `N-423` predicted, reachable by deploying the two halves a day apart.**

### C.1.1 — What was verified, and how

**Browser walkthrough against mocked API responses:** all three branches submitted version-2 payloads with their expected fields.
**Gate predicate tested for:** missing completion · version 1 · completed version 2 · a request timestamp later than completion.

### C.1.2 — What was not

**No write to a live learner account.** **So three things are unobserved against a database:**

1. **`GET /v1/profile` returning `onboarding_required: false` and `onboarding_version: 2` after a real submit.**
2. **`onboarding_previous` holding the prior answer keys.**
3. **The admin re-trigger making exactly one learner see it again.**

**Those three are the entire purpose of the versioned model.** **They are what separates a re-ask from a loop.** **A mocked response cannot demonstrate any of them, because the mock is the thing being tested.**

**They are verifiable without damaging anyone's answers, and the method already exists in this repo's history:** **submit as a test profile, snapshot the five columns, submit, record the result, restore exactly, and verify the restore independently** — **the pattern used for step 3 of `BUILD-PLATFORM-026`, where the restoration was checked afterwards rather than assumed.**

**Also unchanged: the API suite is 301 passed / 24 failed on a local schema that predates the migration (`profiles.phone` missing).** **A suite that fails for reasons older than the branch cannot distinguish new breakage from old, and until it is re-baselined it is not a gate — it is a mood.**

## PART C.2 — FACT 1 FAILED AT VALIDATION, AND THE TEST WAS CLEAN

### C.2.1 — What happened

**`POST /v1/profile/onboarding` returned `400 VALIDATION_ERROR`** for:

```json
{ "answers": { "role": "verify-027", "industry": "technology", "primary_goal": "verify-027" },
  "version": 2 }
```

**Facts 2 and 3 were not attempted, correctly.**

**The restore was verified column by column — `onboarding_data`, `onboarding_version`, `onboarding_completed_at`, `onboarding_previous`, `onboarding_requested_at` — all `t`. Zero consent rows added, zero `ONBOARDING_REQUESTED` audit rows.**

**So the probe proved its own safety even though it proved nothing about persistence.** **That is the right order for a probe to fail in: harmless first, informative second.**

### C.2.2 — Two candidate causes, and the likelier one is mine

| # | Cause | Consequence if true |
|---|---|---|
| **(a)** | **the body shape is wrong** — the route's schema does not accept `answers` / `version` | **the wizard fails for every real learner**; `N-463` |
| **(b)** | **my payload is invalid** — the v2 wizard made enumerable answers enums, and `role`, `industry` and `primary_goal` are exactly the fields that would be enums. **`verify-027` is not a member of any of them** | **the probe was invalid, the code is fine** |

**(b) is more likely, because I invented the values.** **A probe whose payload no learner could submit tests the schema's rejection path, not its acceptance path.**

**This is the fifth signal in this workstream that was less informative than it appeared** — after the top-level tenant claim, the headless dashboard check, the two-prices expectation, and `grep -i` matching `gstatic`. **The pattern is consistent and it is always the same shape: a check that measures something adjacent to what was intended.**

### C.2.3 — How to tell them apart in one read

**The wizard's own option list is the authority.** **Read the frontend's onboarding option definitions and the route's zod schema side by side:**

- **If the shape differs** (`answers` vs a flat body, `version` rejected as unknown under `.strict()`), **it is (a) and it is a real defect.**
- **If the shapes agree and only the enum members reject**, **it is (b), and the fix is the probe, not the code.**

**Then submit ONE payload built from the wizard's actual option values.** **If that returns 200, the pair works and `N-463` closes.**

### C.2.4 — Why this must close before `CURRENT_ONBOARDING_VERSION = 2` deploys

**If the shapes disagree, every learner who completes onboarding receives a `400`, saves nothing, and stays `onboarding_required`.** **That is `N-423`'s loop, arriving by a different route.**

**The constant is already `2` in the merged code.** **So this is no longer a hypothetical ordering risk — it is the state of `main`.**

## PART C.3 — THE 400 WAS THE DEPLOY, NOT THE PAYLOAD. AND I RANKED THE CAUSES BACKWARDS.

**Measured, from the response body itself:**

```json
{"code":"VALIDATION_ERROR","message":"Invalid request body",
 "details":[{"code":"invalid_value","values":[1],"path":["version"],
             "message":"Invalid input: expected 1"}]}
```

**`path: ["version"]`, `expected 1`.** **The deployed API was `r3` — the pre-v2 build — and it rejected `version: 2` exactly as designed.** **The payload was fine. The answers were fine. The shapes were never in question.**

### C.3.1 — What this settles

| Question | Answer |
|---|---|
| Do the frontend and API shapes agree? | **Yes.** Nested `answers` + `version` + consent booleans, both sides |
| Are there answer-value enums? | **No** — the API schema defines none; the option lists are frontend-only |
| Was `verify-027` rejected? | **No.** `verify-027` would have passed. The only rejected key was `version` |
| Was any profile written? | **No**, and verified: five original keys, version 1, original completion timestamp, `onboarding_previous` null, no request timestamp, consent rows still 3, no onboarding audit rows |

**So `N-463` closes with a verdict rather than a patch: the pair works, and the only defect was a deployment lag between two merged halves.**

### C.3.2 — The mistake worth recording

**I ranked "the body shape is wrong" as less likely than "my payload is invalid", and I did it while holding the evidence that disproved the second.**

**The tracker already said, in `N-459` and in the status line: API PR #16 merged, NOT deployed.** **I then blamed my own test data for a rejection that the undeployed PR explains exactly.** **The live API was `r3`. I knew that. I still reached for the explanation that made the code look fine.**

**That is the sixth false signal in this workstream, and the first that was self-inflicted rather than environmental** — after the top-level tenant claim, the headless dashboard check, the two-prices expectation, `grep -i` matching `gstatic`, and mocked-response persistence.

**The general lesson is narrower than "verify things": when a check fails against a system whose deploy state is known to be stale, *the stale deploy is the first hypothesis, not the last*.** **A merged PR is not a running system, and `git log` was never evidence about what answered the request.**

### C.3.3 — What was never at risk

**The frontend wizard was never live.** **`r14` predates the v2 wizard, so no learner has ever posted `version: 2` to production.** **The loop `N-423` predicted — complete the wizard, be asked again forever — was averted by the fact that only one half was ever deployed, not by anything in the code.**

**That is luck with a short shelf life.** **The version constant is `2` on `main`; the moment the frontend deploys ahead of an API that clamps to 1, the loop is real.** **The API is now `r4` and accepts `2`, so the ordering constraint is satisfied — and it should stay documented, because it will recur at every future onboarding version.**

## PART C.4 — ALL THREE FACTS HOLD. STEP 3 IS CLOSED.

**Against `r4`, on test profile `a924976d`, with a payload built from the frontend's own option lists:**

| Fact | Result |
|---|---|
| **1 — the gate closes** | `POST` **200**; `GET /v1/profile` → `onboarding_required: false`, `onboarding_version: 2`, completion later than snapshot |
| **2 — the prior answers survive** | `onboarding_previous` held **all five** original keys; `onboarding_data` held those plus the submitted branch — **12 keys** |
| **3 — the admin re-trigger re-asks** | `POST /v1/admin/users/<id>/request-onboarding` **200**; `GET /v1/profile` → `onboarding_required: true`; **data unchanged**; **exactly one** `ONBOARDING_REQUESTED` audit row |

**Independently re-checked from this side afterwards, not taken from the report:** version **1** · completion **`2026-09-24 13:01:11.937334+00`** (the exact snapshot value) · `onboarding_requested_at` **null** · `onboarding_previous` **null** · **5** data keys · **6** consent rows for the user (3 baseline + 3 appended) · **1** `ONBOARDING_REQUESTED` row in the whole table.

**So the versioned model does what it was built to do: it re-asks rather than loops, and it re-asks without destroying the answer it is replacing.**

### C.4.1 — The restore error, and why it did not become a data loss

**The first restore command failed because `psql -c` did not interpolate its variable — and the empty-output check reported success anyway.** **Cleanup then deleted the local snapshot.**

**Two things saved it, and only one of them was design:**

- **The original answers were still recoverable from `onboarding_previous` — the column the feature itself writes.** **The thing being tested turned out to be the backup of the thing being tested.**
- **`onboarding_previous` had been captured before it was overwritten, so the recovery read a value the test had produced rather than a value it had destroyed.**

**`updated_at` was the casualty: it now reads the restore's timestamp, and its prior value was in the deleted snapshot.** **It is bookkeeping — nothing in the onboarding gate reads it — but it is the one column that cannot be proven back to its snapshot state, and that should be said rather than rounded away.**

**The lesson is narrower than "be careful", and worse:** **a check that greps for empty output cannot distinguish "command produced nothing because it succeeded silently" from "command produced nothing because it failed".** **The check reported success on a command that never ran.** **Same shape as `grep -i` matching `gstatic`: a verification step that cannot fail is not a verification step.**

### C.4.2 — What deploys next re-asks every learner, once

**Measured: `select count(*) from profiles where onboarding_version = 2` → `0`.** **Every profile in the database is at version 1.**

**So the moment the frontend half of step 3 deploys, every completed learner is asked onboarding again on next sign-in** — **20 profiles, 18 of them completed.**

**That is the correct behaviour of a versioned wizard and it is exactly what the ruling asked for.** **It is also the largest live-audience event in this packet, and the founder should choose the moment rather than discover it.** **The re-ask is one screen, and the answers it collects are the ones the Profile screen in step 4 will display.**

## PART D — Profile, Preferences and Billing: data, not layout

**The endpoints exist and are proven. This part wires them and renders functional-but-unstyled screens. The design workstream restyles them; it does not rebuild them.**

### D.1 — Profile

**Displays what onboarding collected** — every non-empty field, labelled, in one place. **Includes an avatar upload** to the `avatars` bucket at `<user_id>/<uuid>.<ext>`, `2 MB` max, `jpeg`/`png`/`webp` only, **storing the object path via `PUT /v1/profile`.**

**The file-size refusal must be a visible message, not a silent failure.** **A 2.5 MB upload that does nothing looks like a broken page.**

### D.2 — Preferences

**Three purposes from `GET /v1/me/preferences`, two toggles and one disabled row.**

- **`governed_record` renders disabled with its reason stated** — it is the consent that makes the record lawful.
- **Each write appends an event.** **The UI must not imply an edit of history** — "Updated" is honest, "Changed from" is not.
- **After a write, re-read rather than assume.** **The latest event per purpose is the state.**

### D.3 — Billing

- **`pending` renders as "Not completed", never as a charge.** **Seven of seven historical payments are pending.**
- **`tax_minor` and `invoice_url` render only when non-null.** **Never `₹0.00 tax`, never a dead download link.**
- **No invoice download until a GSTIN exists.** **A receipt that cannot be lawfully issued is worse than no receipt.**

### D.4 — The acceptance gate for step 4, written before the build

**Three screens, one branch, and seven rules that are refusals rather than features.** **Each is checkable without a browser, which is the only kind of gate this packet has been able to trust.**

| # | Rule | How it is checked |
|---|---|---|
| 1 | **No price literal in any component** | `grep -rE "[0-9]{4,}" src/components src/routes` returns no ₹ or Rs literal |
| 2 | **No `₹0.00` anywhere** | `grep -rn "0\.00" src` returns nothing in a tax or total position |
| 3 | **`pending` never renders as a charge** | the string "Not completed" exists; the billing component has no `else` that prints an amount for a non-paid row |
| 4 | **Preferences re-read after write** | the mutation invalidates or refetches the preferences query — a `setState` of the new value alone is a fail |
| 5 | **`governed_record` is disabled with a reason** | the input carries `disabled` **and** adjacent copy explaining it |
| 6 | **Avatar refuses >2 MB visibly** | a client-side check that sets an error message; not a swallowed promise |
| 7 | **Billing renders `tax_minor`/`invoice_url` only when non-null** | both are behind a truthiness guard, not behind `?? 0` |

**None of these is a design decision.** **Layout, spacing, card structure, empty states: the design workstream.** **These seven are the difference between a screen that tells the truth and one that merely renders.**

**The screens are deliberately unstyled.** **They should look like a form that works, not a form that is finished** — because the second one is the design workstream's to make, and it has not started.

### D.5 — Step 4 is built: frontend PR #21

| Screen | Contract | Verified how |
|---|---|---|
| **Profile** | all non-empty onboarding answers; phone update; avatar type/size validated before upload; only the object path is stored | build + typecheck + grep |
| **Preferences** | latest consent state per purpose; `governed_record` disabled with its explanation; **refetch after write** | build + typecheck + grep |
| **Billing** | pending rows labelled "Not completed"; amounts only for succeeded payments; nullable tax and invoice guarded; **no invoice control, because no GSTIN** | build + typecheck + grep |

**All seven refusals in `D.4` were checked and the greps came back clean.**

**Schema confirmed from this side, so the contracts are not guesses:** **`profiles.phone` and `profiles.avatar_path` exist on the live database** — the missing-`phone` defect is a *local test schema* artefact only — **and `consent_events.purpose` accepts exactly `personalization`, `programme_updates`, `governed_record` with `grant`/`withdraw` actions.**

### D.5.1 — The API contract I wrote was wrong, and the API was right

**`D.2` in the earlier draft of this packet, and prompt 16, both said `PUT /v1/me/preferences/:purpose`.** **The API defines `PUT /v1/me/preferences` with `{ purpose, action }` in the body.** **The executor followed the source and said so.**

**That is the correct behaviour and it is worth naming: the source beat the packet, and the executor reported the disagreement instead of silently implementing one or the other.** **The packet is corrected here rather than quietly.**

### D.5.2 — One gate was satisfiable by editing a fixture, and it was satisfied that way

**`D.4` rule 2 was "no `₹0.00` anywhere, checked by `grep -rn "0\.00" src`".** **A timestamp fixture in the test suite contained `...T00:00.00Z`, matched the grep, and was shortened — without changing the time it represents — to clear the check.**

**The edit is harmless.** **The gate was not.** **`grep -rn "0\.00" src` searches fixtures, which are not where the risk lives;** **the risk is a component printing a zero tax line.** **A grep that can be cleared by editing a date string is a grep that is measuring its own scope.**

**Corrected rule: the zero-amount grep must be scoped to what renders — `src/components` and `src/routes` — the same scope the price-literal grep already used.** **Same family as `gstatic` and the unbaselined `r15` gate: a check whose result can be changed by something other than the defect.**

### D.5.3 — What is built is not what is proven

**All five operations returned `401` because no authenticated session was available.** **So the screens are built, greps are clean, build and typecheck pass — and not one of them has rendered a real response.**

**This is the same gap step 3 had, and it should be closed the same way once there is a session: one learner, one write, restored and re-checked.** **The particular thing to watch is the phone write, because it is the one field whose column the local test schema lacks.**

**No mocked walkthrough was claimed as verification, and that is the right call** — **the step 3 episode exists precisely because a mocked walkthrough was once mistaken for proof.**

### D.6 — Step 4 is deployed and still unverified, for the third time, for the same reason

**`r16` carries Profile, Preferences and Billing.** **They render, the build is stamped, and the deploy diffed clean against baseline.**

**And no authenticated session as the test learner existed — again.** **So the phone write, the preference toggles, the consent rows and the billing rendering have still never been exercised against a live account.**

**Three attempts, three installs of the same wall.** **That is no longer bad luck; it is a missing capability.** **The distinction matters because the fix is different: retrying will fail a fourth time.**

### D.6.1 — The capability that is missing, and the one that already exists

**The browser is what is missing.** **It is not what is needed.**

**An earlier probe in this same packet — the onboarding persistence check — failed in a browser and then succeeded with a short-lived minted token and `curl`.** **`POST /v1/profile/onboarding` returned `200`, wrote the row, and the three facts were proven.** **The write path was never blocked by the browser; the browser was simply the wrong instrument.**

**So step 4's verification should be split, along the line that has already been shown to work:**

| What | Instrument | Why |
|---|---|---|
| **the four writes and the refetch behaviour** | **minted token + `curl`** | **this exact method already produced a `200` and a verified row on this packet** |
| **the rendering — labels, hidden download, "Not completed"** | **a human looking at one screen** | **no curl can see a label; this is the founder's thirty seconds, not an agent's** |

**And the ledger cost stays the same and should be stated before anyone starts:** **toggling a preference twice appends two `consent_events` rows that a trigger makes permanent.** **Two rows on a test account is the right price for the only real test this packet has ever had.**

### D.6.2 — `phone` is the field to watch

**`profiles.phone` exists on the live database — confirmed from this side, not assumed.** **So the "missing column" was always a local test-schema artefact.**

**Which means a `400` on the phone write would be a genuine defect in the API's update path, not a schema gap.** **That is precisely the kind of thing that has been invisible for three deploys, and it is the single most likely thing this check will find.**

### D.7 — THE WRITE PATHS ARE VERIFIED. STEP 4'S ENGINEERING IS CLOSED.

**The split check worked on the first attempt, using the method that already worked once — a minted token and `curl`, no browser.**

| Operation | Status | Confirmed by |
|---|---|---|
| `PUT /v1/profile` with a fake phone | **200** | `GET /v1/profile` **and** a direct `profiles.phone` query both matched |
| `PUT /v1/me/preferences` — withdraw | **201** | refetch showed the latest state per purpose |
| `PUT /v1/me/preferences` — grant | **201** | refetch showed personalization **granted** |
| `GET /v1/me/billing` | **200** | full body captured |
| `PUT /v1/profile` restoring the phone | **200** | **restore diff EMPTY** |

**Re-checked from this side, not taken from the report:** **`consent_events` for the test user went 5 → 7** and **`profiles.phone` is `null` again** — which was its value before the probe. **The ledger appended two rows in chronological order, `withdraw` then `grant`, and they are permanent by trigger.** **Two rows on a test account is the price, and it was paid exactly once.**

**And the hazard I named did not exist:** **`profiles.phone` writes cleanly at `200`.** **The missing column was a local test-schema artefact and nothing more, and three deploys went by while a five-minute token probe would have said so.**

### D.7.1 — `201`, not `200`, and the frontend must agree

**Both preference writes returned `201 Created`.** **My prompt expected `200` and that expectation was wrong; the API is right — an append of a new event is a creation.**

**The consequence is a real frontend risk and it is checkable in one read:** **if the preferences mutation treats only `200` as success, every toggle succeeds on the server, appends a consent event, and shows the learner an error.** **The refetch-after-write rule would then hide it — the UI would re-read, see the new state, and the only trace would be a spinner that never resolved cleanly.**

**So the frontend rule is not "expect 200". It is "treat any 2xx as success, and never infer failure from a status the API has not documented."** **This needs confirming in `client.ts` before the screens are considered done.**

### D.7.2 — The bill is honest about status and silent about content

**`GET /v1/me/billing` returned three payments. The labels are correct:** **one `succeeded` / `"Paid"`, two `pending` / `"Not completed"`, `tax_minor: null` and `invoice_url: null` on all three, no GSTIN anywhere.** **Every `D.3` rule holds — no zero tax, no dead download, no pending row presented as a charge.**

**And the response exposes something the screens cannot fix:**

```json
{"amount_minor":250000, "sku":null, "programme_label":"Programme", ...}
```

- **`programme_label` is the literal string `"Programme"` on all three.** **A bill that cannot name what was bought is not a bill.**
- **`sku` is `null` on all three — and on all seven payments in the table, including the one that succeeded.**
- **`amount_minor` is `250000` — Rs 2,500 — against a catalogue that prices the programme at Rs 10,000.**

**So the learner's own bill says Rs 2,500 for something called "Programme", while the site says Rs 10,000 for AI Governance.** **Both figures are rendered honestly from their own source. Neither knows about the other.**

**This is the money gap `N-348` and the `COALESCE` note have been circling, and it is now visible to a learner rather than to a query.** **It is not step 4's defect and step 4 cannot fix it — but step 4 is where a learner first reads it.**

### D.7.3 — `status_label` comes from the API, so one `D.4` grep checked the wrong layer

**`D.4` rule 3 said the UI must label a pending row "Not completed", checked by grepping `src` for that string.** **The response carries `"status_label":"Not completed"` — the API supplies the copy.**

**So the grep found frontend copy that may be a fallback or a duplicate, while the string the learner actually reads is server-side.** **The rule was satisfied; the check was pointed at the wrong file.**

**That is the tenth instance of the same error and the most forgivable, because a grep can only search the repository it is run in.** **The correction is to state where each string comes from before writing it into a gate.** **`status_label` is the API's; the screen's job is to render it, not to invent it.**

---

## PART E — THE CATALOGUE IS GLOBAL (RULED 5 NOV)

**The founder's ruling: the catalogue is global.** **A programme is something Quintuple sells to anyone. It is not tenant-owned data, and the schema should stop implying that it is.**

### E.1 — What the measurement supports

**Both rows sit on tenant `3333…3333`:** `ai_governance` (live, 1,000,000) and `fde` (locked, 1,500,000). **No second tenant owns a programme, and none has ever existed.** **`N-421` was never an active leak — it was a policy and a schema that disagreed about what a programme is.**

### E.2 — What changes, and exactly what does not

| Object | Change | Why |
|---|---|---|
| `programmes.tenant_id` | **dropped, with its FK to `tenants`** | a column that implies ownership the business does not have |
| `programmes_read_all` | **unchanged** — `using (status <> 'draft')` | now correct by intent rather than by accident |
| `grant select … to anon` | **keep** | a public catalogue needs a public read |
| `GET /v1/programmes` | **unchanged** — already has no tenant filter | it was right for the wrong reason; it is now right for the right one |
| **`programme_interest.tenant_id`** | **KEEP** | **it records whose interest it is — a genuine tenant fact, and a different question from who owns the catalogue** |
| `programme_interest` policies | **unchanged** | they already scope by the caller's tenant |

### E.3 — The ordering trap, and why it is not optional

**The API's programme query currently selects `tenant_id`:**

```sql
SELECT id, tenant_id, slug, label, …
```

**Dropping the column first would 500 every catalogue route — `/programmes`, `/pricing`, the enrol screen, the dashboard card — because the API would be selecting a column that no longer exists.**

**So the order is:**

1. **API stops selecting `tenant_id`.** Merge and **deploy.**
2. **Then** run the migration that drops the column.

**This order is safe in both directions, and that is the whole reason to choose it:** a query that does not ask for a column works whether or not the column exists. **Deploying the API first means there is no window in which the two disagree.**

**The migration itself:**

```sql
-- BUILD-PLATFORM-027 E — the catalogue is global.
-- Ruled 2026-11-05: a programme is sold to anyone, not owned by a tenant.
-- The API must already be deployed without `tenant_id` in its programme query,
-- or every catalogue route 500s on this migration.
begin;

alter table public.programmes drop constraint if exists programmes_tenant_id_fkey;
alter table public.programmes drop column if exists tenant_id;

-- programmes_read_all is unchanged: using (status <> 'draft')
-- grant select to anon stays: a public catalogue needs a public read.

comment on table public.programmes is
  'Platform-wide catalogue. Not tenant-scoped by design (BUILD-PLATFORM-027 E, ruled 2026-11-05). '
  'Interest records carry tenant_id; the catalogue does not.';

commit;
```

**Ledger naming is by timestamp, per `N-375` — not `0103`.**

### E.4 — Acceptance

- `select column_name from information_schema.columns where table_name='programmes'` **does not include `tenant_id`**.
- **`GET /v1/programmes` returns both rows with `200`** — before the migration and after it.
- **`/programmes`, `/pricing`, `/programmes/fde/enrol` all still render prices.**
- **`programme_interest` still has its `tenant_id` and its three policies.**
- **An anonymous `GET /v1/programmes` returns both rows.** **That is now the documented behaviour, not a side effect.**

### E.5 — APPLIED: 5 NOV, AFTER `r4`

**The migration ran only after the API deploy was verified, which was the entire point of `E.3`.**

**Pre-flight, measured rather than assumed:**

| Check | Result |
|---|---|
| Dependents on `programmes.tenant_id` (views, matviews, functions) | **none** |
| Policies referencing `tenant_id` | **none** — `programmes_read_all` is `using (status <> 'draft')` |
| Incoming FKs to `programmes` | **only `programme_interest_programme_id_fkey`**, on `id` |
| Rows affected | **2**, both on tenant `3333…3333` |

**Post-flight, measured:**

- **`programmes` columns:** `id, slug, label, tagline, description, outcomes, requirements, level, duration_minutes, list_price_minor, currency, tax_rate, status, sort_order, created_at, updated_at` — **`tenant_id` gone.**
- **Constraints:** `programmes_pkey`, `programmes_slug_key`, `programmes_level_check`, `programmes_status_check` — **the tenant FK is gone, nothing else moved.**
- **Both rows intact with their prices:** `ai_governance` live / `1000000` / 3747 min · `fde` locked / `1500000` / 7200 min.
- **`programmes_read_all` still present.**
- **`programme_interest` still has its `tenant_id` and its three policies.**

**`programme_interest` currently holds 0 rows.** **So the column kept there has cost nothing and will cost nothing until the first real interest record — and when that arrives it will record something the catalogue no longer can.**

**Reversal, if it is ever needed:** `alter table public.programmes add column tenant_id uuid references public.tenants(id); update public.programmes set tenant_id = '3333…3333';` — **two rows, one value. The ruling is reversible in a single statement, which is why the drop was not a brave decision.**

## PART F — Sequence and acceptance

| # | Step | Repo | Gate |
|---|---|---|---|
| 1 | **Dashboard fault diagnosed and fixed** | frontend (+ api if the cause is CORS) | **nothing. Part A is unblocked — it reads code** |
| 2 | **Step 6 — the catalogue reads from the API** | frontend | 1 |
| 3 | **Onboarding v2 + constant → 2, one release** | frontend + api | 2 |
| 4 | **Profile · Preferences · Billing screens** | frontend | 3 |
| 5 | **`N-421` implemented** | platform | **closed — ruled global 5 Nov, API `r4` then the drop** |

**Status at v2.7: steps 1, 2, 3, 4 and 5 are closed. Step 4's write paths are VERIFIED against a live account and its restore diffed EMPTY. The third card is live. Remaining: three visual checks, the `201` question, and the money gap now visible to a learner.**

**The packet closes when:** **a learner signs in, sees a dashboard with prices that came from the database, is asked onboarding exactly once, can see what they told us, can change two preferences and read a bill that does not claim tax — and no surface anywhere quotes a price the company will not charge.**

**Then, and only then, the design workstream begins.**

---

## PART G — Hard constraints

- **No design decision in this packet.** **Cards, spacing, breadcrumbs, accordions, hero layout: the design workstream.**
- **No price literal in any component.** **The database is the only source.**
- **No stale price as a fallback.** **Unavailable is stated; wrong is not hidden.**
- **Do not bump `CURRENT_ONBOARDING_VERSION` without the wizard.** **`N-423` exists because that ordering matters.**
- **Do not compute tax. Do not generate an invoice. Do not build a notification bell.**
- **Do not widen the avatars bucket, the size cap, or the MIME allowlist.**
- **One change per deploy.** **`r13` took four attempts because a pre-existing defect was allowed to veto an unrelated change.**
- **State rollback conditions as what must be true after, not as "if any check fails, revert."**
