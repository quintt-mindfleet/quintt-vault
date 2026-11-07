---
title: "RELAY-FE-001 Results, Corrections and BUILD-FE-034 Review"
type: verification-record
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[RELAY-FE-001-build-verification-and-production-truth-v1.0]]"
  - "[[BUILD-FE-034-foundation-tokens-and-components-v1.0]]"
  - "[[audit-fe-003-results-and-conflicts-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/relay-fe-001-results-and-corrections-v1.0.md
tags: [website-program, verification, corrections]
---

# RELAY-FE-001 Results, Corrections, and BUILD-FE-034 Review

Returned 7 November 2026.

---

## 1. Verdict: `main@d447463` builds

Verified with `npm ci` **and** `npm run build` from a clean archive of the commit, not from a modified worktree. Vite 7.3.6; client, SSR and Nitro stages all completed; `.output/` 34 MB; Nitro preset `node-server` as expected.

**This closes the largest open risk in the programme.** The repo is a working base, not a broken one. `package-lock.json` is consistent — `npm ci` succeeded on both the worktree and the clean archive.

BUILD-FE-034 also built and passed its own tests in the build account's implementation.

## 2. Corrections to vault records

Five things I asserted are wrong. They are corrected here and in the source documents.

| # | What I said | What is true | Where it landed |
|---|---|---|---|
| **X-1** | Retiring a route is three edits — delete file, add 301 in `src/server.ts`, remove from `scripts/public-routes.mjs` | Four. `public-routes.mjs` only **exports data**. `scripts/generate-sitemap.mjs` writes the file, and **the build never invokes it** — `public/sitemap.xml` is a checked-in static asset. So: edit routes, **run `npm run sitemap:generate`**, commit the artifact | BUILD-FE-035 §2 |
| **X-2** | Umami is configured by setting `VITE_UMAMI_SCRIPT_URL` and `VITE_UMAMI_WEBSITE_ID` | **The app does not read those variables at all.** The switches that exist are `VITE_GA4_MEASUREMENT_ID` and `VITE_META_PIXEL_ID` | BUILD-FE-035 §7 |
| **X-3** | Privacy-first analytics is a configuration decision | It is an **implementation** decision. Umami is not present in the codebase and must be built | BUILD-FE-036 |
| **X-4** | A type check was a useful signal | `npx tsc --noEmit` returns **0 errors and means nothing** — the root `tsconfig.json` has `files: []` with project references, so it checks no files. `npx tsc -b` reports **34 real errors** | §4 below |
| **X-5** | The custom Supabase project ref was unknown | **`supabase/config.toml` hard-codes `project_id = "adbmjmkguhzcaxjeldxq"`** — the repository itself points at the other organisation's project | §3 below |

## 3. What the audit found that changes behaviour

### 3.1 Analytics is on by default, and going nowhere

`VITE_INTERNAL_ANALYTICS_ENABLED` **defaults to enabled outside development.** Events post to `/api/events`, which logs with `console.info` and returns a count. Nothing is persisted.

So today: no data leaves the network, but **no analytics is being recorded either.** The site is not measuring anything. That is not a privacy breach — it is a blind spot being mistaken for a policy.

### 3.2 The contact form has a false-success path

The edge function is genuinely well built: origin check, method check, JSON-shape validation, 500 on missing runtime credentials, 500 on RPC error, 500 on a malformed ID. Better than I expected.

**Except one branch.** A 2xx response whose body is absent or unparseable is treated as `{ ok: true }`. The user sees success. Nothing was written. Fix: success requires `ok === true` **and** a `submissionId` of type string or number, or the client shows an error.

### 3.3 The deployed commit cannot be identified

No SHA is baked into the app or image. `VITE_RELEASE` / `VITE_BUILD_ID` exist but default to `unknown`. `package.json` is `0.0.0`. `fly.toml` pins no image and configures **no health-check path**. Repository evidence alone cannot say what production is serving.

Fix, and it is useful on AWS too: bake the commit SHA at build time into `VITE_RELEASE`, serve it as an `X-Release` response header, and configure `/` as the health check.

### 3.4 `public/` is carrying 12.3 MB nobody references

30 MB total; `design-handoff/` is 27 MB in 20 files, and **12.3 MB of it is referenced by no source file** — ten PNGs plus a README. Two team photographs are also unreferenced, which is consistent with the no-photography rule.

Deleting unreferenced assets is safe and should happen as part of the media pass, not before.

### 3.5 Dependency risk

`npm ci` reports **23 vulnerabilities — 10 moderate, 6 high, 7 critical.** Not a redesign problem, but not something to deploy on either. Triage belongs in the release packet.

## 4. Type checking — the false green

`npx tsc --noEmit` exits 0 because the root config references projects and includes no files. Anyone using that command as a gate is checking nothing.

`npx tsc -b` reports **34 errors, all pre-existing**, in `CTABand`, `canonical/Footer`, `canonical/Navbar`, `LegalPageTemplate`, `HeroSection`, and the section components. **None are in the new foundation.**

**Ruling: do not block the rebuild on 34 pre-existing errors, and do not pretend they are absent.** Set the typecheck script to `tsc -b`, record 34 as the baseline, and fail only when the count rises. Most of these components are scheduled for deletion anyway; a ratchet beats a rewrite.

---

## 5. BUILD-FE-034 review — accepted

The implementation report is accurate, including the part where it admits the packet's repo-wide visual restrictions are not yet satisfied. **That is not a defect.** The packet restricted itself to the foundation and left page sections alone deliberately; legacy shadows, gradients and blur die with those sections in the routing and page packets. A build account that reports its own scope gap instead of papering over it is doing the job properly.

Accepted as delivered:

- Tokens and type replaced; fonts self-hosted, no Google Fonts requests in the output.
- `useReveal`, `Shell`, and all 13 components in place.
- Header and Footer wired into `MainLayout` on existing navigation data.
- `Navbar.tsx` and `RequestAccessModal.tsx` deleted.
- `Contact.tsx` and the error page de-hexed.

Recorded, not accepted — five items carried forward:

| # | Item | Goes to |
|---|---|---|
| V-1 | **Work is uncommitted.** The implementation exists only in that account's worktree | Immediate — commit before the next packet |
| V-2 | Contact false-success branch (§3.2) | BUILD-FE-036 |
| V-3 | No release identifier, no health check (§3.3) | BUILD-FE-037 |
| V-4 | 23 vulnerabilities, 7 critical (§3.5) | BUILD-FE-037 |
| V-5 | Bundle chunks over 500 kB | Falls out when legacy sections are deleted |

## 6. Programme status after this audit

| Item | State |
|---|---|
| Does `main` build? | **Yes** |
| Is the framework reusable? | **Yes** — Nitro `node-server`, SSR, as built |
| Type safety | 34 pre-existing errors, baseline set, ratchet applied |
| Deployed commit known? | **No** — needs Fly.io access or a release header |
| Supabase target | `zhjwxamqeypgtvbvwcpd`, empty; repo still points at the wrong project |
| Analytics | Not implemented; internal transport defaults on and discards events |
| Next | `BUILD-FE-035` — page templates and the first fully-built route |
