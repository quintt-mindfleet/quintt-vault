---
title: "BUILD-FE-040 — Release: Analytics, Dependencies, Identity, Cutover"
type: build-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-039-company-legal-and-routing-v1.0]]"
  - "[[build-fe-037-implementation-review-v1.0]]"
  - "[[website-technical-seo-and-discovery-requirements-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/Build-Packets/BUILD-FE-040-release-packet-v1.0.md
tags: [website-program, build-packet, release]
---

# BUILD-FE-040 — Release

**Paste this whole document into the repo-holding Arena account.**

This is the last build packet. It does not add pages. It makes the site safe to put in front of the public and gives you a way to prove what is running.

---

## 1. Commit before you read the rest

**Eight routes currently exist only in your worktree.** FE-038 and FE-039 are two packets of work with nothing in git. This has been flagged after FE-001, FE-034, FE-036 and FE-037.

Commit and push now.

The rule from here: **no packet starts until the previous one is pushed.** A worktree is not storage. Everything below assumes it.

---

## 2. Analytics — implement Umami, delete GA4 and Meta

### 2.1 Delete the adapters

Not disable. **Delete.** Find every file that references `VITE_GA4_MEASUREMENT_ID` or `VITE_META_PIXEL_ID` and remove it, along with the variable from `.env.example`.

An unset environment variable is a configuration state. An empty grep is a guarantee. On a site whose security page makes a claim about third-party scripts, the second is the only one worth having — because the next person to touch the deployment config cannot re-enable what does not exist.

Also remove `VITE_INTERNAL_ANALYTICS_ENABLED` and the `/api/events` transport. It defaults to **on** outside development and writes every event to `console.info`, so today the site is recording nothing while behaving as though it records something.

### 2.2 Add Umami, self-hosted

```tsx
// src/components/Analytics.tsx
import { useEffect } from "react";

export function Analytics() {
  const src = import.meta.env.VITE_UMAMI_SCRIPT_URL;
  const id = import.meta.env.VITE_UMAMI_WEBSITE_ID;

  useEffect(() => {
    // No configuration, no analytics. There is no fallback to a third party.
    if (!src || !id) return;

    const s = document.createElement("script");
    s.defer = true;
    s.src = src;
    s.dataset.websiteId = id;
    document.head.appendChild(s);
  }, [src, id]);

  return null;
}
```

Mount once in `__root.tsx`.

`VITE_UMAMI_SCRIPT_URL` must be a **first-party path** — `/stats/script.js` proxied to the self-hosted instance on AWS, not a URL to somebody else's server. A third-party domain in the script tag would make the `/cookies` page false on the day it is published.

### 2.3 Track the funnel, not the traffic

Four events, no more:

| Event | Fires on |
|---|---|
| `enrol-click` | The header Enrol button, the home closing band |
| `programme-view` | `/academy/programme` mount |
| `contact-submit` | Form submitted (success **or** failure — send the outcome) |
| `proof-view` | `/proof` mount |

The fourth matters more than it looks: page views tell you where people arrive, and these four tell you where the funnel breaks.

### 2.4 The `/cookies` page must match

The page states: one first-party aggregate analytics cookie, 30 days, no identifiers. **Verify that against the running implementation.** Umami is cookieless by default, which means the table's "Duration: 30 days" row is wrong and should be removed or restated as *"No cookie is set; a random session identifier is held in memory for the visit only."*

A cookie page describing a different site from the one that is running is worse than no cookie page. Update the page to match the code, not the other way round.

---

## 3. Dependencies — 23 findings, 7 critical

```bash
npm audit --omit=dev          # what actually ships
npm audit                     # including build tooling
npx npm-check-updates --target minor   # report only, do not apply
```

Triage in this order:

1. **Runtime criticals** — anything reachable in the built output. Fix immediately, individually, by pinning a patched version. Do not use `npm audit fix --force`; it will move majors and break the build for reasons unrelated to security.
2. **Build-time criticals** — dev dependencies. Lower urgency, but they run on every CI build and one of them may be a supply-chain path.
3. **Moderate and low** — record, do not chase.

