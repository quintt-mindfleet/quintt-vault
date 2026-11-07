---
title: "BUILD-FE-038 and FE-039 Implementation Review"
type: verification-record
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-038-four-routes-and-corrections-v1.0]]"
  - "[[BUILD-FE-039-company-legal-and-routing-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/build-fe-038-039-implementation-review-v1.0.md
tags: [website-program, review, verification]
---

# BUILD-FE-038 and FE-039 Implementation Review

Returned 7 November 2026. Live repo branch `arena/48b852d8-quintt`.

---

## 1. Verified independently

The application side is not inspectable from here, so I verified the database and function side directly.

| Check | Result |
|---|---|
| `email` constraint | `5–254` **plus** the format regex restored ✓ |
| `interest` constraint | enum of the seven permitted values ✓ |
| `message` constraint | nullable, `≤ 5000`, no minimum ✓ |
| `source_route` | constraint removed entirely — nullable ✓ |
| `status` constraint | six-value enum ✓ |
| Edge function | **version 3**, ACTIVE ✓ |
| Submission with blank message and no source route | **succeeded** ✓ |
| Email normalisation | lowercased on write ✓ |
| Row cleanup | **0 rows remaining** ✓ |

**D-4, D-5, D-6, D-7 and D-8 are all closed.** The deployed function and the live schema agree again, which was the urgent one — a breaking RPC contract was live while the caller was still at version 1.

The build account also inspected the already-applied migration before adding a local record rather than reapplying it. That is the correct handling of a migration whose state is uncertain, and it is worth naming because the wrong move there is silent and expensive.

## 2. Accepted

- Eight routes: `/campus`, `/distribution`, `/studio`, `/about`, `/careers`, and six legal pages.
- Prices published. Refund copy policy-based, no formula, no unit, no timing — D-LEGAL-05 holds.
- About team details sourced only from `about.json`. No invented people.
- Five permanent redirects, sitemap and `llms.txt` updated, JSON-LD consolidated.
- 37 tests, lint and build pass. Type diagnostics down from 33 to **27** — below the ratchet.
- Route smoke tests: 200 on new pages, 301 on all five legacy paths.

## 3. Outstanding

### O-1 — Nothing is committed

**Fourth consecutive flag. Two packets — eight routes — exist only in a worktree.**

This is no longer a process note. Eight routes, the company pages and the entire legal set are one lost worktree from being redone. FE-040 §1 makes pushing the condition of starting.

### O-2 — The browser-to-function hop is unverified

Accepted as unverifiable in that environment: the sandbox resets TLS to Supabase before the request completes. The RPC is proven; the hop is not.

Not something to fix in code — something to test post-deploy. `BUILD-FE-040` §8 provides the script. **Until it passes, the funnel is a design, not a working system**, and no one should be told otherwise.

### O-3 — 23 dependency findings, unchanged

The lockfile was not modified, so the audit surface did not move. Seven critical is the highest-risk item remaining in the build: invisible during a redesign, material the day the site is public. FE-040 §3.

### O-4 — Consent was not relaxed, correctly

"Consent was not relaxed because no consent mismatch was observed." Right call. The mismatch was resolved by deploying version 3, which is the fix; relaxing the check would have papered over a schema/function disagreement rather than resolving it.

---

## 4. Remaining

`BUILD-FE-040` — the release packet: Umami implementation and removal of the GA4/Meta adapters, dependency triage, 12.3 MB of asset pruning plus `_redirects`, release identity and `/healthz`, the AWS contract, performance targets, the post-deploy verification script, and a ten-gate launch checklist.
