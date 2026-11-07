---
title: "BUILD-FE-040 Implementation Review"
type: verification-record
status: living
version: v1.0
last_updated: 2026-11-08
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-040-release-packet-v1.0]]"
  - "[[BUILD-FE-041-go-live-runbook-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/build-fe-040-implementation-review-v1.0.md
tags: [website-program, review, release]
---

# BUILD-FE-040 Implementation Review

Returned 8 November 2026. Commit `0c18213`, CI run 42411020846 passed, PR #5 merged as `c370f98`.

---

## 1. Accepted in full

| Item | Result |
|---|---|
| GA4, Meta Pixel, `/api/events` | Deleted, not disabled |
| Umami | Implemented, optional, four funnel events |
| Release identity, `/healthz`, security headers | Present on static and dynamic responses |
| `public/` | 30 MB → **2.1 MB** |
| Runtime dependencies | 11 findings → **1 moderate** (from 7 critical) |
| CI | **First passing CI in this repository's history** |
| Tests | 28 passing |
| Committed and pushed | Working tree clean |

**The dependency result is the significant one.** Runtime went from 7 critical to 1 moderate. Deleting the analytics adapters and the unused `/api/events` path removed most of the attack surface along with the packages that carried it — which is what deleting rather than disabling was for.

## 2. My error, recorded

`BUILD-FE-040` §8 told the build account to expect **21** sitemap entries. It found **17** and declined to invent four pages to satisfy the number.

**It was right and I was wrong.** The 21 counted route files: 17 public pages, plus `404` and `500` which are never indexable, plus `/status` and `/kaniyan`, which are **P1 and explicitly out of launch scope** — `website-archetype-and-component-specs` §2.

A 17-entry sitemap is complete. `FE-040` §8 is corrected and §11 records the reason, so the next person reading the packet does not inherit the wrong number.

The correct behaviour when an instruction contradicts the repository is to trust the repository and say so. That happened twice in this build and it is worth naming as the standard.

## 3. Outstanding before public release

| # | Item | Owner |
|---|---|---|
| 1 | Not deployed to AWS; repository still targets Fly.io `sin` | Engineering team |
| 2 | Umami has no instance, no build-time settings, no first-party origin | Engineering team |
| 3 | Live-host header checks unverified | Engineering team |
| 4 | Mobile Lighthouse not measured | Build account, post-deploy |
| 5 | Browser→Supabase submission never executed | Engineering team, post-deploy |
| 6 | Two critical, one high in **dev** dependencies | Build account, post-launch |

Items 1–5 cannot be closed from any sandbox, including this one. They require a deployed host. `BUILD-FE-041` sequences them.

## 4. The one risk to hold

Deploying is not the same as being verified, and the difference is entirely in item 5.

The contact form has never carried a real submission from a browser through the edge function into the database. Every layer has been tested separately and every layer is correct. The path has never been tested end to end.

`BUILD-FE-041` §6 step 3 — submit with the network blocked and confirm the site shows an error rather than success — is the check people skip. It is also the exact failure that the previous site shipped with for its entire life.