Report the count before and after. **Do not claim "0 vulnerabilities" if it is not zero.** Removing a package to silence an audit is not the same as fixing it, and this site is not the place to start overstating.

---

## 4. Delete 12.3 MB nobody references

| Path | Size | Action |
|---|---|---|
| `public/design-handoff/` | **27 MB, 20 files** | **Delete entirely.** It is a design handoff artefact, not a site asset. 12.3 MB of it is referenced by nothing |
| `public/images/team/akram.jpg`, `sharmila.jpg` | unreferenced | Delete. There is no photography on this site |
| `public/_redirects` | 19 bytes | **Delete.** `/* /index.html 200` is an SPA fallback — it will serve the homepage for every unmatched path, turning 404s into 200s and defeating the five 301s on any static host |
| `public/googlecb79c8460de96d98.html` | 53 bytes | Keep — Search Console verification |
| `public/images/`, `public/social/` | 2.2 MB | Keep only what a page references; check each filename with a grep across `src/` |

`_redirects` is the important one. It is harmless on Nitro and actively wrong the moment anything sits in front of the app.

Target: `public/` under **3 MB**, and every remaining byte referenced by a page.

---

## 5. Release identity and health

### 5.1 Bake the commit

```json
"scripts": {
  "build": "npm run sitemap:generate && vite build",
  "prebuild": "node -e \"require('fs').writeFileSync('src/build-info.json', JSON.stringify({sha:(process.env.GIT_SHA||'unknown'),built:new Date().toISOString()}))\""
}
```

Set `GIT_SHA` in CI and in the Docker build: `--build-arg GIT_SHA=$(git rev-parse --short HEAD)`.

### 5.2 Serve it

In `src/server.ts`, add the header to every response and a health endpoint:

```ts
const BUILD = { sha: "…", built: "…" }; // imported from build-info.json

if (url.pathname === "/healthz") {
  return new Response(JSON.stringify({ ok: true, ...BUILD }), {
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
  });
}

response.headers.set("X-Release", BUILD.sha);
```

The health check path is `/healthz`. It must not be `/` — a health check that renders a page tells you the router works and nothing else, and it will fail whenever the page has a font or image problem.

Set `X-Release` in a single place so it cannot be forgotten on a new route.

### 5.3 Confirm the existing headers survive

`src/server.ts` already sets HSTS, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy`. Verify all five on the deployed host with `curl -I`, not by reading the file. A reverse proxy can strip them silently.

---

## 6. The AWS contract

The app is a container that listens on `$PORT` and serves SSR. That does not change.

| Item | Value |
|---|---|
| Region | **`ap-south-1`** — makes C20 publishable |
| Port | `process.env.PORT ?? 3000` |
| Health check | `/healthz`, 200, every 30s |
| Start period | 20s |
| Env (runtime) | `PORT`, `NODE_ENV=production`, `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` |
| Env (build-time, baked) | `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`, `VITE_UMAMI_SCRIPT_URL`, `VITE_UMAMI_WEBSITE_ID` |
| TLS | Terminated at the load balancer; HSTS emitted by the app |

**`VITE_*` variables are baked at build time.** Setting them in the runtime environment does nothing. This is the single most common way a deploy ships with an empty Supabase URL and a form that silently fails — which is exactly the failure mode this rebuild has spent four packets eliminating.

Verify by inspecting the built output for the string, not by trusting the environment panel.

---

## 7. Performance — mobile p75

Targets: LCP < 2.5s · INP < 200ms · CLS < 0.1, on a throttled 4G profile.

- **Fonts.** Preload only the two weights used above the fold (Hanken Grotesk 300 and 400) for the latin subset. `font-display: swap` is already set by `@fontsource`. Do not preload IBM Plex Mono — it is used below the fold everywhere except the eyebrow, and preloading it delays the hero.
- **Images.** `SurfaceFrame` already sets `loading="lazy"` and `decoding="async"`. Add explicit `width`/`height` or the `aspectRatio` container to prevent layout shift — the container is already fixed, so this should pass.
- **Chunk warning.** The >500 kB warning is legacy sections. Once the retired routes and their content JSON are deleted, re-measure. If it persists, split by route rather than raising the limit.

Measure with Lighthouse on `/`, `/academy/programme` and `/proof`, mobile, and keep the three reports.

---

## 8. Post-deploy verification — the one thing still unproven

The browser→function hop has never been tested. It cannot be tested from a sandbox with restricted egress. **It is tested the moment the site is live,** and this is the script:

```bash
BASE=https://www.quintt.co.in

