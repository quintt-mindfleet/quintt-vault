---
title: "BUILD-FE-036 Implementation Review"
type: verification-record
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-036-home-academy-and-live-funnel-v1.0]]"
  - "[[BUILD-FE-035-page-templates-and-first-route-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/build-fe-036-implementation-review-v1.0.md
tags: [website-program, review, security-verification]
---

# BUILD-FE-036 Implementation Review

Returned 7 November 2026.

---

## 1. What I verified myself

The build account could not run the anon-key REST checks — restricted egress, no anon key in its workspace. It said so plainly rather than claiming the checks passed, which is the right behaviour. **I have database access, so I ran the equivalent at the role layer instead.** This is a stronger test than a curl:

| Check | Method | Result |
|---|---|---|
| RLS enabled | `pg_class.relrowsecurity` | **true** |
| Policies on `enquiries` | `pg_policies` count | **0** |
| `anon` can SELECT | `has_table_privilege` | **false** |
| `anon` can INSERT | `has_table_privilege` | **false** |
| `authenticated` can SELECT | `has_table_privilege` | **false** |
| `anon` can EXECUTE the RPC | `has_function_privilege` | **false** |
| `service_role` can EXECUTE | `has_function_privilege` | **true** |
| **Actual denial** | `SET LOCAL ROLE anon; SELECT count(*) FROM public.enquiries` | **`42501 permission denied for table enquiries`** |
| RPC is SECURITY DEFINER | `pg_proc.prosecdef` | **true** |

**The standing acceptance criterion is met and it is met by absence of policy**, which is the only configuration that cannot be undone by someone adding a permissive policy later. The `42501` is the proof: not an inference from privileges, but the role being actually refused by the server.

**Write path tested.** I called `create_contact_submission` directly, got a UUID back, confirmed the row landed with correct field mapping, then deleted it. Table is back to **0 rows**. End-to-end persistence is therefore proven from the database side; what remains unproven is the browser-to-edge-function hop, which needs the anon key in a deployment environment.

## 2. Defects found

### D-1 — `status` column is missing

Applied schema has nine columns: `id, name, email, organisation, role, interest, message, source_route, created_at`. The specification called for eleven.

`status` matters and must be added. Without it every enquiry is indistinguishable from every other, and the console cannot express pipeline state — new, contacted, qualified, enrolled, closed, spam. That is the entire difference between a mailbox and a funnel, and it is cheap now and expensive after real leads exist.

`consent_at` I am **withdrawing** rather than demanding. `created_at` is the consent timestamp: consent is a precondition of submission, so a second column holding the same instant is ceremony, not evidence.

### D-2 — Email is not normalised

I submitted `TEST@example.invalid`. It stored as `TEST@example.invalid`. The specification called for `lower(trim(...))`.

Lowercase normalisation is not cosmetic: `Ravi@x.com` and `ravi@x.com` are the same person, and without normalisation the console will count them twice and a follow-up will be sent to one of them. One `lower()` in the function.

### D-3 — The RPC returns `uuid`, not `jsonb`

The specification's `jsonb_build_object('ok', true, 'submissionId', v_id)` was replaced with a bare UUID return. It works only because the edge function wraps the result, and that coupling is now implicit in two places rather than one contract.

Not a bug — a fragility. Fix by asserting the edge function's response shape in a test: `{ ok: true, submissionId: <string> }`. If the RPC's return type ever changes, the test fails at the contract instead of a user seeing a blank screen.

## 3. Deviations rejected

### R-1 — `/academy/programme` now returns a 307 to `learn.quintt.co.in`

**This is the most damaging change in the packet and it must be reverted.**

`/academy/programme` is the destination of the site's primary call to action. The header carries **Enrol** on every page, the home page's closing band carries **Enrol**, and the entire home page funnels toward it. It is a W5 page with ratified copy, it is in the sitemap, and it is the only page that explains what the programme costs and what the prerequisite is.

A 307 sends that visitor to an authentication screen. They arrive at a login form having never been told what they are enrolling in, what it costs, or why Stage 2 requires Stage 1. That is not a redirect; it is a leak at the exact point the funnel is narrowest.

Correct state:

- `/academy/programme` renders the page from `BUILD-FE-035` §4.2.
- The **Enrol** button *on that page* points to `learn.quintt.co.in`.
- No redirect anywhere.

There is also an SEO cost. A 307 on a URL present in the sitemap and linked site-wide transfers no ranking and offers the crawler no page to index, on the one route most likely to be searched for by name.

### R-2 — The template layer was not built

"The home and `/academy` routes were already present, so I updated the existing home content … rather than introducing a separate page-template system."

For two routes this is a reasonable engineering call. For the remaining **seventeen** it is how this repository acquired the problem it is being rebuilt to fix.

The audit found roughly twenty-five bespoke diagram components — `AboutConstitution`, `LayerStack`, `StrategicBridgeDiagram`, `GovernedSubstrateDiagram`, `PersonaBridge`, `DossierStack`, `ProofGallery`, `MechanismDetailPanel` — each written directly against a page. Nobody decided to build a morass. It accreted one reasonable local decision at a time, and every one of those decisions was justified because the page in front of it needed something.

`PageTemplate` is the mechanism that stops that happening again. `BUILD-FE-035` §1–3 is to be implemented as written, and `/` and `/academy` migrated onto it. Content lives in `src/content/pages/*.ts`; routes stay fifteen lines.

**The test of whether this was worth doing:** adding `/campus` in FE-038 should require zero new components and zero new layout decisions. If it requires either, the template was skipped again.

### R-3 — FE-034 work is still uncommitted

Flagged after RELAY-FE-001, still true. Two packets of work now exist only in a worktree. A lost worktree costs two days of the build account's time and every downstream packet's assumptions.

---

## 4. Accepted

- Client success condition: 2xx **and** `ok: true` **and** a non-empty string or finite numeric `submissionId`. Correct, and stronger than specified.
- Failure copy distinguishes a network failure from a rejection. Better than specified.
- Form field order, inline error handling, and the acknowledgement naming the reference.
- No synthetic leads inserted into a live database. The right instinct — I tested the write path myself and cleaned up after.
- 28 tests pass, up from 18. Build and lint pass.
- Type baseline improved from 34 to 33.
- `heroAside` hidden below 1024px.
- The disclosure is intact.

---

## 5. Corrections required before FE-038

| # | Correction |
|---|---|
| C-1 | Commit the FE-034 and FE-036 work |
| C-2 | Add `status` to `enquiries` with a default of `new` and a check constraint |
| C-3 | Normalise email with `lower(trim(...))` in `create_contact_submission` |
| C-4 | Assert the edge function's response contract in a test |
| C-5 | Delete the `/academy/programme` redirect; render the page |
| C-6 | Implement `BUILD-FE-035` §1–3; migrate `/` and `/academy` onto `PageTemplate` |
| C-7 | Provide the anon key to the deployment environment so the browser hop can be verified |

C-2 and C-3 are SQL against a table with zero rows — free now, and not free in a week.

**One resolution to a contradiction in the ratified specs.** `website-archetype-and-component-specs` §9 forbids more than two inverse surfaces per page, while §4.1 specifies `/proof` with an inverse hero, an inverse body block and an inverse CTA — three. Resolution: **the two-surface limit applies to body blocks.** The hero and the closing CTA are the page frame, not content surfaces. This is now how the renderer counts, and it is recorded so the next person does not rediscover the contradiction.