# 1. Identity
curl -sI $BASE/ | grep -i x-release          # must be a commit SHA, not "unknown"
curl -sI $BASE/ | grep -i strict-transport   # HSTS present

# 2. Health
curl -sf $BASE/healthz | jq .                # {"ok":true,...}

# 3. Retired routes
for p in /edu-os /distributor-os /mindfleet /mindfleet/edu-os /mindfleet/distributor-os; do
  printf "%s -> %s\n" "$p" "$(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' $BASE$p)"
done                                          # all 301, correct targets

# 4. Discovery
curl -s $BASE/sitemap.xml | grep -c "<loc>"   # 17 — launch scope only
curl -s $BASE/sitemap.xml | grep -cE "mindfleet|edu-os|distributor-os"  # 0
curl -s $BASE/sitemap.xml | grep -cE "/status|/kaniyan"                 # 0 — P1, post-launch
curl -s $BASE/llms.txt | grep -c "Edu OS"     # 0

# 5. The funnel — the one that matters
curl -s -X POST $BASE/functions/v1/contact-submit \
  -H 'Content-Type: application/json' \
  -d '{"name":"Deploy Check","email":"deploy@example.invalid","interest":"other","message":"post-deploy verification","source_route":"/contact","consent":true}'
# expect {"ok":true,"submissionId":"..."}
```

Then open the form in a browser, submit, and confirm the row appears in `enquiries`. **Delete the verification rows afterwards** and confirm the table returns to zero.

Three things this proves that nothing so far has: the function is reachable from the public internet, the anon key reaches the function, and a real submission lands in the database. Until it passes, the funnel is a design, not a working system.

---

## 9. Launch gate

| # | Gate | Owner |
|---|---|---|
| 1 | FE-038/039/040 committed and pushed | Build account |
| 2 | `npm audit` criticals resolved or documented | Build account |
| 3 | `public/` under 3 MB, `_redirects` deleted | Build account |
| 4 | `X-Release` returns a SHA; `/healthz` returns 200 | Build account |
| 5 | Deployed to AWS `ap-south-1` | Engineering team |
| 6 | Post-deploy script passes end to end | Engineering team |
| 7 | Verification rows deleted; table back to zero | Engineering team |
| 8 | C20 published only after gate 5 | Founder |
| 9 | Counsel signs L1, L2, L4, L5; banners removed | Founder |
| 10 | Grievance officer confirmed willing to be named | Founder |

Gate 8 is the one to be disciplined about. India residency is a real differentiator in institutional procurement and it becomes true the moment gate 5 passes — not before. Publishing it a week early would undo the credibility of everything on `/proof`.

---

## 10. What is complete after this

21 routes. One funnel. No legacy paths. No fake success states. Every claim traceable to a record, including the ones that say nothing has been proven yet.

Five build packets, four review records, one audit, and a site that can be defended in a room where somebody does not trust it.

---

## 11. Correction — the sitemap count

§8 states 21 sitemap entries. **That was wrong; the correct launch figure is 17.**

The 21 was a count of *route files*: 17 public pages, plus `404` and `500` (never in a sitemap), plus `/status` and `/kaniyan`. Those last two are **P1 and explicitly out of scope until launch** — `website-archetype-and-component-specs` §2 states it directly.

So a 17-entry sitemap is complete, not short. The build account was right to refuse to invent four pages to satisfy a number I had miscounted.

