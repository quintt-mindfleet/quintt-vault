---
title: "MindFleet Academy Platform: Completion Tracker (PMO)"
type: registry
status: living
version: v1.46
last_updated: 2026-10-30
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/academy-platform-completion-tracker.md
tags: [academy-platform, pmo, tracker]
related:
  - "[[academy-platform-engineering-handoff]]"
  - "[[Branch-Reconciliation-Results-2026-10-30-v1.0]]"
  - "[[Recon-BR-002-Results-2026-10-30-v1.0]]"
  - "[[Audit-Results-2026-10-30-Academy-Repos-v1.0]]"
supersedes:
  - "Academy Completion Register v1.0 and v1.1 (chat drafts)"
  - "Academy Pilot Readiness Blueprint v1.0 and Addendum A (reasoning record only)"
---

# 1. How this document works

This tracker and [[academy-platform-engineering-handoff]] are the only two Academy platform programme documents. They live here, in `02_Functions/03_Engineering-and-Technology/`, so the Strategy project (masterpod) and the Engineering project both read the same files. No copies anywhere else.

**Status as of: Fri 16 Oct 2026, 02:30 IST.**

- The hand-off says WHAT to build and the rulings in force. This tracker says WHERE every task stands. Task status lives only here.
- No durations; order is by dependency; all lanes run in parallel.
- Lanes: **AG** (founder), **ENG** (Engineering project, Codify Agent), **VAULT** (Vault Agent), **STRAT** (Brain, masterpod).
- **Domain** (column on every task row): the function accountable for validating the outcome. Values: `Engineering`, `Strategy`, `Legal`, `GTM`, `Finance`, `Founder`, `Vault`. Lane says who executes; Domain says who validates. On a joint row, Domain is the non-Engineering co-owner and the note names the Engineering part. Each pod filters the register by its Domain value. Domain counts in section 11 are recomputed with the status counts in every update batch.
- Status values: `DONE` (verified in production or final) · `LOCAL` (built and tested locally, not deployed) · `REVIEW` (PR open) · `OPEN` (can start) · `NOT STARTED` · `DECIDED` (ruling recorded) · `DEFERRED` (waiting on funds or AG) · `WAITING` (external).
- **Update protocol (mandatory).** Every task state change is recorded here in the same working session as the change. Every ENG report ends with a line `Tracker update: <task IDs> <old status> -> <new status>`, and the Vault Agent applies it. A task becomes `DONE` only with evidence in section 9.
- **Who edits what.** ENG reports and updates sections B to F and its own rows elsewhere. STRAT updates sections G, H, J, the rulings index, risks and open decisions. AG's rows (section A) are updated by whoever receives AG's answer. Because this file is a function-local document, no canon gate applies.
- **Safe edits (the vault is hand-pushed).** Each update is a row-level edit with compare-and-set: the packet states the expected current status and aborts if it differs. One commit per update batch, message form `tracker: <IDs> <old> -> <new>`. Sync before editing; after any push, re-sync both projects.
- Build rules (part of "done"): (1) completion, mastery and certificates are set only by the server from recorded evidence; (2) no public claim goes live that the product does not do; (3) every release is additive, preceded by a restore point, deployed one at a time and verified on production.

# 2. Milestones

| Milestone | Meaning | Done when | State |
|---|---|---|---|
| **M1 Demo** | Institution flow works in production | Org admin creates roster; student and staff claim and learn; admin sees honest activity and mastery columns; TNSDC and a college can both be shown it | Hosted E2E 13 Oct: one learner completed all 25 lessons through the assessment engine to a certificate issued on viva pass, verified publicly (api v15, frontend v18; fixes sit on unmerged branches, see B-25). Item pools live (375 items). Institutional features (roster, claim, org console, org report, platform overview, dashboards) are built and deployed to production (15 Oct: api v19, frontend v22). The org flow is proven on production for one organisation and one claimed learner; revoke, an org_admin claim, a second-organisation cross-check and the admin report view are not yet run (C-23). |
| **M2 Pilot** | Safe for real learners at cohort scale | Sections B to G complete; load, backup, consent and email proven; paid plans active | Not reached |
| **M3 Complete** | Whole portfolio on the platform | Section I complete | Not reached |
| **Walk-in fallback** | A college can start before M1 | H-10 runbook and report script ready | Not started (needs A7 deployed to be honest) |

Task counts by status: see section 11.

# 3. Day-0 facts (reported by ENG; verified)

| Fact | Result |
|---|---|
| Tutor model | gpt-oss-20b via Bedrock Mantle; 15 tutor turns ever logged; mock fallback not evidenced |
| Database | Mumbai, Supabase Free/Nano, no backups |
| Auth | Confirm-email ON; emails via Resend (100/day free plan) |
| Assessment items | Day-0: 0 rows, 0 attempts. 13 Oct: items live for all 25 lessons (hosted E2E); row count not yet read from the database |
| Progress | Lesson-level only; activity responses never saved |
| Completion integrity | 12 completed rows came from the learner PATCH path (not earned); 0 certificates ever issued |
| Certificates (13 Oct) | 1 demo certificate issued through the viva path in the programme tenant (verify code 5042213BF63E); issuance only on viva pass, idempotent |
| Corpus | 1,152 tutor chunks; no answer-key leak found (V-09e closed) |
| Payments ledger (H2) | Untrusted but harmless; profiles table safe |
| Repo hygiene | Consolidated on `quintt-ai`; backup branches and tags pushed; old remotes removed; no hidden branches |
| Supabase auth rate limits | Raised by AG |

# 4. Rulings index (binding)

| ID | Ruling | Source |
|---|---|---|
| D1–D14 | Locked decisions of the fast-track hand-off | hand-off v1.1 |
| D15 | Completion computed by the server only; lesson complete = activities saved + segments attested + (if items) gate met | Amendment 1 |
| D16 | No certificate from a lesson click; Tier 1 only from verified completion; Tier 2 only via viva path (0049); auto-issue off | Amendment 1 |
| D17–D21 | Mastery promise stays; corpus integrity; no B2C claim ahead of build; R1-min; concept-note corrections | Amendment 1 |
| Attested vs forbidden | Forbidden: any client-set completed/mastery_pct/score/certificate. Allowed: server-recorded attestation events as inputs only | STRAT, session 2 |
| A4 and A3 | Moved from R1-min to the start of M2 | STRAT, session 2 |
| Contract-first | O2/O4 contracts first; F1 builds against a mock | STRAT, session 2 |
| D22 | Free-tier operations: dump before every migration, stored encrypted off-repo; sign-ups capped at 80/day on Resend free; Brevo as config-only fallback | Amendment 2 |
| D23 | Mastery gate 90% per lesson, configurable, retries; attempt size 10; pool at least 15; random draw; shuffled options; cooldown; daily cap | Amendment 2 |
| D24 | Item source = Delivery files and bank sections in the vault; coverage matrix; review sheets per lesson; AG is SME | Amendment 2 |
| D25 | Walk-in fallback runbook and report script | Amendment 2 |
| D26 | 18+ only; signup confirmation; roster attestation | Amendment 2 |
| D27 | Not GST-registered: prices final, no "+GST" wording | Amendment 2 |
| D28 | AWS DPA is part of AWS Service Terms; nothing to accept; keep a copy | Amendment 2 |
| D29 | CI token replaced later; attach local test output meanwhile | Amendment 2 |
| D30 | Cost guardrails: tutor caps, token logging, AWS Budgets alert | Amendment 2 |
| D31 | Document alignment: concept note (model, compute region, 90% gate) | Amendment 2 |

# 5. Monday runbook (from ENG, 11 Oct)

EXECUTED 11 Oct

| Step | Owner | Action |
|---|---|---|
| 1 | AG | New GitHub token, `gh secret set PAT_TOKEN`, rerun api PR #1 |
| 2 | AG | Restore point (CSV or `pg_dump`, per D22). Supabase Pro when funds arrive |
| 3 | STRAT | Attested vs forbidden ruling: DONE (see section 4) |
| 4 | ENG (OpenCode) | Merge platform PR #1 (A6), then api PR #1; run the three-branch merge check first. `d2-version-stamp`, A1 and A7 all edit `env.ts`; on conflict keep both lines |
| 5 | ENG | Deploy A1 + D2: `fly deploy --local-only --build-arg GIT_SHA=$(git rev-parse HEAD)`, api then frontend. Verify `/health` shows the SHA and a 100% coupon is refused |
| 6 | ENG | Deploy A2 + H1: api, tutor, frontend. Verify a tutor turn with a citation |
| 7 | ENG | Deploy A7 last, after steps 5 and 6. Daylight only |

# 6. Task register

## A. Founder actions (AG)

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| A-01 | Supabase Pro plus manual backup | AG | Finance | DEFERRED | No funds yet. Interim: D22 dumps before every migration |
| A-02 | Paid mail plan (Resend, or Brevo free with SMTP activation) | AG | Finance | DEFERRED | Sign-ups capped at 80/day meanwhile |
| A-03 | Replace CI GitHub token (`PAT_TOKEN`) | AG | Founder | IN PROGRESS | Superseded by B-11; new token being issued. |
| A-04 | Locate the assessment question bank | AG | Vault | DECIDED | In the vault (Delivery files and embedded banks); ENG extracts |
| A-05 | Mastery gate semantics | AG | Strategy | DECIDED | 90% with retries (D23) |
| A-06 | SME reviewer for items | AG | Founder | DECIDED | AG |
| A-07 | TNSDC facts: wording given, concept note status, what is expected | AG | GTM | WAITING | Concept note sent; TNSDC response expected Monday; AG will call; walk-ins at colleges under way |
| A-08 | AWS DPA | AG | Legal | DONE | Nothing to accept (D28). Optional: download a copy for records |
| A-09 | GST ruling | AG | Finance | DEFERRED | Not registered; AG handles. Prices final (D27) |
| A-10 | Procurement route from TNSDC / StartupTN | AG | GTM | WAITING | No answer yet |
| A-11 | Remove old prices off-site | AG | GTM | DEFERRED | AG believes public pages are clean; ENG repo/site grep under B-07 |
| A-12 | Age policy | AG | Legal | DECIDED | 18+ only (D26) |
| A-13 | Set an AWS Budgets alert | AG | Finance | OPEN | Free; protects against Bedrock overrun |
| A-14 | Brevo domain verification and SMTP activation request (only if Resend cap blocks) | AG | Founder | NOT STARTED | Config-only on ENG side |
| A-15 | Review item sheets (SME) as ENG delivers them | AG | Founder | NOT STARTED | Depends on D-05 |

## B. Production safety (ENG)

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| B-01 | A6 migration deploy gate merged: deploys blocked unless CI green and approved | ENG | Engineering | DONE | platform PR #1 merged 2026-10-10T22:26Z as ba29c05, build-and-test SUCCESS; gate is dispatch, ref==main, confirm=DEPLOY, successful ci.yml on the SHA, then dry-run; deviation: no environment reviewer |
| B-02 | A1 coupon fix deployed: 422 `COUPON_NOT_APPLICABLE`, cap 50% | ENG | Engineering | DONE | api a03af11; fe a9707af; 41 tests on a real DB; Commits proven ancestors of the deployed mains on 11 Oct 2026 (api 4826c9c v8, tutor 12cb74f v12, frontend ff2f196 v12, platform 7076f8b); hosted smoke 10/10. Live behaviour not individually probed by the robot. |
| B-03 | A2/A2b/H1 deployed: tutor fails closed (503); retrieval scoped to `agent_scope='tutor'` | ENG | Engineering | DONE | api 3695e6f; tutor f3c5334, 3a472ff, e1f86da; fe eeb65f4; four failure modes covered; Commits proven ancestors of the deployed mains on 11 Oct 2026 (api 4826c9c v8, tutor 12cb74f v12, frontend ff2f196 v12, platform 7076f8b); hosted smoke 10/10. Live behaviour not individually probed by the robot.  30 Oct, tutor 12cb74f: 503 confirmed for LLM unavailability only; retrieval, database and embedding failures return 500, so "four failure modes covered" overstates the code (N-07, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]). |
| B-04 | A7/A7b/A7c deployed: client cannot set completed/score/mastery; DB trigger blocks direct writes; 12 rows marked `legacy_unverified`; auto-issue off | ENG | Engineering | DONE | api a7d2dd0, 8e3a8bf; platform 018ab60 (0055), e587d4e (A7c); api suite 116 passed; A7d b99623a (default forbidden; suite 117 passed); A7e fe 313cd18; A7f fe 343fa99; Commits proven ancestors of the deployed mains on 11 Oct 2026 (api 4826c9c v8, tutor 12cb74f v12, frontend ff2f196 v12, platform 7076f8b); hosted smoke 10/10. 0055 applied via platform-deploy run 38150697375; 12 rows legacy_unverified. |
| B-05 | D2 `/health` stamps the commit SHA | ENG | Engineering | DONE | D2 a39b563 on hotfix/d2-version-stamp (stacked on A1), pushed. Commits proven ancestors of the deployed mains on 11 Oct 2026 (api 4826c9c v8, tutor 12cb74f v12, frontend ff2f196 v12, platform 7076f8b); hosted smoke 10/10. Live behaviour not individually probed by the robot.  30 Oct: `hotfix/d2-version-stamp` fast-forwarded `a39b563`, the D2 commit this row records — the branch had simply never been pushed (N-22). |
| B-05b | A9 deploy traceability | ENG | Engineering | NOT STARTED | frontend and API Fly images carry no SHA label; prod SHAs unrecorded; frontend main restored to 1c26940 on 11 Oct; prod API v5 most plausibly b2ac379 12 Oct: production now recorded: api v11 d29eec5 (stamped by hand; /health shows it), frontend v14 built from 1f73ae0 (main d56646b, script-only drift), tutor v12 12cb74f. Frontend and tutor still carry no stamp. See B-15. 15 Oct: api /health sha is stamped on every deploy via --build-arg GIT_SHA (v19 shows 3b4c93b); still a hand-typed argument; the frontend is unstamped. |
| B-06 | Certificates ever issued reported | ENG | Engineering | DONE | 0 ever issued |
| B-07 | D19 sweep: public Academy page, checkout, emails (strings reported, then approved edits) | ENG | Engineering | NOT STARTED | Strings not yet posted PHASE: PILOT-GATE. |
| B-08 | Post-deploy verification for each item on production | ENG | Engineering | IN PROGRESS | Hosted smoke 10/10 after deploys; coupon 422 and tutor fail-closed not individually probed. 13 Oct: full-programme hosted E2E (section 9). |
| B-09 | CI fix for api PR #1 (`fix/ci-org-ref`) | ENG | Engineering | REVIEW | Root cause is PAT_TOKEN access (see B-11), not code. |
| B-10 | Three-branch merge check (`env.ts`) | ENG | Engineering | DONE | M0b on origin/main 2985916: only env.ts conflicts; GIT_SHA, COUPON_MAX_PERCENT, CLIENT_COMPLETION_MODE, CERT_AUTO_ISSUE each kept once; tsc ok |
| B-11 | CI access token broken for quintt-ai repos: `PAT_TOKEN` lacks access; the old token was exposed in a transcript — revoke and replace | AG + ENG | Founder | IN PROGRESS | Finding 11 Oct; blocks CI on quintt-ai repos (A-03, B-09) 12 Oct: token replaced; CI green on api #5 and #6 (run 38204090692). Remaining (AG): delete the old `mindfleet-academy-platform` token and any unknown classic tokens; remove PAT_TOKEN from local academy-api/.env; check other repos' secrets for the same token. |
| B-12 | Old `/formative` route returns questions | ENG | Engineering | DONE | Finding 11 Oct 12 Oct: removed in api #6 (d29eec5, v11). Hosted: GET /formative 404; non-UUID /items 400 INVALID_LESSON_ID. Evidence in section 9. |
| B-13 | Frontend repo has no CI workflow and no lint script (typecheck and build run by hand; hosted smoke and the stub-render script are manual) | ENG | Engineering | NOT STARTED | Finding 12 Oct  30 Oct: confirmed still true at `a9aa8aa8` — no CI workflow, no lint script. Typecheck and build run by hand; PR #11 needed a manual `tsc`. |
| B-14 | Frontend Dockerfile uses `pnpm@latest` and an unpinned Node via corepack; `pnpm.onlyBuiltDependencies` in package.json is ignored by current pnpm (warning on every run). Pin versions and move the setting | ENG | Engineering | NOT STARTED | Finding 12 Oct |
| B-15 | Deploy stamping: `/health` sha depends on a hand-typed `--build-arg GIT_SHA`; omitted on the 11 Oct api deploy (sha "unknown") and empty on the 12 Oct deploy (release v10); frontend and tutor carry no stamp; the smoke suite's default EXPECT_API_SHA is stale (4826c9c). Replace with one deploy script per app that stamps, deploys, then asserts /health | ENG | Engineering | NOT STARTED | Finding 12 Oct; extends B-05b 13 Oct: api v15 and frontend v18 deployed with fly deploy --local-only; image IDs in section 9; the frontend still carries no stamp. 15 Oct: api /health sha is stamped on every deploy via --build-arg GIT_SHA (v19 shows 3b4c93b); still a hand-typed argument; the frontend is unstamped.  30 Oct: raised. The frontend has no stamp at all, so the vault cannot say which commit production runs — the branch audit found main and the last recorded release 30 commits apart with no way to tell which is live (N-20 in [[Branch-Reconciliation-Results-2026-10-30-v1.0]]). |
| B-16 | `scripts/run-newman.ts` (api) fails on repo paths with spaces (unquoted) and names a reporter that does not exist (`html`); the postman report was regenerated by running newman directly | ENG | Engineering | NOT STARTED | Finding 12 Oct |
| B-17 | Commit-label collision: the label `B-11` appears on unrelated commits. List the commits, record the mapping here, and stop reusing tracker IDs as commit labels for other work | ENG | Engineering | NOT STARTED | Finding 12 Oct |
| B-18 | Api code hygiene: `CertificateService` comment still says 0.95 (code uses the 0.90 gate); lint `any` warnings; openapi and postman collection drift | ENG | Engineering | NOT STARTED | Finding 12 Oct |
| B-19 | Frontend page `<title>` is empty on the assessment route (title "" on hosted capture); check every route | ENG | Engineering | NOT STARTED | Finding 12 Oct  30 Oct, frontend a9aa8aa8: repo-wide, not assessment-only — no route sets a title and there is no index.html (SSR). (N-15, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]). |
| B-20 | Hosted proof scripts: the stub-render script is committed (scripts/e2e-assessment-limits-stub.cjs, frontend d56646b); the API-contract probe (api-probe.cjs) exists only on AG's Desktop. Commit it under scripts/ or drop it | ENG | Engineering | NOT STARTED | Finding 12 Oct |
| B-21 | First page load after sign-in logged two "Failed to fetch" console errors from non-assessment endpoints (one capture only; likely aborted requests during navigation). Confirm or dismiss | ENG | Engineering | NOT STARTED | Finding 12 Oct; low |
| B-22 | Production-only columns and closers exist out of band (not created by committed migrations) | ENG | Engineering | OPEN | Carried from the E-09 close-out, 13 Oct. ENG to restate the exact objects.  30 Oct: found in executable form — platform `0083` asserts a row state the migration chain never creates (N-35). This is the mechanism the row describes.  30 Oct: confirmed a second time, on data — production holds an item id the chain cannot generate (N-44). |
| B-23 | Out-of-band edit process: how a production change made outside a migration is recorded and reconciled | ENG | Engineering | OPEN | Carried from the E-09 close-out. Rule meanwhile: every production change gets a migration or a tracker row. |
| B-24 | Intermittent lesson 404 on the learner lesson page | ENG | Engineering | OPEN | Carried from the E-09 close-out; cause not found. Not reproduced: the 13 Oct E2E drove the API, not lesson pages. 12 loads of S01/S04 all 200, not reproduced. |
| B-25 | Production runs unmerged branches: reconcile so main equals production | ENG | Engineering | IN PROGRESS | PILOT-GATE, raised 30 Oct. `AUDIT-BR-001` made it concrete: api main is `d29eec5` while recorded production is `3b4c93b`, 25 commits away and sitting mid-`feat/org-dashboard`; frontend main is `a9aa8aa8` while the last recorded release v26 is `7421c03` on `feat/start-here-trim`, 30 commits away. The frontend has no SHA stamp, so which commit is deployed cannot be determined at all (N-20). **Do not fix by merging the longest branch**: the api tip `feat/org-analytics` = `36e248e`, the REL3 candidate rolled back on 15 Oct (N-28). Topology and merge cost come from RECON-BR-002. See [[Branch-Reconciliation-Results-2026-10-30-v1.0]].  30 Oct, `RECON-BR-002` measured the topology: `3b4c93b` sits at the top of `feat/org-dashboard`, which `feat/org-analytics` contains (25 vs 28 commits); frontend `7421c03` is the top of `feat/start-here-trim`, and the frontend **forks** at `org-dashboard` — `programme-catalogue` is a sibling tip no merged branch will contain. Merge targets are now proven, not inferred. See [[Recon-BR-002-Results-2026-10-30-v1.0]].  30 Oct, `BUILD-BR-003` Step 0 preflight passed all five gates: api target `feat/org-dashboard` (25 extra, 47 files, +5997/-30) with a clean dry merge and **`ff_possible=yes`** — main is an ancestor, so the merge is a fast-forward under `--no-ff`; frontend target `feat/start-here-trim` (30 extra, 41 files, +5413/-193), clean dry merge, `ff_possible=no` as predicted, so a true merge that must retain `531a645`. platform/tutor/infra at parity. Merge not yet executed.  30 Oct, Step 2 executed: `chore/reconcile-main-to-production` at merge `14f69ba`, 26 commits, 47 files, no conflicts, **api PR #8 open, not merged**. `npm test`: 38 files / 325 tests passed. Production `3b4c93b` is now an ancestor of that branch. One human merge closes api parity.  30 Oct, Step 3 executed: frontend branch `chore/reconcile-main-to-production` at merge `df1237a`, parents `a9aa8aa` + `7421c03`, 31 commits, 41 files, no conflicts, **frontend PR #11 open, not merged**. `cert_fix_retained=yes` (531a645). Typecheck rc=0. Both repositories now have one human merge between them and production parity.  30 Oct: **api half blocked.** PR #8 shows a failing status check (`0/1`) while the same tree passed 325/325 locally. Frontend PR #11 merged; both ancestors to be confirmed. Diagnosis in [[RECON-BR-004-pr-check-diagnosis-v1.0]].  30 Oct: frontend half **merged** (`70a258d`), `prod_on_main=yes`, `cert_fix_on_main=yes`. api half blocked by N-35; fix packet [[BUILD-CI-005-make-api-ci-green-v1.0]].  30 Oct: **refs at parity.** api `3b4c93b` is an ancestor of api main `2436e93` (PR #8 merged); frontend `7421c03` and `531a645` are ancestors of frontend main (`70a258d`). Closure condition: api main CI green after platform PR #13 merges and the seed fix lands — api main is red in the interval, because its CI builds against platform `main`, which still carries the broken `0083`/`0098`.  30 Oct: platform PR #13 **merged** `00:43:17Z`; platform `main` carries the `0083` defer and the `0098` fix. api `main` CI green still owed. |
| B-26 | Rubric model: the capstone gate needs exactly one rubric per tenant; migration 0088 (a second rubric) must not be applied | ENG | Engineering | OPEN | Production rubric count verified 1 on 13 Oct. 0088 is on platform main but unapplied. Decide the model (open decision 7) and guard it before any deploy dispatch. |
| B-27 | Read the production migration ledger, reconcile with 0080-0098 on disk, add a pre-flight to platform-deploy | ENG | Engineering | OPEN | platform-deploy is dispatch-only with confirm=DEPLOY; it ran twice on 12 Oct (one success, one failure). Query: select version from supabase_migrations.schema_migrations where version >= '0070' order by version. Not yet read. RULE: nobody dispatches before the 15 Oct demo. 13 Oct 23:30: ledger read: highest recorded version is 0061; nothing from 0062 to 0098 is recorded (unrecorded does not prove unapplied). The platform-deploy workflow (id 362226081) was disabled manually as a mechanical guard; re-enable only after reconcile. PHASE: PILOT-GATE.  30 Oct, platform 1d10c56: a second ungated path exists — pipeline/migrate.ts (npm run db:migrate) applies all 96 migrations over DATABASE_URL with no confirm, ref or CI check and no dry run, then grants ALL to anon and authenticated. Disabling the workflow closed one door, not both (N-01, N-02, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]).  30 Oct: still unreconciled, and now quantified — the chain runs to `0098` where the ledger stops at `0061`. A dispatch would apply ~37 migrations. N-47 records the content change that follows. |
| B-28 | Certificate holder name: the artifact is cached at viva time, so first_name and last_name must be on the profile first | ENG | Engineering | OPEN | Real-signup capture of first_name, last_name and tenant_id on profiles is unverified. Follow-up: do not persist an artifact that has no holder name. Demo: set the name before recording the viva. R1 findings: signup route.tsx:62 captures no names; handle_new_user 0035:44; guard absent CertificateService.ts:64-75. Follow-up post-demo on api #7: refuse/error on an empty holder name; capture names at signup. 15 Oct: profile returns one merged name field and name_present true for the H2 learner; REQUIRE_PROFILE_NAMES still unset on production; stays OPEN. PHASE: PILOT-GATE. |
| B-29 | Exercise the admin routes provision-access and assign-assessor (the 13 Oct E2E used SQL instead) | ENG | Engineering | OPEN | Hosted E2E assigned the assessor and provisioned access by SQL. |
| B-30 | Demo data in production: inventory and clean-up plan after 15 Oct | ENG | Engineering | NOT STARTED | Demo learner and assessor (@quintt-demo.test) in tenant 33333333-3333-4333-8333-333333333333, with enrollment, capstone, viva request and certificate 5042213BF63E. Credentials only in AG's local file. Do not delete before the rehearsal is final. An orphan state from the first E2E run may exist. |
| B-31 | The items md5 gate is **circular**: it compares the JSONL to a frozen production snapshot, so a PASS says nothing about any environment. `B-31`'s original direction was inverted | ENG | Engineering | OPEN | Raised as "gate fails until 0098 changes are synced into `_src`/jsonl/manifest". 30 Oct measurement: the manifest header states `source: lessons.content (production…)` — a snapshot. **10/10 lessons differ** between manifest and `_src`+JSONL, and the chain final differs from both (S09 `2f71c2fd`, S10 `37091c3b` vs manifest `17d701c3`/`fa0e6b1b`). The validator passed 150/150 by agreeing with the stale file. The real gate is in the chain and passes (run `40980375753`). Fix in [[BUILD-CONTENT-008-chain-is-truth-v1.0]].  **Measured 30 Oct, corrected:** `manifest == _src == JSONL` on any single checkout; they diverge only between checkouts. `main` sits at the production snapshot (10/10 T1 differ from the loader); **platform PR #12 sits at the loader md5 (10/10 equal)**. So `#12` *is* the Tier 1 reconciliation this row asked for — necessary, not sufficient, because `0098` rewrites S09/S10 after the loader. Steps in [[BUILD-CONTENT-008-chain-is-truth-v1.0]] v1.1.  **30 Oct, Step 1 done:** platform PR #12 merged `5beabcd` — **0 migrations**, 56 authoring files (`_src` 25, tier2 15, tier1 10, patches 4, tools 1). Tier 1 `_src` now sits at the **loader** md5 for all 10 lessons. Remaining: S09/S10 still short of chain-final, and Tier 2 is now in the repo but out of the validator's scope (N-57).  **30 Oct, Step 2 done:** S09/S10 `_src` regenerated from the chain-built database (not hand-edited) — `2f71c2fd` (16410 B), `37091c3b` (9947 B); JSONL md5s updated and the S10 certificate item's quote/options/rationale synced from the same row; manifest `_meta` records `chain_commit 5beabcd`. platform PR #14 open, unmerged.  **30 Oct, resolved:** platform `main` is `1c96ab5` carrying the loader quote fix and the S09/S10 regeneration; fresh chain 96 migrations, exact binding test `bad = 0` (was 3). The verifier gate is still the one in `N-60`/packet Step 5 — the JSONL validator remains manifest-and-normalised, so it cannot catch this class on its own. |
| B-32 | Desktop document width 1712 vs 1440 viewport on lesson and certificate pages | ENG | Engineering | OPEN | Mitigation hypothesis: browser zoom 80%. No deploy before the demo. |
| B-33 | Client PATCH in_progress on completed lessons returns 422 | ENG | Engineering | NOT STARTED | Low. 12 console 422s on PATCH /v1/progress for completed lessons (harmless). |
| B-34 | Retire metabase_ro: login enabled, no expiry, cross-tenant SELECT on audit_log, chunks, system_errors; no Metabase app on Fly; password holder unknown | ENG | Engineering | OPEN | P-ENG05-M1: 0 connections. Plan: NOLOGIN and revoke the 3 base-table grants in daylight after an F-09 dump (packet S1). Closes before the first institutional roster. Scheduled for a daylight window after 15 Oct. PHASE: PILOT-GATE. |
| B-35 | quintuple_command_ro is loginless with 0 grants (spec section 10 wiring 0 of 2) | ENG | Engineering | DEFERRED | Not needed under Model A. Revisit only if Model B is triggered.  30 Oct, platform 0006/0032: created loginless in 0006, table grants revoked in 0032, EXECUTE ON command_lane_query remains — "0 grants" holds for tables, not for the function. A second role, metabase_ro, is LOGIN-enabled with SELECT on five objects plus USAGE ON auth (N-13 context, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]). |
| B-36 | assessment_draws: nullable tenant_id, RLS on, 0 policies | ENG | Engineering | OPEN | Low. Decide intended access, add NOT NULL or policy. |
| B-37 | Every new org route or function checks org membership in code and ships a negative cross-org test (22 service-role sites bypass RLS) | ENG | Engineering | OPEN | Standing acceptance criterion for C-02 to C-06. |
| B-38 | Leftover Metabase tables in public (RLS off, 0 rows); infra deploy/metabase README claims an app that does not exist | ENG | Engineering | OPEN | Low. Drop via migration; fix the README.  30 Oct, infra 1f0ddf8: premise corrected — deploy/metabase/README.md claims LIVE 2026-08-13 with a URL, machine ID and a 3 GB volume, not merely an app that does not exist. Either the app exists or the README documents a deployment that never happened; only a live check settles it (N-13, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]). |
| B-39 | Tests and docs reference a command lane that does not exist; existing isolation tests accept 200 or 500. Replace with exact-status tests (org tests on feat/org-roster-foundation are the standard); relabel the aspirational contract tests | ENG | Engineering | OPEN | |
| B-40 | authenticated lacks SELECT on module_access_policies on the LOCAL stack (GET /v1/lessons/:id 500s). Verify the production grant; a sponsored learner reaching a lesson through the real route must be proven on hosted | ENG | Engineering | DONE | production HAS the SELECT grant on module_access_policies (P-ENG05-B4 STEP-0); the 500 is local-database drift only; lower to low priority; hosted run must still prove a sponsored learner reaching a lesson through the real route. Production proven 14 Oct (QA robot): GET /v1/modules/<id> 200; local-only drift. 15 Oct H2B1 on production: sponsored learner 200 on non-preview lesson WS-T1-S03 vs QA robot 402; real route proven. |
| B-41 | roster-batch statements lacked tenant_id/org_id predicates (setRosterBatchResult by id only). Fix in P-ENG05-B4 | ENG | Engineering | DONE | roster-batch statements scoped by tenant_id and org_id (api 3608bcd). |
| B-42 | enrollments.status 'cancelled' type mismatch / latent bug (flagged in P-ENG05-B3, detail pending) | ENG | Engineering | OPEN | |
| B-43 | /org and /admin/orgs pages overflow horizontally (phone widths up to 614 vs a B2C baseline of 434; desktop at the known 1712 shell width) | ENG | Engineering | DONE | 14 Oct F3: premise not reproduced; all org and admin pages measure 390 at phone, equal to the B2C baseline; desktop overflow is the shared shell (B-32), unchanged. |
| B-44 | api test suite is flaky in default parallel mode: per-file DB probes skip suites or fail under connection load; serial runs are stable (285 passed) | ENG | Engineering | OPEN | low. |
| B-45 | hosted e2e test 6 asserts a stale expectation ("assessment isn't available"); lesson 5b887861 has at least 15 approved items so the assessment is reachable by design (DIAG1; spec cb26e52 never updated after da97078); fix is a test edit; hosted gate is DIFFERENTIAL until then. | ENG | Engineering | DONE | 15 Oct: B-45 root cause of the REL3 trigger is the attempt cap (B-64). 16 Oct: test 6 repaired (ee9bc10) and deployed with REL5; hosted gate is now 9 passed, 0 failed, 1 skipped. |
| B-46 | academy.quintt.co.in CNAMEs to Fly app edu-os-frontend, not in the Academy Fly account; connections reset; possible dangling CNAME and takeover risk (hypothesis); owner to confirm or delete the record in Wix. | ENG | Engineering | OPEN | |
| B-47 | Platform admin could not open the /org console (members only). | ENG | Engineering | DONE | F4 (frontend 44f410b, release v21). |
| B-48 | Roster parser rejects "Student" (case-sensitive). Make it trim and lowercase, accept common variants (Org Admin, org-admin), flag only unreadable rows. | ENG | Engineering | OPEN | post-demo. PHASE: PILOT-GATE. |
| B-49 | Org console Overview says dates are not shown; the detail route now exists but is not wired. | ENG | Engineering | OPEN | low. |
| B-50 | Sponsored banner missing on repeat visits (already_claimed unhandled). | ENG | Engineering | DONE | REL2 (frontend v22). |
| B-51 | Dashboard fires POST /v1/orgs/claim on every render, including for B2C learners (idempotent). | ENG | Engineering | OPEN | low.  30 Oct, frontend a9aa8aa8: no /v1/orgs/claim call exists anywhere; the only claim endpoint in the tree is POST /v1/escalations/:id/claim on an explicit click. Not reproducible on main after #10 — verify against the deployed v22 before closing (N-16, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]). |
| B-52 | /faculty and /faculty/review have no route-level role guard (nav hides only). Honest panels, no data. Verify the API role gates as a student on production. | ENG | Engineering | OPEN | low. 16 Oct: production frontend (v26) has no /faculty role redirect for a learner (the guard is in F7 9ecbcdf, unreleased); the page shows no data and the API role gates are the boundary. |
| B-53 | Faculty dashboard and review page were prototype stubs (fake learners, hardcoded KPIs, Submit with no handler). Replaced by honest panels in REL2. A real queue needs a NEW api route. | ENG | Engineering | OPEN |  |
| B-54 | Students admin page: no completion or certificate columns, no pagination. | ENG | Engineering | OPEN |  |
| B-55 | Analytics and Ops: all metrics global, none per organisation; Capacity block hardcoded unavailable. Four admin routes returned 500 on the LOCAL database (grant drift); production unverified. | ENG | Engineering | OPEN | 15 Oct: Students and Analytics and Ops pages load without errors on production (AG screenshots); the local 500s were grant drift only. |
| B-56 | Consent: purpose org_reporting absent; no claim-time disclosure; org_progress_report shows progress to the institution with no consent gate. Gates any real roster. | ENG | Engineering | OPEN | PHASE: PILOT-GATE. |
| B-57 | org_progress_report.activity_pct is hardcoded NULL; the on-screen Activity column was removed. | ENG | Engineering | OPEN | low. |
| B-58 | /v1/admin/overview calls the org report once per organisation (cap 200). Replace with one aggregate query before many orgs exist. | ENG | Engineering | OPEN | low. |
| B-59 | Analytics and Ops completion headline counts 12 legacy_unverified rows as completed (37 learner-lessons vs 25 server-backed); fix in the aggregate query. | ENG | Engineering | OPEN |  |
| B-60 | 29 learners with access but no recorded source (Students page "Needs classification"); governance cleanup in the UI. | ENG | Engineering | OPEN |  |
| B-61 | Students, Analytics and Batch progress pages list real personal emails; do not show them on a shared screen. | ENG | Engineering | OPEN |  |
| B-62 | Assessors cannot read viva_requests (no policy); queue shows no vivas to assessors until a policy migration lands after B-27. | ENG | Engineering | OPEN |  |
| B-63 | No due dates stored for capstones or vivas; no overdue tracking. | ENG | Engineering | OPEN |  |
| B-64 | Hosted e2e gate is fragile: the QA robot's daily assessment-attempt cap (5 per 24 h, D-13) is consumed by our own runs; the REL3 rollback on 15 Oct was a false alarm for that reason; fix by repairing test 6 (packet F7v2 part B) and gate on 9 passed, 0 failed, 1 skipped. | ENG | Engineering | OPEN | 16 Oct: fixed by the test 6 repair; gate is 9/0/1. |
| B-65 | HELD packets must stop at the first command when the GO line is not a time; REL3 deployed without GO on 15 Oct; process rule. | ENG | Engineering | OPEN |  |
| B-66 | The module page shows an internal seed note "AP-S9-P12 single-session pilot." and a long module reference to learners; hide the reference in the UI now, change the text after B-27. | ENG | Engineering | OPEN |  |
| B-67 | Empty page title on /pricing, /billing and /progress (no head() in those routes). | ENG | Engineering | OPEN |  |
| B-68 | GET /v1/profile returns 404 for a user with no profiles row (the signup trigger creates only public.users). | ENG | Engineering | OPEN |  |

## C. Institutional core (ENG)

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| C-00 | O2 and O4 API contracts committed; frontend builds against a mock | ENG | Engineering | LOCAL | api 5808bbd and 29930cd (130 tests, tsc ok); fe 1b62fee and 9dbad30 (tsc ok); loose request rows, strict row validator, fractions 0..1; pushed. |
| C-01 | O1 schema (migration 0056): organisations, org_members, roles, RLS, SECURITY DEFINER functions, `sponsored` entitlement, seat cap row lock | ENG | Engineering | DONE | platform 6a8d121, cf2481c, e23957d; 12 pass and 1 skipped on PG 15 and 17.6.1.178; viva must be pass for Tier 2; D22 snapshot test pending; pushed. Commits proven ancestors of the deployed mains on 11 Oct 2026 (api 4826c9c v8, tutor 12cb74f v12, frontend ff2f196 v12, platform 7076f8b); hosted smoke 10/10. 0056 applied in the same run; org tables RLS on.  30 Oct, platform 0056: confirmed on disk — organisations, org_members, org_roster_batches, RLS, invited/claimed/revoked, roster idempotency. CI does not run tests/org_schema_0056.test.ts; npm test executes only tests/rls.test.ts, so the 12-pass evidence is a local run, not a gate (N-04, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]). |
| C-02 | O2 org admin API; roster preview and commit (CSV); 18+ attestation (D26) | ENG | Engineering | DONE | 15 Oct 2026: roster preview and commit run in production through the /org console as platform admin, 18+ attestation required; audit rows ORG ROSTER COMMITTED visible on Analytics and Ops (AG screenshots). api c4ad373, then 3b4c93b (v19). Parser case sensitivity: B-48. |
| C-03 | O3 `POST /v1/orgs/claim`, auto-claim on verified email | ENG | Engineering | DONE | 15 Oct 2026: a real sign-up with a verified email claimed its seat (audit ORG SEAT CLAIMED); sponsored access with no checkout (H2B1: lesson 200 vs unsponsored 402). Name enforcement flag REQUIRE_PROFILE_NAMES still unset (B-28). |
| C-04 | O4 org-scoped endpoints and report (activity % and mastery % separate), CSV | ENG | Engineering | REVIEW | /orgs/me, org report and CSV, admin org list, org detail, FE contract fixes; api 3608bcd, 19f7564, 8033818, 73bd2e4, a725be6, 84ccf02, c4ad373 (285 tests passing, 0 skipped, serial); not deployed. Deployed to production 14 Oct 2026: api release v18 (c4ad373), frontend release v20 (7b5b642 on feat/org-frontend). Hosted org flow not yet proven (packet H2). 15 Oct: /orgs/me proven; the student gets 403 on the report; the admin Report tab and CSV have not been viewed on production (C-23). |
| C-05 | F1 `/org` console | ENG | Engineering | DONE | 15 Oct 2026: /org console opens for the platform admin with an organisation selector; Overview shows 1 of 2 seats, 1 claimed (AG screenshot). Frontend v22. Report tab and revoke not yet run on production (C-23).  30 Oct: the `/org` console commit `7b5b642` is inside `feat/start-here-trim`, now on frontend PR #11. |
| C-06 | F2 `/admin/orgs`; "Sponsored by" banner | ENG | Engineering | DONE | 15 Oct 2026: /admin/orgs create and list proven on production (AG screenshot); the Sponsored by banner is present for the claimed learner on every visit (REL2, B-50).  30 Oct: the `/admin/orgs` and Sponsored by work is inside `feat/start-here-trim`, now on frontend PR #11. |
| C-07 | Staff track tagged `staff` | ENG | Engineering | NOT STARTED | |
| C-08 | C6 coordinator role | ENG | Engineering | NOT STARTED | |
| C-09 | Cohorts with `programmes` lookup seeded `ai_governance` | ENG | Engineering | NOT STARTED | |
| C-10 | T1 demo seed and end-to-end test | ENG | Engineering | NOT STARTED | |
| C-11 | Invite and onboarding emails delivered to non-Gmail inboxes | ENG | Engineering | NOT STARTED | Depends on A-02 / A-14 |
| C-12 | Rubric model (decision 7): UNIQUE (tenant_id, title); capstone gate selects by title; then 0088 can apply through the reconciled path | ENG | Engineering | OPEN | Verify gate behaviour in AssessmentRepository.ts first (digest lines L11 and L15 disagree). |
| C-13 | Org assessor role: assigned only to own-org learners, never own enrolment; Quintuple certification, revoke and reopen; moderation sample | ENG | Engineering | NOT STARTED | Policy items are a PROPOSAL to Strategy. Assignment is SQL today (B-29). |
| C-14 | Per-org export and exit purge (data portability, DPDPA erasure) | ENG | Engineering | NOT STARTED | |
| C-15 | Staged invite sending: queue, daily send cap, resumable | ENG | Engineering | NOT STARTED | Depends on A-02, A-14, C-11. |
| C-16 | certification gate for assessors | ENG | Engineering | NOT STARTED | Policy from Strategy D40-D44; needed before the first viva by a college assessor; pilot vivas are Quintuple-assessed. |
| C-17 | probation hold, per-assessor sampling, trigger rules, discrepancy record | ENG | Engineering | NOT STARTED | Policy from Strategy D40-D44; needed before the first viva by a college assessor; pilot vivas are Quintuple-assessed. |
| C-18 | assessor_origin, cohort funding type, per-assignment conflict declaration | ENG | Engineering | NOT STARTED | Policy from Strategy D40-D44; needed before the first viva by a college assessor; pilot vivas are Quintuple-assessed. |
| C-19 | certificate wording and verify status (valid, under review, revoked) per D43 | ENG | Engineering | NOT STARTED | Policy from Strategy D40-D44; needed before the first viva by a college assessor; pilot vivas are Quintuple-assessed. |
| C-20 | viva recording capture, consent, retention (scope unknown: how vivas run today is not recorded) | ENG | Engineering | NOT STARTED | Policy from Strategy D40-D44; needed before the first viva by a college assessor; pilot vivas are Quintuple-assessed. |
| C-21 | Org dashboard: learning_status, status and tier counts, stalled list, status chips, filters | ENG | Engineering | REVIEW | api 3b4c93b, frontend bc3f5eb. Deployed 15 Oct; AG visual check pending.  30 Oct: `api 3b4c93b` and `frontend bc3f5eb` are both on unmerged branches, not on main (B-25).  30 Oct: both halves sit on the branch line the parity merge will land — api `3b4c93b` (top of `feat/org-dashboard`) and frontend `bc3f5eb` (an ancestor of `feat/start-here-trim`). The merge closes the "not on main" gap; the AG visual check is still owed.  30 Oct: api half is on the open reconcile PR #8 (`14f69ba`); frontend half arrives with Step 3.  30 Oct: both halves now sit on open reconcile PRs — api #8 (`14f69ba`) and frontend #11 (`df1237a`). AG visual check still owed after both merge. |
| C-22 | Platform overview /admin/overview | ENG | Engineering | REVIEW | api 3b4c93b, frontend bc3f5eb. Deployed 15 Oct; AG visual check pending.  30 Oct: `api 3b4c93b` and `frontend bc3f5eb` are both on unmerged branches, not on main (B-25).  30 Oct: both halves sit on the branch line the parity merge will land — api `3b4c93b` (top of `feat/org-dashboard`) and frontend `bc3f5eb` (an ancestor of `feat/start-here-trim`). The merge closes the "not on main" gap; the AG visual check is still owed.  30 Oct: api half is on the open reconcile PR #8 (`14f69ba`); frontend half arrives with Step 3.  30 Oct: both halves now sit on open reconcile PRs — api #8 (`14f69ba`) and frontend #11 (`df1237a`). |
| C-23 | Org flow close-out on production: revoke frees the seat and withdraws access; an org_admin claim; a second organisation and a cross-organisation check for an org_admin; the admin report and CSV viewed | ENG | Engineering | OPEN | PHASE: PILOT-GATE. Evidence: none yet. |

## D. Completion, mastery, certificates (ENG, AG as SME)

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| D-01 | A8 `lesson_activity_responses`, RLS, server attestation events (migration 0057) | ENG | Engineering | NOT STARTED | Migration number moved: 0057 is now item_bank_integrity; this scope becomes 0058+. 15 Oct: status uncertain; possibly superseded by the assessment-engine completion path (completion_source=server, E-09 and E-10). ENG to restate scope or close. |
| D-02 | `lesson_completion(user, lesson)` implements D15 | ENG | Engineering | NOT STARTED | 15 Oct: status uncertain; possibly superseded by the assessment-engine completion path (completion_source=server, E-09 and E-10). ENG to restate scope or close. |
| D-03 | F3 honest UI states; "Mastery recorded" only when `gate_met` | ENG | Engineering | NOT STARTED | Finding: UI never showed `gate_met` 15 Oct: status uncertain; possibly superseded by the assessment-engine completion path (completion_source=server, E-09 and E-10). ENG to restate scope or close. |
| D-04 | Item pipeline: schema, loader, `assessment_items`, keys hidden from learners | ENG | Engineering | IN PROGRESS | schema + keys hidden from learners LIVE in prod via 0057 (platform-deploy run 38150697375; approved-only select, no authenticated writes). Loader/import pending. W1 75 drafted (7076f8b), W2 in progress. 13 Oct: items live for all 25 lessons (hosted E2E drew and scored 10-item attempts on every lesson). Loader migrations on disk 0080-0098; the production migration ledger is NOT yet read (B-27), so how each load was applied is unevidenced. D-06 gate status unconfirmed (open decision 6). |
| D-05 | Item content: coverage matrix; extract from vault; draft missing items to pool of at least 15 per lesson; Tier 1 first | ENG + VAULT | Vault | IN PROGRESS | D24; Tier 1 S01–S10 drafted and validated (150 items, 0 rejects); items validator batch t1-w1 + t1-w2; academy-platform PR #6 merged (a30e907); blind-solve pass S01–S10; remaining: pool load into DB, coverage matrix, AG SME review (D-06) 13 Oct: pools of 15 per lesson now exist for Tier 1 (150) and Tier 2 (225: S01-S06 90, S07-S09 45, S10-S15 90) on branch feat/items-tier1-reconcile at 3ac1053 (platform PR #12, draft). Tier 2 SME review status unconfirmed. Coverage matrix not recorded. |
| D-06 | SME review of every item (AG) | AG | Founder | IN PROGRESS | AG reviewed and signed off all 150 on 11 Oct; independent construction audit by Brain in progress; import gated on the audit, not on further AG review. 13 Oct: completion of the independent construction audit is not evidenced in the vault, yet items are live in production. AG to state whether it completed (open decision 6). 14 Oct AG: all 25 lessons personally verified; independent audit of the 150 Tier 1 items and review of the 225 Tier 2 items not stated. Status unchanged. |
| D-07 | Attempts, scoring, retries, random draw, shuffled options, cooldown, daily cap | ENG | Engineering | IN PROGRESS | C2 PR quintt-ai/academy-api#5, head 92f50fd: draw 10 of approved pool (>=15), server-side keys, per-attempt shuffle, single-claim submit, gated feedback. Merged and deployed 12 Oct: api #5, then #6 (d29eec5); api v11, frontend v14. CI green. Not yet exercised on production with real items (0 approved items): see D-14. 13 Oct: pass path exercised on production with real items across all 25 lessons (api v15). The 429 cooldown and daily-cap paths are not evidenced by that run (D-14). |
| D-08 | Gate configurable (replace hard-coded 95 at `AssessmentService.ts:67`); stall telemetry | ENG | Engineering | IN PROGRESS | Gate 0.90 is a config constant, live in api v11; pass_gate is returned to the client (api #6). module_progress view (0017:8) still 0.95, follow-up migration needed. |
| D-09 | Certificate rules enforced and tested | ENG | Engineering | DONE | Auto-issue currently off (A7) 13 Oct: Decision B (AG): certificate issued on viva pass, CERT_AUTO_ISSUE stays off. Hosted: no certificate after 25 lessons alone; assessor viva pass issues it; issuance is idempotent (viva_issue_certificate). Code on api branch at 3221a12 (B-25). Evidence in section 9. |
| D-10 | Capstone / viva / assessor path verified end to end (C1V) | ENG | Engineering | DONE | Tables migrated 0043–0050 13 Oct hosted E2E: capstone, viva request, assessor assignment (by SQL, see B-29), learner blocked from recording a viva (403), assessor pass issues the certificate. Evidence in section 9. |
| D-11 | Cohort report: attempts per lesson, stall rate | ENG | Engineering | NOT STARTED | |
| D-12 | Certificate page and public verification | ENG | Engineering | DONE | 13 Oct: PDF carries verify ID, programme title and holder name; public verify API and page verified signed-out on desktop and phone (frontend v18). The learner Certificates page is not yet visually checked (D-16). |
| D-13 | Attempt cooldown missing (resolved by C2-R2) | ENG | Engineering | IN PROGRESS | Finding 11 Oct; D-07 follow-up 12 Oct: shipped in api #6 (d29eec5, v11) and frontend #7 (v14): 600 s cooldown after a sub-gate submit, daily cap 5 per 24 h (abandoned draws count), 429 ATTEMPT_COOLDOWN and ATTEMPT_DAILY_CAP, pass_gate returned. Not exercised on production with real items: see D-14. |
| D-14 | Import gate: when the first approved items are imported, exercise on hosted with a seeded test learner: a sub-90% submit gives the 600 s cooldown (429 ATTEMPT_COOLDOWN), the fifth draw within 24 h gives the cap (ATTEMPT_DAILY_CAP), a pass completes the lesson, and the browser shows both screens from the REAL api (CORS on the 429 is unproven) | ENG | Engineering | IN PROGRESS | Blocked by D-04 loader/import; limits shipped 12 Oct but cannot fire with 0 items 13 Oct: unblocked, items are imported. Pass path proven. Remaining: a sub-90% submit giving 429 ATTEMPT_COOLDOWN, the fifth draw within 24 h giving ATTEMPT_DAILY_CAP, and the browser showing both screens from the real api (CORS on the 429). |
| D-15 | Failed-submit result screen should state the 10-minute wait before "Try again"; the cooldown countdown is a 1 s timer and drifts in a background tab (server enforces, so harmless) | ENG | Engineering | NOT STARTED | Finding 12 Oct; low |
| D-16 | Learner Certificates page shows a real certificate (list, download, verify link) | ENG | Engineering | REVIEW | Not visually checked; needs the demo learner login. The public verify page is verified (D-12). Functional PASS both viewports; AG to view screenshots. |

## E. Tutor and content

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| E-01 | V-16 map vs seed reconciliation | ENG | Engineering | NOT STARTED | Map committed locally as 889c079 |
| E-02 | Tutor eval on 32-item golden set; expand | ENG | Engineering | NOT STARTED | Only 15 tutor turns ever logged |
| E-03 | CI check: no bank or key text in tutor chunks | ENG | Engineering | NOT STARTED | Corpus clean today (V-09e) |
| E-04 | Tutor load behaviour at cohort concurrency | ENG | Engineering | NOT STARTED | |
| E-05 | A3 boot model-alignment check | ENG | Engineering | NOT STARTED | Moved to start of M2 |
| E-06 | Re-author Tier 2 S14 and S15 content (sources in void Tier 3 set) | STRAT + VAULT | Strategy | DONE | 13 Oct (open decision 4): S14 rebuilt as a self-paced capstone-scoping lesson, S15 as a defence-protocol lesson through the existing viva request flow (migration 0095, items 0097). All 25 lessons ran on production in the 13 Oct E2E. |
| E-07 | V-10: escalation and support queues verified live | ENG | Engineering | NOT STARTED | |
| E-08 | Lesson change to chunk refresh documented and tested | ENG | Engineering | NOT STARTED | |
| E-09 | Tier 1 self-paced conversion, S01-S09 (epic E-09) | ENG + VAULT | Vault | DONE | Frontend v15; migrations 0058-0061 applied 12 Oct 13:59Z (platform-deploy run 38259579965, success); platform main then at 6a482ec. The S10 closer was parked as E-09b and then completed under E-10 (migrations 0084-0087, commit 2f25bae). |
| E-10 | Tier 2 S01-S15 self-paced rebuild, Tier 1 and Tier 2 item pools, certificate and viva flow (epic E-10) | ENG + VAULT | Vault | DONE | Platform main 1d10c56. Migrations 0080-0098 on disk: S10 rebuild 0084-0087, Tier 2 rebuild 0089-0091, 0094, 0095, item loads 0080-0082, 0087, 0092, 0093, 0096, 0097, Tier 1 wording 0098. Hosted E2E 13 Oct drove all 25 lessons to a certificate (section 9). Production application of 0098 is unverified (B-27). |
| E-11 | Visual check of S01 and S04 code blocks and wide tables on desktop and phone | ENG | Engineering | IN PROGRESS | Not yet checked. Tier 1 S01/S04 tables PASS both viewports, Tier 1 has 0 code fences; Tier 2 S01/S04 code blocks unchecked. |

## F. Reliability and scale (ENG)

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| F-01 | A4 per-user rate limits (cohort of target size does not trip) | ENG | Engineering | NOT STARTED | 100 req/min per tenant still caps a cohort at about 1.7 req/s PHASE: PILOT-GATE. |
| F-02 | L1 load test with corrected k6 reading; publish max safe cohort on current plan | ENG | Engineering | NOT STARTED |  30 Oct, infra 1f0ddf8: a k6 script (benchmarks/fly-capacity.js) and a runbook with 25/100/250/500 VU acceptance gates exist. What is missing is the run and the published safe cohort, not the apparatus (N-17, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]). |
| F-03 | B1 backup and restore drill | ENG | Engineering | NOT STARTED | Needs Pro for managed backups; logical dumps meanwhile PHASE: PILOT-GATE. |
| F-04 | B3 health checks and B4 alerting to AG's phone | ENG | Engineering | NOT STARTED | PHASE: PILOT-GATE. |
| F-05 | HARD security checklist | ENG | Engineering | NOT STARTED | |
| F-06 | E1 auth email deliverability and DKIM for `quintt.co.in` | ENG | Engineering | NOT STARTED | 14 Oct AG: Supabase custom SMTP via Resend is on (sender noreply@quintt.co.in); verification and recovery emails delivered; SPF and DKIM state not recorded. PHASE: PILOT-GATE. |
| F-07 | Fly sizing and autoscale | ENG | Engineering | NOT STARTED | |
| F-08 | Deploy/rollback/incident runbook | ENG | Engineering | NOT STARTED | Rollback targets captured 2026-10-11 (Fly timestamps UTC), Personal org, region sin: frontend quintt-academy-academy-frontend v9, Sep 28 11:53, tag deployment-01M3KXRF0042AGRG9JWYX4Q2F9, digest sha256:c102700ccd78667c9930d764de39f5215d7a699b9d80e8f3f9b6dd6798647508; api quintt-academy-academy-api v5, Sep 28 11:37, tag deployment-01M3KWTM6C0A2RMQBDZ2PZSADH, digest sha256:3a6cf78c5c3793343a6593edbc00a24c95eab6aaede71ad17cb9f45c426a584b; tutor quintt-academy-academy-tutor v10, Sep 24 15:47, tag deployment-01M357BX8Y8FN8BDSREV3104YA, digest sha256:3a2187087ff877a1d9946682c9898795aeed527f10236f71a4d514d89ad4ae84. Images carry no SHA labels (see B-05b). Rollback not yet drilled. 13 Oct: current api v15 (image deployment-01M4V0DRRYJ6XZP21SM5ER1CV7), frontend v18 (image deployment-01M4V2M1EDBTDAN28X3NAQXQT8); rollback targets frontend v17 (image deployment-01M4V1RZJP4SMC98YDVBGVPQF2) and api v14. Current rollback targets are in section 9 (15 Oct): api v18, frontend v21. |
| F-09 | D22 dump procedure before every migration | ENG | Engineering | IN PROGRESS | Procedure run twice (dumps #1, #2); restore unproven, see F-03. |
| F-10 | D30 cost guardrails: tutor caps, token logging, weekly cost report | ENG | Engineering | NOT STARTED | |
| F-11 | Hosted robot checks (Playwright e2e:hosted, 10 tests) against production | ENG | Engineering | DONE | frontend PR #5 badf8ea, 10/10 passing. |

## G. Legal, privacy, compliance

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| G-01 | P1 consent capture; 18+ confirmation at signup | ENG | Engineering | NOT STARTED | 15 Oct: the roster 18+ attestation exists (C-02); signup-time 18+ confirmation and consent capture are not evidenced. PHASE: PILOT-GATE. |
| G-02 | B7 processor register incl. AWS DPA note; privacy notice lists all processors | STRAT + ENG | Legal | NOT STARTED | |
| G-03 | V-11 embeddings path verified | ENG | Engineering | NOT STARTED | |
| G-04 | B2C enrollment agreement and checkout terms (V-12) | ENG + STRAT | Legal | NOT STARTED | |
| G-05 | Institutional agreement template | STRAT | Legal | NOT STARTED | AG handles legal review |
| G-06 | Residency wording: Mumbai database, Singapore compute, Bedrock ap-south-1; ADR P-001 amended | STRAT | Strategy | NOT STARTED | |
| G-07 | GST: prices final while unregistered; no "+GST" wording | STRAT + ENG | Finance | DECIDED | D27 |

## H. Commercial and operations

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| H-01 | Price register v1.0 into canon (wording: final prices, not GST-registered) | STRAT | Strategy | NOT STARTED | B2C ₹10,000; pilot ₹5,000; volume ₹3,500; floor ₹3,000; coupons capped at 50% |
| H-02 | TNSDC pilot terms | AG + STRAT | GTM | WAITING | Depends on A-10 |
| H-03 | College pilot terms | AG + STRAT | GTM | OPEN | Walk-ins in progress |
| H-04 | Sponsored seat purchase and invoicing flow | AG | Finance | NOT STARTED | |
| H-05 | Institution onboarding runbook | STRAT + ENG | GTM | NOT STARTED | |
| H-06 | Learner and staff onboarding guide | STRAT | GTM | NOT STARTED | |
| H-07 | Support process and escalation | AG | GTM | NOT STARTED | |
| H-08 | Sponsor reporting template and learner ID format | STRAT | Strategy | NOT STARTED | |
| H-09 | TNSDC correction note (model, compute region, 90% gate) | STRAT + AG | GTM | OPEN | Draft delivered 11 Oct; send with Monday follow-up |
| H-10 | Walk-in fallback runbook and report script (D25) | ENG | Engineering | NOT STARTED | Unblocked: A7 deployed. |
| H-11 | TNSDC demo Thu 15 Oct 2026: rehearsal runbook, demo accounts ready, rollback path known | ENG + AG | GTM | IN PROGRESS | Production api v15 and frontend v18. Rollback: frontend v17, api v14. Demo accounts in B-30. 13 Oct: runbook written, rehearsal pending AG. Demo moved to Fri 16 Oct 2026 11:00 IST (AG, 14 Oct). |

## I. Programme portfolio (M3)

| ID | Task | Lane | Domain | Status |
|---|---|---|---|---|
| I-01 | Faculty track as no-fee cohort with coordinator view | ENG | Engineering | NOT STARTED |
| I-02 | Faculty co-examiner role | ENG | Engineering | NOT STARTED |
| I-03 | Tier 2 Distinction at scale; assessor capacity plan | ENG + STRAT | Strategy | NOT STARTED |
| I-04 | `programmes` content packs and per-programme entitlements | ENG | Engineering | NOT STARTED  30 Oct, platform 1d10c56: confirmed absent — program is free text with CHECK constraints in 0022, 0023 and 0054, coupons admits only ai_governance (0053), and entitlements.program is unconstrained. No programmes table, no content packs, no fde value. Enabling FDE needs a migration touching four constraints plus a backfill (N-18, [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]).  30 Oct: the api preflight for `feat/org-dashboard` lists `src/config/programs.ts` and `src/contracts/orgs.ts` among 47 changed files — a programme config exists at the API layer. This does **not** contradict the platform finding (`AUDIT-PL-001` found no `programmes` table, no enum, and four CHECK constraints to touch), but it means programme support is partly built above the schema. Verify the file's contents after the parity merge before scoping the I-04 migration. |
| I-05 | Trainer Certification | ENG | Engineering | NOT STARTED |
| I-06 | Showcase and hackathon tooling | ENG | Engineering | NOT STARTED |
| I-07 | Attendance and evidence capture (only if a sponsor requires) | ENG | Engineering | NOT STARTED |
| I-08 | Remove Tier 3 from every surface | ENG + STRAT | Strategy | NOT STARTED |

## J. Vault and governance

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| J-01 | Push curriculum source map; Engineering answers Tier 2 S07 and Tier 1 S07 from the map | VAULT + AG | Vault | OPEN | Vault commit 889c079 verified; pushed; 889c079 is an ancestor of origin/main (map lives at `03_Verticals/03_MindFleet-Academy-Platform/curriculum-source-map-v1.0.md`) |
| J-02 | Drop `02_MindFleet-Academy` from the Engineering sync after J-01 passes | AG | Founder | DONE | Folder stays in vault 13 Oct: AG removed 03_Verticals/02_MindFleet-Academy from the Engineering project sync. The folder stays in the vault. |
| J-03 | RULE-01: amend AGENTS.md reference-only rule | VAULT + STRAT | Vault | OPEN | STEP-0 extraction pending |
| J-04 | Decision-Log entries (pilot scope, residency, pricing, Tier 3, completion model, certificate rule, 90% gate) | STRAT + VAULT | Strategy | NOT STARTED | |
| J-05 | Supersede the two Blueprint v1.0 copies; this register and the hand-off documents become the source | VAULT | Vault | NOT STARTED | |
| J-06 | Programme status register | STRAT | Strategy | NOT STARTED | |
| J-07 | Document corrections (Cloudflare/Langfuse/Trophy as specified-not-deployed; Mac Mini embeddings; ZeptoMail to Resend; ELCOT/TNeGA wording in Deck v4 and DPR v3) | VAULT + STRAT | Vault | NOT STARTED | |
| J-08 | Gate evidence archive | VAULT | Vault | NOT STARTED | |
| J-09 | Session summaries per continuity protocol | STRAT | Strategy | NOT STARTED | |
| J-10 | Tracker and hand-off committed to `02_Functions/03_Engineering-and-Technology/` and kept current | VAULT + STRAT | Vault | DONE | pushed to origin/main: 814dd42, b12e4f3 |
| J-11 | Both projects' syncs include `02_Functions/03_Engineering-and-Technology/`; Engineering can read the tracker and hand-off | AG | Founder | DONE | AG confirmed Engineering project reads the tracker, 12 Oct. |
| J-12 | Tracker update protocol exercised: first ENG report carries a `Tracker update` line and the tracker is updated | ENG + VAULT | Vault | DONE | first ENG report with Tracker update line; V1 CAS commit b12e4f3 |

## K. Hackathon module (M2; gate W unaffected)

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| K-01 | Design proposal | ENG | Engineering | IN PROGRESS | HS0 partial, HS0b pending. Source: masterpod handoff 15 Oct; rulings D47 to D50. 15 Oct: HS0b: consent_events has a database CHECK on purpose (migration needed for new purposes); LiteLLM has a master key only (no virtual keys, budgets or rate limits); no token logging anywhere; no egress control, queue or GitHub integration; the certificates bucket is created out of band; a second Fly app does not fit the existing deploy scripts. Design proposal v0.1 drafted and awaiting masterpod. |
| K-02 | H0: spec, versioned rubric table design, calibration plan | ENG | Engineering | NOT STARTED | Source: masterpod handoff 15 Oct; rulings D47 to D50. |
| K-03 | H1: intake, ownership proof, snapshot, deterministic audit, manual review | ENG | Engineering | NOT STARTED | migrations blocked by B-27. Source: masterpod handoff 15 Oct; rulings D47 to D50. |
| K-04 | H2: AI audit and practitioner queue | ENG | Engineering | NOT STARTED | Source: masterpod handoff 15 Oct; rulings D47 to D50. |
| K-05 | H3: teams, leaderboard, institutional events | ENG | Engineering | NOT STARTED | Source: masterpod handoff 15 Oct; rulings D47 to D50. |
| K-06 | Calibration set of 15 to 20 repos, about 12 genuine and 8 adversarial | STRAT | Strategy | NOT STARTED | Source: masterpod handoff 15 Oct; rulings D47 to D50. |
| K-07 | Privacy notice and processor register update for GitHub and the LLM | STRAT | Legal | NOT STARTED | Source: masterpod handoff 15 Oct; rulings D47 to D50. |
| K-08 | Measured cost quote on 5 sample repos | ENG | Engineering | NOT STARTED | Source: masterpod handoff 15 Oct; rulings D47 to D50. |

## L. Programme catalogue and Start here

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| L-01 | Catalogue dashboard: AI Governance tile with progress and Continue, coming-soon tiles unchanged | ENG | Engineering | DONE | REL5, frontend release v25 (4847314), 16 Oct 2026.  30 Oct: the work was promoted into the release line, not merged — `feat/programme-catalogue` still holds the origin commits under different SHAs (`8221fc4` against `c6f327c`). **Do not merge that branch**: it would re-apply REL5 content (N-30). |
| L-02 | Programme page /programme/$slug (tiers, learning signals, banner) and the one-time Start here step | ENG | Engineering | DONE | REL5.  30 Oct: the work was promoted into the release line, not merged — `feat/programme-catalogue` still holds the origin commits under different SHAs (`8221fc4` against `c6f327c`). **Do not merge that branch**: it would re-apply REL5 content (N-30). |
| L-03 | Start here content: How it works, Tier structure, Who benefits, Career pathways with footnote (AG approved the wording 15 Oct; the Lessons section removed) | ENG | Engineering | DONE | REL6, frontend release v26 (7421c03). |
| L-04 | Strategy validation of the career streams and pathway wording with employers, plus the recognition statement | ENG | Strategy | OPEN | AG approved the text on 15 Oct; hiring claims are unresearched. |
| L-05 | Move each pathway line inside its stream card under "Prepares you for" | ENG | Engineering | OPEN | post-demo. |
| L-06 | Decide whether Start here enters the tutor corpus | ENG | Strategy | OPEN |  |

## N. Delivery programme (30 Oct 2026)

Sequenced in [[Academy-Delivery-Roadmap-2026-Q4-v1.0]]. Track A is time-boxed by the Fly cutoff; Track B is the product work; Track C is deliberately deferred.

| ID | Task and done-when | Lane | Domain | Status | Evidence / note |
|---|---|---|---|---|---|
| N-63 | A0: confirm DNS and decide the canonical domain | AG | Founder | OPEN | **DNS resolved 30 Oct:** `quintt.co.in` is registered and managed at **Wix**, so Route53 leaves the architecture — one `learn` CNAME to the ALB plus one ACM validation CNAME. **Still open:** the platform is live at `learn.quint.co` (`.co`), not `quintt.co.in`. Decide which is canonical before A3 — a demo link that does not resolve is the one failure that cannot be explained away. |
| N-64 | **A1: inventory six services, write any missing Dockerfile** | ENG | Engineering | OPEN | Unknown whether any image was built by hand on Fly rather than from the repo.  Founder believes Dockerfiles exist but has not confirmed, so A1 verifies rather than assumes; if any service was built by hand on Fly, A1 stretches from hours to a day. |
| N-65 | A2–A3: ECR + CI build; EC2 + Compose + ALB + ACM + Route53 | ENG | Engineering | OPEN | Design in [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]. ≈$79/month. |
| N-66 | A4: deploy mechanism — target-group swap under 2 min, zero downtime, one-command rollback | ENG | Engineering | OPEN | The property that keeps Tracks A and B independent. |
| N-67 | A5: uptime alert to phone, 7-day log retention, billing alarm at $100, daily snapshot + one rehearsed restore | ENG | Engineering | OPEN | Closes N-38 for the Academy. |
| N-68 | A6–A7: 48 h dual-run, DNS cutover, Fly decommission | ENG | Engineering | OPEN | Dual-run converts a DNS mistake from an outage into an inconvenience. |
| N-69 | **B1: shell fixes — watermark overlay above content, content column width, role-scope the learner sidebar** | ENG | Engineering | OPEN | Three defects visible in the 30 Oct dashboard screenshot. D-1 is a layering bug that degrades contrast on the primary CTA. |
| N-70 | **B7: demo seed data — 3 colleges, rosters, enrolments, 5 completed lessons, 1 issued certificate** | ENG | Engineering | OPEN | Without it every redesign is judged against an empty screen. |
| N-71 | **B2: catalogue redesign — replace three identical locked tiles, active-programme card carries the page, mastery map replaces the 4px progress bar** | ENG | Engineering | OPEN | 3.5 days with B1 and B7 produces the minimum viable WOW. |
| N-72 | **B4: governance diagrams — decision-rights tree, risk classification flow, escalation ladder, audit chain** | ENG | Engineering | OPEN | Highest value per day. Hand-authored SVG in React, themable, focusable, animated. A governance product currently ships zero governance artefacts. |
| N-73 | B3, B5, B6: lesson experience, certificate reveal with verification page, motion system | ENG | Engineering | OPEN | Certificate verification also answers a procurement question by demonstration. |
| N-74 | C1: interactive labs | ENG | Engineering | NOT STARTED | 4–8 weeks. Post-demo; Track C in the roadmap. |
| N-75 | C2: text-to-speech and speech-to-text | ENG | Engineering | NOT STARTED | 2–3 weeks. Post-demo. |
| N-76 | C5: reconcile the production migration ledger (0061 to chain head) | ENG | Engineering | OPEN | **Gate on every real deploy.** The chain builds from zero since 30 Oct; the production ledger was never reconciled. Hosting choice does not change this. |
| N-77 | **Apply the official Quintuple palette** — Platinum 50 ground, Amethyst 500 primary, Topaz 500 action, Verdant/Crimson/blue as state | ENG | Engineering | OPEN | Measured against WCAG: **Topaz 500 `#e6a520` is 2.15:1 on light ground** — fails even the 3:1 UI threshold, so it is a fill colour only and never text or an icon. Gold fills take dark text (6.34:1). Verdant cannot carry white text; Crimson must **only** carry white text (2.98 with dark). Darker steps for Amethyst/Verdant/Crimson already exist in `Design-System.md` v0.3 as `#7A3F91`/`#2E6B46`/`#8B1E1E` and all clear AA; there is no usable darker Topaz, which confirms gold as accent-and-fill. Mapping in [[AI-Governance-Experience-v1.0]]. |
| N-78 | `Design-System.md` v0.3 is missing the brand primary and the signal colour | ENG | Engineering | OPEN | `#9B6FC4` (Royal Amethyst 500) and `#3B82F6` (signal blue) appear nowhere in the document, though the other five palette values and their darker steps do. **The vertical is read-only per `AGENTS.md`**, so the correction is specified in [[AI-Governance-Experience-v1.0]] and lands as a frontend token change, not a vertical-doc edit. |
| N-79 | Execute **`BUILD-AWS-010`** — Fly to AWS, nine steps, `academy-infra` | ENG | Founder | READY | Written 30 Oct. Steps 1–8 are safe while R-1 is open because lift-and-shift deploys no new code; the cutover step is where that stops being true. Step 1 verifies the Dockerfiles (R-9) rather than assuming them, and the packet closes with the nine properties from the roadmap. |
| N-80 | Execute **`BUILD-FE-011`** — palette and the six dashboard defects, seven steps, `academy-frontend` | ENG | Founder | READY | Runs after `BUILD-AWS-010` in schedule but not in mechanism. Takes B0 and B1 — tokens, watermark layering (D-1), the viewport (D-2), locked state (D-3), identity card (D-4), progress (D-5), learner navigation (D-6). Leaves D-7 for B4, because removing a watermark does not put a governance diagram on the dashboard. |
| N-81 | `BUILD-FE-011` will land `#9b6fc4` and `#3b82f6` as frontend tokens, not as an edit to `Design-System.md` | ENG | Engineering | DECIDED | The vertical is read-only per `AGENTS.md`. The design system therefore stays incomplete relative to the official palette by two values, and the vault records that gap here rather than resolving it by editing a document it is not allowed to edit. |
| N-82 | Vertical frontmatter compliance debt — **21 status defects, 17 missing `type`, 17 missing `last_updated`** | ENG | Engineering | OPEN | Measured 30 Oct across all 36 documents in `03_Verticals/03_MindFleet-Academy-Platform/`. Non-sanctioned statuses in use: `Accepted` (6), `Specified` (4), `Living` (2), `PROPOSED` (1), `approved` (1), one prose sentence; six have no status at all. Seventeen use `doc_type` instead of `type`, or omit it. **Not swept**, because `status` encodes granted authority and translating `Accepted` → `locked` is a Founder call, not a mechanical edit. Only `Academy-Pilot-Readiness-Blueprint-v1.0` was normalised on 30 Oct, and only because it says of itself that it is not canonical. |
| N-83 | **Vertical ↔ function linkage is now explicit** | ENG | Founder | DONE | All 36 vertical documents carry a programme-link banner naming the governing `02_Functions` documents. [[Vertical-Core-Docs-Linkage-Registry-v1.0]] records each document, its authority, and every divergence. The authority rule: **the vertical says what the product is; the function says what we are doing about it now.** Content in the vertical was not rewritten — the superseded facts stay, and the banner names the winner. |

## O. Audit findings (continued)

## M. Audit findings (30 Oct 2026)

Produced by the five repository audit packets and verified against the vault in [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]. Row status is `OPEN` until a build packet closes it. These rows are **not** folded into the section 11 counts; they fold in at the next full recount.

| ID | Finding | Lane | Domain | Status | Note |
|---|---|---|---|---|---|
| N-01 | Second ungated production migration path: `npm run db:migrate` applies all 96 migrations over `DATABASE_URL`, no confirm / ref / CI check, no dry run | ENG | Engineering | OPEN | PILOT-GATE. `pipeline/migrate.ts`. Extends B-27. |
| N-02 | That path ends with `GRANT ALL` on every table, sequence and function to `anon` and `authenticated` | ENG | Engineering | OPEN | PILOT-GATE. Contradicts 0013, 0032 and 0056 least-privilege posture. |
| N-03 | Supabase CLI unpinned: `version: latest` in `platform-deploy.yml`, not a devDependency | ENG | Engineering | OPEN | The tool that applies migrations can change without a commit. |
| N-04 | CI never runs the organisation tests: `npm test` is `tsx --test tests/rls.test.ts` | ENG | Engineering | OPEN | C-01's "12 pass" is a local run, not a gate. |
| N-05 | Tutor does not write its own audit record; `audit.service.ts` is unwired and G2 is delegated to the relay | ENG + STRAT | Strategy | OPEN | Contradicts SPEC-TU-001 §7. Needs a ruling: fix the runtime or amend the spec. |
| N-06 | Abstention gate passes on `length >= 2` **and** `max(score) >= 0.70`, so one strong chunk plus one at 0.0 passes | ENG | Engineering | OPEN | PILOT-GATE. The locked rule requires two chunks each clearing the floor (SPEC-TU-001 C2 step 2, ADR-P-003 D-B1). |
| N-07 | Retrieval, database and embedding failures return 500; only LLM unavailability returns 503 | ENG | Engineering | OPEN | PILOT-GATE. B-03's evidence overstates the code. |
| N-08 | RAGAS gate absent from CI; per-style-mode faithfulness unmeasured and currently unmeasurable | ENG | Engineering | OPEN | PILOT-GATE. Every golden case uses `style_mode='standard'`. Infra-Spec §9 requires the per-mode gate. |
| N-09 | AP-045 golden Q&A set now exists (32 cases, GQ-001 to GQ-032), single-mode only; GQ-005 stale | STRAT + ENG | Strategy | OPEN | Updates Infra-Spec §9 and ADR-P-003 D-C2, which still say Not Started. |
| N-10 | `--t-num` is declared and never used (0 occurrences; the other 31 tokens each appear at least twice) | ENG | Engineering | OPEN | The unused token is the tabular-numeral one. |
| N-11 | Frontend rebuilds observability in-app instead of handing off to Grafana | ENG + STRAT | Strategy | OPEN | Contradicts Design-System §5 principle 6. |
| N-12 | An api test harness falls back to a literal JWT signing secret when `SUPABASE_JWT_SECRET` is unset | ENG | Engineering | OPEN | B-11 family. The literal was redacted in the relay; treat as exposed until reviewed and rotated. |
| N-13 | B-38 premise wrong: the infra Metabase README claims a LIVE app with URL, machine ID and volume | ENG | Engineering | OPEN | Settled only by a live check, which no packet performs. |
| N-14 | Rate limiter degrades silently to per-process budgets when Redis errors | ENG | Engineering | OPEN | With N machines the effective limit is N x the configured budget. Ties to F-01. |
| N-15 | No route in the frontend sets a page title; no `index.html` (SSR) | ENG | Engineering | OPEN | B-19 is repo-wide, not assessment-only. |
| N-16 | B-51 not reproducible on main at `a9aa8aa8`: no `orgs/claim` call exists | ENG | Engineering | OPEN | Check against deployed v22 before closing. |
| N-17 | F-02 apparatus exists (k6 script plus a runbook with 25/100/250/500 VU gates); the run and the published cohort do not | ENG | Engineering | OPEN | F-02 remains correctly NOT STARTED for the run itself. |
| N-18 | I-04 confirmed absent; enabling FDE needs a migration touching four CHECK constraints plus a backfill | ENG + STRAT | Strategy | OPEN | 0022, 0023, 0053, 0054. Cheapest now, with one programme live. |
| N-19 | api `main` is 25 commits behind recorded production; production code lives on `feat/org-dashboard`, not `main` | ENG | Engineering | OPEN | PILOT-GATE. `3b4c93b` is mid-branch. Quantifies B-25.  30 Oct: remedy in flight — branch `14f69ba` carries `3b4c93b`; api PR #8 open. Row closes when the PR merges. |
| N-20 | Frontend deployed commit cannot be determined: no SHA stamp, main and last recorded release 30 commits apart | ENG | Engineering | OPEN | PILOT-GATE. Fix is B-15, not a merge.  30 Oct: not yet closed. PR #11 puts `7421c03` on `main`, which resolves *which commit production ran on 16 Oct*; it does not resolve *what production runs now*. The stamp is still missing and remains the fix. |
| N-21 | Stranded branches are a stack, not independent lines (frontend 11-20-24-28-29-30; api 2-22-25-28) | ENG | Engineering | OPEN | Counts only; ancestry to be proven by RECON-BR-002 before any merge. |
| N-22 | Five local branches hold commits on no origin ref: api `dd82399`, `d670d61`, `7e88ffd`; frontend `05ed371`, `ba57ecf` | ENG | Engineering | OPEN | Only single-copy state in the estate. Two look like duplicates of shipped work; push first, then decide. Never delete.  30 Oct: **closed as a preservation step.** All five pushed fast-forward; `unpushed_after=0` for each. Absence 2 is now clean in all five repositories. Two are confirmed duplicates of shipped work, not lost work: api `dd82399` (fast-forwarded `92f50fd`, the api #5 head recorded in D-07) sits above `d29eec5`, so D-13's cooldown/cap/pass_gate content is on `main`; `hotfix/d2-version-stamp` fast-forwarded `a39b563`, the D2 commit already recorded in B-05. Same shape on the frontend (`a9707af` per B-02). Nothing deleted; nothing merged. |
| N-23 | Frontend local main 5 behind origin, working tree 27 untracked | ENG | Engineering | OPEN | Any recent manual check there ran against stale code.  30 Oct: local `main` confirmed 5 behind `origin/main` (`ec6de87` vs `a9aa8aa8`). No action needed — the reconciliation branches from `origin/main`, so a stale local checkout cannot contaminate the merge. |
| N-24 | 46 merged local branches, 2 stale worktrees, 1 stash | ENG | Engineering | OPEN | Hygiene that let B-25 read as REVIEW for 12 days. |
| N-25 | Platform history rewritten: `refs/original/refs/heads/main` at `3fc9a27`, 17 Aug | ENG | Engineering | OPEN | Pre-rewrite SHAs may not resolve; also causes false STALE in ref comparisons. |
| N-26 | `fix/certificate-name-and-title` merged on frontend (`531a645`) but stranded on api (`3221a12`, PR #7 open since 13 Oct) | ENG | Engineering | OPEN | User-facing certificate fix exists on one half of the pair only. |
| N-27 | Platform PR #9 `fix/e09-learner-segment-headings` (`9e65968`) open and not in the vault record | ENG | Engineering | OPEN | Second open PR on the same repo, unrecorded.  30 Oct: `BUILD-BR-003` Step 4 read it — MERGEABLE/CLEAN, 2 files, 1 commit. The first `gh pr view` returned `UNKNOWN` and the re-run returned CLEAN, which is why the packet says re-run rather than conclude. Not merged: both PRs touch seeded content and wait on the decision. |
| N-28 | api `feat/org-analytics` tip `36e248e` is the REL3 candidate rolled back 15 Oct (`HELD: no GO`) | ENG + STRAT | Strategy | OPEN | PILOT-GATE. Merging by depth would put rolled-back code on main. Reconcile to production parity instead. |
| N-29 | Frontend forks at `org-dashboard`: `programme-catalogue` (29) and `start-here-trim` (30) are sibling tips; one merge cannot close the gap | ENG | Engineering | OPEN | `programme-catalogue` still holds 4 unreleased analytics commits (`ee9bc10`, `9aa6784`, `8335088`, `9ecbcdf`) above `org-dashboard`. |
| N-30 | Merging `programme-catalogue` would re-apply content already shipped as REL5 (frontend v25 `4847314`) | ENG + STRAT | Strategy | OPEN | Same content, different SHAs. The catalogue shipped by promotion, not merge. Decision is whether C-21/C-22 analytics is still wanted, and if so take those four commits onto a fresh branch. |
| N-31 | `feat/c00-org-contracts` is stranded on both sides: api `29930cd` (2) and frontend `9dbad30` (2) | ENG | Engineering | OPEN | Cross-repository pair. Merge both or neither; one half alone is worse than neither.  30 Oct: both halves read — api `29930cd`, frontend `9dbad30`, same subject "C-00a: per-row roster validation + fraction units". Confirmed a pair. Awaiting a merge-both-or-neither decision. |
| N-32 | `feat/auth-visual-redesign` holds 11 commits of stranded visual work based before PR #10 | ENG + STRAT | Strategy | OPEN | 26 files, +546/-262. Read before the frontend redesign is scoped: it may already contain a rejected attempt.  30 Oct: read at tip `18bc792` "Add accessible accent text utility". Still 11 commits, pre-PR-#10. Decision deferred until the frontend redesign is scoped. |
| N-33 | api working directory is checked out on `feat/org-analytics`, not `main` | ENG | Engineering | OPEN | Production-plus-three, tip = rolled-back `36e248e`. Any recent command run there operated on non-production code. Preserve the `3b4c93b` evidence worktree; never prune it.  30 Oct: the working directory has moved off `feat/org-analytics` onto `chore/reconcile-main-to-production`. `feat/org-analytics` itself is untouched and still holds its three commits above production. |
| N-34 | The five at-risk branches are stale, not recent | ENG | Engineering | OPEN | Two-way diffs show mass deletions (`hotfix/d2-version-stamp` +1477/-8703) because they predate months of main. Push for preservation; do not merge. |
| N-35 | api CI has been red since 13 Oct: platform `0083_s10_activity_fix.sql` asserts a `match_title` pre-state that no committed migration produces, and api CI applies platform `main` on every run | ENG | Engineering | OPEN | Diagnosed 30 Oct by `RECON-BR-004`. **PR #7 (13 Oct) fails identically, so #8 is not the cause.** 0083 landed on platform `main` at `2f25bae` (13 Oct, 09:12 UTC); api `main`'s last green run is PR #6 (12 Oct, 05:49 UTC). Seventeen days red with no alert. Fix in [[BUILD-CI-005-make-api-ci-green-v1.0]] — gated on whether 0083 has ever reached production.  30 Oct, root cause pinpointed: `0058_lesson_segments_alignment.sql:765` sets S10 `match_title` to `Activity 1 — Self-paced practice`; `0083:9` asserts the bare `Self-paced practice`, which no migration produces. `0083` was never deployed (last successful `platform-deploy` `38259579965`, 12 Oct 13:59Z; `0083` landed 13 Oct 09:12Z), so it is unreleased code and belongs to fix site 1A. Fix in [[BUILD-CI-005-make-api-ci-green-v1.0]] v1.1. |
| N-36 | Five pull requests were opened and three merged under the `quintt-ai` account with no originating command in the session — api #9/#10/#11, frontend #12/#13 | Founder | Founder | OPEN | `RECON-BR-004` established the facts: all authored `quintt-ai`, timestamps 23:17–23:21Z, one PR opened and merged within 11 seconds. The session's only writes were `git push -u` (Step 1) and one `gh pr create` each for api #8 and frontend #11. api #9/#10/#11 closed 30 Oct. **Frontend #12/#13 were merged** and verified harmless: net diff from `a9aa8aa8` is 41 files / +5413-193, identical to the Step 3 merge, so the hotfixes were true duplicates. Hypothesis unresolved — see B-11; credential sweep precedes any further automated step. |
| N-37 | api CI is not hermetic: it checks out `quintt-ai/academy-platform` at `ref: main`, so any platform commit can red api, and a platform **branch** fix cannot be tested before merge | ENG | Engineering | OPEN | This is how 17 days of red went unnoticed — the failure was in another repository. [[BUILD-CI-005-make-api-ci-green-v1.0]] Step 2 works around it with a throwaway api branch that pins the platform fix branch. The durable fix is pinning platform to a commit SHA, or running the two repos' CI together. |
| N-38 | No alerting on CI: 17 consecutive failing runs on `main` produced no signal | ENG | Engineering | OPEN | api `main`'s last green run was 12 Oct; every run since is red and nothing noticed. Same class as B-13 (frontend has no CI at all). A repo can be silently red indefinitely. |
| N-39 | `0086_s10_activity_fix2.sql` — the corrected follow-up to `0083` — has never run, because the chain dies at `0083` first | ENG | Engineering | OPEN | `0086` header: "0083's pre-state check assumed an old match_title that 0058 had already aligned". The repository diagnosed this itself on 13 Oct; the fix existed and was unreachable. Consequence: whatever wording correction `0086` carries is absent from every environment, production included. It becomes live the moment `0083` defers to it. **v1.1 of [[BUILD-CI-005-make-api-ci-green-v1.0]] wrongly stated that `0086` presumes `0083` applied — corrected in v1.2, see N-40.** |
| N-40 | `0083` and `0086` are mutually exclusive fixes for the same wording problem, and only one can run in a linear chain | ENG | Engineering | OPEN | `0083` requires `match_title = 'Self-paced practice'` (unproducible) and removes `co-ordinator`/`Tier 1 certificate`; `0086` requires one of those present. `0084` asserts `self_paced_activities` unchanged and `0085` never touches it, so nothing restores the wording between them. Making `0083` apply therefore aborts `0086`. Resolution in [[BUILD-CI-005-make-api-ci-green-v1.0]] v1.2: `0083` defers — early return when `0058` has aligned the title — leaving the corrected fix to `0086`. Not yet executed.  **Executed 30 Oct: proven effective** — the chain then applied `0086` for the first time ever. |
| N-41 | `0098_t1_wording_reconcile.sql:28` hardcodes a production item id (`cd0bf5c5-…`) that `0087` cannot generate | ENG | Engineering | OPEN | `0087:14-17` inserts items with `gen_random_uuid()`, so the id differs on every fresh database; `0098` names production's id directly. Its `count(*)` is 0 and the guard raises. **Worse: the UPDATEs at lines 30-31 target the same absent id and would silently update nothing** if the guard were relaxed. Fix in [[BUILD-CI-006-migration-chain-reproducible-v1.0]]. |
| N-42 | The migration chain has never been reproducible from zero | ENG | Engineering | OPEN | Two independent defects now prove it: `0083` asserted a pre-state no migration produces, and `0098` names a row id only production holds. Any new environment — staging, dev, DR — is unbuildable from the repository alone. Found only because api CI applies the chain on every run (N-37). |
| N-43 | `academy-api/scripts/init-test-db.ts` never subscribes to Postgres notices, so every `RAISE NOTICE` in the chain is discarded | ENG | Engineering | OPEN | `0083`'s deferral was verified only indirectly, by `0086` applying. Any future deferral or skip is invisible, and a green run proves the chain finished without proving it finished as intended.  **30 Oct, scope widened:** the same is true of the **platform** local rebuild — Node's `pg` client discards server NOTICEs, so `0099`'s success message was invisible until the DO block was re-run through `psql`. Two repositories now have chains whose own narration is unreachable. |
| N-44 | Production data has a provenance the migrations do not describe | ENG | Engineering | OPEN | Production holds `cd0bf5c5-…`; the chain generates a different id every run. So production's rows were not created by this chain — a seed, script or manual insert did it. This is B-22 in data rather than in a precondition. **Consequence: a green api CI must never be read as "the repository can rebuild production".** |
| N-45 | api PR #8 was merged before the platform fix it depends on was merged | ENG | Engineering | OPEN | api CI builds against platform `main`, so merging #8 while platform `main` still carried the broken `0083`/`0098` leaves api `main` red. The parity ref condition is met; the CI condition is not. Sequence inversion, not damage — closed by merging platform #13. **Unconfirmed whether a human merged #8 while the check was red**; if not, it is a second occurrence of N-36 and B-11 becomes the priority. |
| N-46 | Two test suites seed the same auth user, colliding on `users_email_key` | ENG | Engineering | OPEN | `assessor-assignment.test.ts` and `org-sponsored-access.test.ts` both seed `g4-admin@orgtest.local`; `seedAuthUser` guards only `ON CONFLICT (id)`. Real bug on `main` (`73bd2e4`), **latent because the migration chain never completed, so nothing reached that code**. Namespaced to `g4-assessor-admin@orgtest.local`, commit `8da6d1c`. Fix lives on the throwaway verification branch and must be cherry-picked to `main`. |
| N-47 | On the next `platform-deploy` dispatch, `0086` will apply to production for the first time ever | ENG | Engineering | OPEN | `0086` has never run anywhere, because `0083` blocked it. Merging platform PR #13 makes the chain executable, so the deploy that eventually follows will apply `0083` (deferred), `0086` (the wording fix) and `0098` (business-key update) to production together. **The wording `0086` sets is the wording production will end up with** — read it before any deploy. This is a queued production content change, not only a CI fix. |
| N-48 | The items validator run of 30 Oct has an ambiguous ref, and a later report says platform `#13` is still unmerged | ENG | Engineering | OPEN | One message states "platform PR #13 merged"; a later one lists "merging platform PR #13" as still pending. The two cannot both hold. If #13 is unmerged, the validator ran against a tree `main` does not contain and B-31 cannot be closed on it. Resolve with `gh pr view 13` before interpreting the green run.  **Resolved 30 Oct:** `gh pr view 13` → `state=MERGED`, `mergedAt=2026-10-30T00:43:17Z`. |
| N-49 | The items validator checks manifest consistency only — it cannot detect drift from `_src` or from the migration chain | ENG | Engineering | OPEN | `validate-items.ts:256` compares `item.lesson_content_md5` to `_manifest.json`'s recorded md5. It never recomputes a hash from `_src` and never reads the chain. So 150/150 proves items agree with the manifest, not that the manifest agrees with the lessons. **A green gate cannot answer whether PR #12 is B-31's sync or a second variant of the same content.**  **Confirmed by measurement and superseded by N-51.** |
| N-50 | The items content gate is not invoked by CI | ENG | Engineering | OPEN | There is no `validate:items` npm script; the gate is `curriculum/items/tools/validate-items.ts` run by hand via the local `tsx` binary (`npx` hangs in this environment). Same class as N-38 and N-43: the check exists, nothing runs it, so drift is silent until someone looks. Verify in [[RECON-BR-007-content-authority-pr-12-v1.0]] Step 1.
| N-51 | The items md5 gate is circular: `validate-items.ts:256` compares the JSONL to `_manifest.json`, which is itself a frozen production snapshot | ENG | Engineering | OPEN | Measured: **10/10 lessons differ** between manifest and `_src`+JSONL; chain final differs from both. A PASS therefore proves only that the derived file agrees with the stale file. The load-bearing gate is the chain itself — `0080-0087` assert `md5(learner_content)` at insert, `0098` asserts it for S09/S10 — and it passes (run `40980375753`). Fix in [[BUILD-CONTENT-008-chain-is-truth-v1.0]]: promote the chain gate globally, give the manifest provenance, and make the validator check `_src` against the chain loader. |
| N-52 | `_src` versus the chain loader md5 has never been measured | ENG | Engineering | OPEN | It is known that `_src`+JSONL agree with each other and disagree with the manifest, and that chain-final = chain-loader. It is **not** known whether `_src` equals the chain loader. If it does not, four versions of the same lesson text exist. [[BUILD-CONTENT-008-chain-is-truth-v1.0]] Step 0c measures this before any gate is changed.  **Measured 30 Oct:** differs on `main` (production snapshot), **same on platform PR #12** (loader md5). So `#12` closes the T1 gap; S09/S10 still need regeneration to chain-final. |
| N-53 | Nothing asserts item binding over the whole lesson set, only per-loader and for S09/S10 | ENG | Engineering | OPEN | A later migration editing a lesson body without updating its items would pass unnoticed. `0099_global_item_binding.sql` closes this.  **30 Oct, closed:** `0099_global_item_binding.sql` merged `8f16ce8` (PR #16, platform `main`). Fresh chain 97 migrations; NOTICE `item binding OK: 25 lessons, all approved items bound and quoted`; counters `bad_items=0`, `empty_lessons=0`, `total_lessons=25`. No carve-out. |
| N-54 | Three approved Tier 2 items cite a `source_quote` that is not a literal substring of their lesson | ENG + VAULT | Strategy | OPEN | `WS-T2-S01` `b1552ab3` and `d0ca117e` quote field names (`approval_required_authority: # for each: threshold, approver, approval_sla`), `WS-T2-S06` `fb0fbe68` quotes a table fragment (`MAP 4 | Risks are prioritised …`). md5 is correct; `position(source_quote in learner_content) = 0` for all three. **Either the citations are wrong or the lessons do not teach the content** — the second is a curriculum gap and Strategy's call. Found because the global assertion was written before it was added; v1.0's Rule 4 stopped the migration. Triage in [[BUILD-CONTENT-008-chain-is-truth-v1.0]] Step 3. |
| N-55 | The local migration chain needs `supabase/ci/auth-stub.sql` applied first — the image has `auth.uid()` and `auth.email()` but not `auth.jwt()` | ENG | Engineering | OPEN | With the stub, `init-test-db.ts` applies all 96 migrations including `0098` cleanly. Undocumented, so every person rebuilding locally rediscovers it. api CI evidently supplies it; the local path does not. |
| N-56 | Platform PR #12 changed its own validator while landing 56 files of content | ENG | Engineering | OPEN | `curriculum/items/tools/validate-items.ts` is part of the diff (`2 +-`). A content PR that edits the gate judging it is worth a one-line read before it becomes habit — the change could be a limit adjustment, a scope restriction, or a fix; the diff is two lines and nobody has read it. Note the run reported `lesson-referencing stems: 3 (limit 3)` — exactly at the limit.  **Read 30 Oct — resolved, additive:** `EXPECTED_BATCH_IDS` gained `t2-w1-20261014`. No numeric limit touched; the default scan is still `tier1/*.jsonl`, so the 225 T2 items remain unvalidated (N-57 stands). Benign in itself — but it widened the gate's allowed-batch set in the same commit that added the inputs, without widening the scan. |
| N-57 | The items validator covers Tier 1 only: 150 items in 10 files. Tier 2 — 15 files, 225 items — is now merged and never validated | ENG | Engineering | OPEN | Platform PR #12 added all 15 `curriculum/items/tier2/*.jsonl` and their `_src` as **new** files. The validator exit `0` covers none of them, so "green" is narrower than it reads. **Two of the three ungrounded items found by the chain assertion are Tier 2** (`WS-T2-S01` x2, `WS-T2-S06` x1) — the exact surface with no gate. |
| N-58 | Tier 2 item text lives in a **loader**, not only in the JSONL — so a `source_quote` fix must land in both | ENG | Engineering | OPEN | Editing the JSONL alone changes nothing any environment will run, and leaving them out of step makes the validator and the chain disagree about the same item. **File corrected 30 Oct:** the three ungrounded items load from `0092_t2_items_load_s01_s06.sql`; `0096` loads S10–S12. Lesson text in `0089` (S01) / `0090` (S06). |
| N-59 | `WS-T2-S01` (`b1552ab3`, `d0ca117e`) and `WS-T2-S06` (`fb0fbe68`) are the only ungrounded items — 3 of 375 by the exact substring test | ENG + VAULT | Strategy | OPEN | Confirmed by the exact `position(source_quote in learner_content) = 0` test across all approved items. Each needs a read of the passage that supports its correct answer: **misquoted** → replace the quote; **not taught** → curriculum gap, Strategy's call. A bag-of-words sweep was attempted and discarded — it scored 1.0 for all 375 including these three.  **30 Oct, diagnosed: all three are whitespace, not a curriculum gap.** `b1552ab3` and `d0ca117e` (S01) quote the aligned outline with 1 space where the lesson has 3 and 13; `fb0fbe68` (S06) joins two wrapped table rows where the lesson has a newline. The concept is taught in both lessons. Fix the quotes; **no Strategy escalation**  **30 Oct, fixed and chain-verified:** commit `8286853`, lengths 76 / 91 / 66, identical in `0092` and both JSONL files. Chain rebuilt from zero — **96 migrations, `bad = 0`** (was 3). Source lines `0089:119-120`, `0090:733-734`.  **30 Oct, blocker found:** the fix lives on local `fix/t2-ungrounded-quotes` (`8286853`) and was never pushed. Platform PR #14 (S09/S10 regeneration) is also still open, so `origin/main` is `5beabcd` and contains neither. `0099` correctly refused to build against a chain that still holds the collapsed quotes. Order: push and merge the quote fix, merge #14, then `0099`.  **30 Oct, unblocked:** PR #15 opened (quote fix, edits unreleased `0092`); PR #14 is `CLEAN`; both await merge.  **30 Oct, closed:** fixed on `main` — PR #15 merged `80c69e5`; S09/S10 regeneration merged `1c96ab5`; fresh chain 96 migrations, exact binding test `bad = 0`. |
| N-60 | `validate-items.ts:91` normalises whitespace in its **comparator**, so it cannot detect a `source_quote` that differs from its lesson only in spacing | ENG | Engineering | OPEN | `s.replace(/\s+/g, ' ').trim()` is applied to both sides, which is exactly why the JSONL gate is green on all three raw mismatches — the whitespace they fail on is the whitespace `norm()` deletes. **Not a generator defect:** the lesson→JSONL extractor does not exist (`ba41804` added `_src` and the JSONL by hand) and both loader compilers copy `source_quote` verbatim. Fix is two-tier, not exact-only: keep `norm()` for tolerance, add an exact contiguous check whose failures are **reported** and do not fail the build until the count reaches zero. Packet v1.5 Step 5. |
| N-61 | `scripts/e10/gen_t2_items_loader.py` reads the `academy-platform-items` worktree, not the main checkout | ENG | Engineering | OPEN | `ITEMS_DIR = "academy-platform-items/curriculum/items/tier2"`. Regenerating a Tier 2 loader therefore depends on a **worktree** whose state is not the repository's state, and which was recorded as sitting on a merged branch. Patching `0092` and the main-checkout JSONL directly avoids it; regenerating from the worktree does not. |
| N-62 | An unreleased **edit** to a migration and an **addition** of one are gated differently, and the vault's check conflated them | ENG | Engineering | OPEN | `grep -c "^supabase/migrations/"` counts both. It correctly cleared platform PR #12 (authoring only) and then wrongly blocked the `0092` quote fix — which `BUILD-CONTENT-008` Step 4a itself prescribed, because the loader is the authority and a JSONL-only change leaves the chain holding the old quotes. The real gate is whether the touched file is **already applied in production** (B-27: ledger `0061`; `0092` is above it). Use `git diff --name-status` and read `A` vs `M`. |

# 7. Open decisions

| # | Decision | Owner | Blocking |
|---|---|---|---|
| 1 | TNSDC procurement route and pilot terms | AG with TNSDC | H-02 |
| 2 | Whether a government body requires a GSTIN from a vendor | AG with TNSDC | H-02, H-04 |
| 3 | Whether the 90% gate stays after the first 20 learners' stall data | STRAT with AG | D-08 tuning |
| 4 | Tier 2 S14/S15 content approach. DECIDED 13 Oct 2026 (AG): S14 is a self-paced capstone-scoping lesson; S15 is a defence-protocol lesson through the existing viva request flow | STRAT with AG | E-06 |
| 5 | Whether Engineering can write to this tracker directly through the Vault Agent (function-local folder) or reports to STRAT | AG | Update speed |
| 6 | Did the independent construction audit of the 150 Tier 1 items complete before the items went live, and what review do the 225 Tier 2 items carry? | AG | D-06, D-04 |
| 7 | Rubric model: the capstone gate needs exactly one rubric per tenant while migration 0088 seeds a second; choose per-tenant or per-programme before 0088 can be applied — Direction 14 Oct (ENG): UNIQUE (tenant_id, title); see C-12. | ENG with STRAT | B-26 |
| 8 | Institution model: organisations inside one tenant (D1 reconfirmed). Review April 2027 or on a written buyer requirement for separate tenant or hosting. DECIDED 14 Oct 2026 (AG) | AG with ENG | C-02 to C-06 |
| 9 | Founder ruling 14 Oct 2026 (AG): the organisation model goes live for the 15 Oct date. Masterpod advised after 15 Oct. The ruling stands. Scope: api and frontend only, no production migration, no deploy until the release checklist passes. | AG | C-02 to C-06 |
| 10 | Founder ruling 14 Oct 2026 (AG): (a) demo moved to Fri 16 Oct 2026 11:00 IST; (b) D14 daylight-only rule waived for release REL1 (no migration; restore point and rollback trigger still apply); (c) potential pilot: Alpha Arts and Science College, unconfirmed, no org created; (d) QA robot password rotated 14 Oct (AG). (e) Supabase custom SMTP via Resend confirmed on; free tiers accepted for the 25-learner pilot; password recovery verified by AG. | AG | REL1, H2 |
| 11 | Hosted e2e gate is differential (baseline: passed 8, test 6 failed with "Question 0 of 10" and "Pass mark 90%", test 9 skipped) until B-45 is fixed. DECIDED 14 Oct (ENG). | ENG | B-45 |
| 12 | Faculty stubs replaced by honest panels; the real faculty queue and assessor-assignment UI are post-demo. DECIDED 15 Oct (ENG, with AG). | ENG with AG |  |
| 13 | Release freeze Thu 15 Oct 21:00 IST; no further release unless the AG visual check finds a demo-blocking defect. DECIDED 15 Oct (AG). | AG |  |
| 14 | The new queue, Students and Lessons-funnel work ships after the demo unless F7v2 passes and AG writes GO before 17:00 IST on 15 Oct. DECIDED 15 Oct (ENG, with AG). | ENG with AG | F7v2 |
| 15 | Founder ruling 15 Oct 2026 (AG): the catalogue dashboard, programme page and Start here (with the four career streams) ship before the demo; AG approved the wording; Strategy validation is open (L-04). DECIDED (AG). | AG | L-04 |
| 16 | Founder ruling 15-16 Oct 2026 (AG): the 21:00 freeze and the daylight rule waived for the frontend-only releases REL5 and REL6. DECIDED (AG). | AG |  |
| 17 | The F7 release (assessor queue, Students columns, Lessons funnel, faculty role guard) and the api candidate 36e248e stay HELD until after the demo (REL3b / REL4). DECIDED 16 Oct (ENG with AG). | ENG with AG |  |

# 8. Risk register

| # | Risk | Likelihood and impact (assessment) | Mitigation | Task |
|---|---|---|---|---|
| R1 | Live database on Free/Nano with no backups | Impact high | Dump before every migration, stored off-repo | F-09, A-01 |
| R2 | Resend 100/day cap blocks a cohort | High if a cohort signs up in a day | 80/day cap; Brevo fallback | A-02, A-14 |
| R3 | Free-plan DB limits under cohort load unknown | Medium | L1 publishes max safe cohort | F-02 |
| R4 | `env.ts` merge conflict across A1, D2, A7 | Medium, low impact | Keep both lines; merge check first | B-10 |
| R5 | CI token expiry breaks the deploy gate | Medium | Track expiry; replace | A-03 |
| R6 | AG is the single SME for about 250+ items | Medium schedule risk | Review sheets per lesson; Tier 1 first | A-15 |
| R7 | Mastery on a small pool becomes memorisation | Medium | Pool at least 15, shuffle, cooldown | D-07 |
| R8 | Sent concept note says 95%, Mumbai/model wording | Medium credibility | Correction note | H-09 |
| R9 | Government vendor may require GSTIN | Hypothesis | Ask TNSDC early | Open decision 2 |
| R10 | B2C copy implies mastery-verified certificates | Medium | D19 sweep | B-07 |
| R11 | Bedrock cost without a cap | Medium | Caps, logging, AWS Budgets | F-10, A-13 |
| R12 | Tutor quality untested at load (15 turns ever) | Medium | Golden set, load test | E-02, E-04 |
| R13 | Tier 2 S14/S15 sources are void Tier 3 files | Medium | Re-author. Closed 13 Oct: S14 and S15 rebuilt (E-06 DONE) | E-06 |
| R14 | Production runs code from unmerged branches; a deploy from main would regress the certificate, capstone and verify fixes | High if anyone deploys from main before the PRs merge | Merge api #7 and frontend #10 after the demo; no api or frontend deploy from main until then | B-25 |
| R15 | A dispatch of platform-deploy applies every migration missing from the production ledger, including 0088 (a second rubric breaks capstone submit) | High impact; likelihood unknown until the ledger is read | No dispatch before the 15 Oct demo; read the ledger; add a rubric-count pre-flight. Mitigated 13 Oct: workflow disabled manually (id 362226081); ledger ends at 0061 | B-26, B-27 |
| R16 | The certificate PDF is cached at viva time; a learner with no first and last name on the profile gets a nameless certificate | High for any learner who signs up and does not set a name; impact Medium | Set the name before the viva; verify real signup capture; stop caching a nameless artifact | B-28 |

# 9. Evidence index

| Item | Commit / reference |
|---|---|
| Curriculum source map | vault 889c079 |
| Tracker and hand-off | vault, `02_Functions/03_Engineering-and-Technology/` |
| A1 coupon | api a03af11; fe a9707af |
| D2 health stamp | api a39b563 |
| A2 / A2b | tutor f3c5334, 3a472ff |
| H1 tutor scope | tutor e1f86da |
| A7 / A7b / A7c | platform 018ab60 (0055), e587d4e |
| A6 | platform PR #1 |
| CI fix | api PR #1 (`fix/ci-org-ref`) |
| B-12 | 12 Oct 2026: api #6 merged d29eec5, api v11. Hosted probe as the QA student: GET /v1/assessments/formative -> 404 NOT_FOUND; GET /v1/assessments/not-a-uuid/items -> 400 INVALID_LESSON_ID. e2e:hosted 10/10 with EXPECT_API_SHA=d29eec5405e9b1e23fdb59f62b6ed339fce584f8. |
| D-07 and D-13 (deployed, NOT done) | 12 Oct 2026: api v11 d29eec5; frontend v14 (built from 1f73ae0). Hosted: POST /start on the preview lesson -> 409 ASSESSMENT_NOT_AVAILABLE (0 items); stub-rendered cooldown, daily-cap and pass_gate 95% screens passed 15/15 on v14. Rollback targets: api v9 image deployment-01M4PANSZSMWGX0S6HNZ4FP6H9; frontend v13 image deployment-01M4PBZQ42Q6PGMNCJNH7N5XF4; tutor v12 12cb74f. Real 429 not yet exercised: D-14. |
| Hosted E2E 13 Oct 2026 | Production api v15, frontend v18; demo learner in the programme tenant: 25 lessons completed through the assessment API (completion_source=server); no certificate after lessons alone; capstone submitted; viva requested; assessor assigned (SQL); learner blocked from recording a viva (403); assessor viva pass issued the certificate; PDF downloaded with verify ID, programme title and holder name; public verify API valid and an unknown code gives 404; public verify page renders signed-out on desktop and phone (Playwright, 0 fail) and in AG's browser. Verify code 5042213BF63E. Reports are on AG's Mac only. |
| Releases 13 Oct 2026 | api v15 image deployment-01M4V0DRRYJ6XZP21SM5ER1CV7; frontend v18 image deployment-01M4V2M1EDBTDAN28X3NAQXQT8; rollback frontend v17 image deployment-01M4V1RZJP4SMC98YDVBGVPQF2 and api v14. Deploy method fly deploy --local-only, with stdin redirected (`</dev/null`) on fly calls. |
| Branch heads 13 Oct 2026 | api fix/certificate-name-and-title 3221a12 (ac8a0e9, e9d8c7d, 5e81956, 1ebdb1f, 3221a12); frontend fix/certificate-name-and-title 531a645 (f838ffd, 806db59, 943ba59, 531a645); platform main 1d10c56 (CI run 38435404732, success); items feat/items-tier1-reconcile 3ac1053. Draft PRs: api #7, frontend #10, platform #12. |
| P-ENG04-R1 digest | 13 Oct 2026: desktop document width 1712 vs 1440 viewport (B-32); S01/S04 tables render on both viewports, Tier 1 has 0 code fences, Tier 2 code blocks unchecked (E-11); 12 S01/S04 lesson loads all 200 (B-24); 12 console 422s PATCH /v1/progress on completed lessons (B-33). Reports on AG's Mac only. |
| P-ENG05-G0 and P-ENG05-M1 digests | 14 Oct 2026: local evidence dirs on AG's Mac (names only, no contents). |
| P-ENG05-C1 plan; B1, B2, B3 digests | feat/org-roster-foundation heads a8f171d, dfe3f8a, 173b467 |
| Production restore point 14 Oct 2026 | 17:10 IST: file name prod-20261014-1710.dump, 5,535,978 bytes, sha256 prefix 8b0216f89735; TOC lists the seven public tables plus auth.users; NOT test-restored; the file lives on AG's Mac, not in any repo or the vault. |
| P-ENG05-B5, B5b, B5c and F2 digests | 14 Oct 2026: local evidence dirs on AG's Mac (names only). |
| P-ENG05-REL0 digest | 14 Oct 2026: api image 371 MB, frontend image 1.07 GB; local build and run checks (names only). |
| P-ENG05-REL1, DIAG1, REL1b, DNS1, DNS2 digests | 14 Oct 2026: names only (REL1 api rolled back, failure pre-existing; REL1b api v18, frontend v19; DNS1 frontend v20, www.learn cert and redirect). |
| Rollback targets 14 Oct 2026 | api image deployment-01M4V0DRRYJ6XZP21SM5ER1CV7 (also the pre-org image); frontend v19 image deployment-01M4XCM0E8SEJVF9478XW7ZDHR; pre-org frontend image deployment-01M4V2M1EDBTDAN28X3NAQXQT8. |
| P-ENG05-DIAG1, H2, F4, H2B1, AUD1, B6, F5, F6, REL2 digests | 15 Oct 2026: names only (H2: org flow proven by AG screenshots). |
| Releases 15 Oct 2026 | api v19 3b4c93b image deployment-01M4Y7RG3ZYR6AB2WZV24C9RNE; frontend v22 bc3f5eb image deployment-01M4Y83HPRZPPV56AKSYB16ZRM. |
| Rollback targets 15 Oct 2026 | api v18 image deployment-01M4XCBGYY0V2E9JN7H87HVDB6; frontend v21 image deployment-01M4XJPZFRE2AYVYYZZ3WYFWR5. |
| P-ENG05-B7, B7b, F7, F7v, REL3 and P-ENG06-HS0 digests | 15 Oct 2026: names only (REL3 api candidate image deployment-01M4Z96EJXMDWKW57DEYVZ6RXK at 36e248e and frontend candidate image deployment-01M4Z9PKHYHP9F64C5445S8QA7 at 9aa6784, both rolled back). |
| Current production images 15 Oct 2026 (v1.13) | api v21 image deployment-01M4Y7RG3ZYR6AB2WZV24C9RNE (3b4c93b); frontend v24 image deployment-01M4Y83HPRZPPV56AKSYB16ZRM (bc3f5eb). |
| Rollback targets 15 Oct 2026 (v1.13) | api image deployment-01M4XCBGYY0V2E9JN7H87HVDB6 (v18); frontend image deployment-01M4XJPZFRE2AYVYYZZ3WYFWR5 (v21). |
| P-ENG05-F7v, F7v2, REL3, REL3b, P-ENG06-HS0, HS0b, P-ENG07-UI0, UI1, UI1v, REL5, REL6 digests | 16 Oct 2026: names only (REL3 api candidate image deployment-01M4Z96EJXMDWKW57DEYVZ6RXK at 36e248e and frontend candidate image deployment-01M4Z9PKHYHP9F64C5445S8QA7 at 9aa6784, rolled back; REL3b printed HELD: no GO). |
| Releases 16 Oct 2026 | frontend v26 image deployment-01M50KW3GR5Z6XF5X8TBR1S9YQ (7421c03); frontend v25 image deployment-01M50HD6588MVSTTVDFP7MM3PT (4847314); api unchanged 3b4c93b image deployment-01M4Y7RG3ZYR6AB2WZV24C9RNE. |
| Rollback chain 16 Oct 2026 | frontend deployment-01M50HD6588MVSTTVDFP7MM3PT, then deployment-01M4Y83HPRZPPV56AKSYB16ZRM, then deployment-01M4XJPZFRE2AYVYYZZ3WYFWR5. |

# 10. Change log

| Date | Change |
|---|---|
| 2026-10-30 | v1.46: Vertical↔function join built. 36 vertical documents gain programme-link banners; `Vertical-Core-Docs-Linkage-Registry` v1.0 authored; AGENTS.md reference-only rule given a scoped exception. N-82 (frontmatter debt) and N-83 (linkage) added. |
| 2026-10-30 | v1.45: Execution packets written: `BUILD-AWS-010` (nine steps, infra) and `BUILD-FE-011` (seven steps, frontend); N-79, N-80 and N-81 added. Index v1.12. |
| 2026-10-30 | v1.44: Three inputs resolved — DNS at Wix (Route53 out of the architecture), region `ap-south-1` Mumbai, Dockerfiles to be verified in A1. Official palette measured for WCAG: Topaz 500 fails even the 3:1 UI threshold on light ground and is a fill-only colour. N-63 and N-64 updated; N-77 (palette application) and N-78 (design system missing the brand primary) added. |
| 2026-10-30 | v1.43: Added §N Delivery programme — the AWS migration (N-63…N-68), the AI Governance experience work (N-69…N-73), deferred features (N-74, N-75) and the ledger gate (N-76). Sequenced in [[Academy-Delivery-Roadmap-2026-Q4-v1.0]]; hosting design in [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]; experience plan in [[AI-Governance-Experience-v1.0]]. |
| 2026-10-30 | v1.42: `0099` merged `8f16ce8` (PR #16). Chain 97 migrations; item binding asserted over all 25 lessons with zero exceptions; `bad_items=0`, `empty_lessons=0`. N-53 closed. N-43 widened to the platform rebuild. **BUILD-CONTENT-008 complete.** |
| 2026-10-30 | v1.41: Step 4d — PR #15 (`80c69e5`) and PR #14 (`1c96ab5`) merged; both fixes on `main`; fresh chain `bad = 0`. B-31 resolved, N-59 closed. `0099` unblocked; the JSONL validator repair (packet Step 5, N-60) still owed. |
| 2026-10-30 | v1.40: the landing-order check was wrong — it counted an edit to an unreleased migration as an addition, blocking the change the packet prescribed. N-62. Packet v1.6 adds Step 4d with the precise gate and the `UNSTABLE`-vs-pending distinction. PR #15 and #14 both ready to merge. |
| 2026-10-30 | v1.39: Step 4c-0 halted correctly — quote fix unpushed and platform PR #14 unmerged, so origin/main lacks both. N-59 note. Relay gap recorded: 4b committed but did not instruct a push. |
| 2026-10-30 | v1.38: `BUILD-CONTENT-008` Step 4b — commit `8286853`, chain rebuilt 96 migrations, **exact binding test `bad = 0`** (was 3), loader and JSONL identical. N-59 chain-verified. `0099` unblocked. |
| 2026-10-30 | v1.37: `BUILD-CONTENT-008` Step 4a — three quotes patched in `0092` + JSONL, verified identical. N-59 updated. Chain verification (4b) and `0099` (4c) still owed. |
| 2026-10-30 | v1.36: `BUILD-CONTENT-008` Step 3b — no extractor exists; the normalisation is read-side (`validate-items.ts:91`). N-60 rewritten as a lossy comparator, N-61 (loader generator reads a worktree). Packet v1.5: patch the three strings, Step 5 becomes two-tier, 4b-bis checks JSONL/loader agreement. |
| 2026-10-30 | v1.35: the three ungrounded items diagnosed as **whitespace normalisation, not a curriculum gap** — no Strategy escalation. N-60 new (the extractor is lossy); N-58 file corrected to `0092`; N-59 resolved. Packet v1.4: `0099` is now a hard assertion with zero exceptions. |
| 2026-10-30 | v1.34: `BUILD-CONTENT-008` Step 3 sweep **failed as an instrument** (1.0 for all 375, including three known-bad) — recorded as a harness failure, not a finding. The exact test had already answered: 3 of 375. N-58 (T2 text lives in loaders 0096/0097, JSONL is derived), N-59 (the three). Step 3 reverts to reading. |
| 2026-10-30 | v1.33: `BUILD-CONTENT-008` Step 2 — S09/S10 regenerated to chain-final, manifest provenance added (platform PR #14 open). N-56 read and resolved: batch-id addition only, scan still Tier 1. |
| 2026-10-30 | v1.32: `BUILD-CONTENT-008` Step 1 — platform PR #12 merged `5beabcd`, 0 migrations, T1 `_src` at loader parity. N-56 (PR edited its own validator) and N-57 (validator covers T1 only; 225 T2 items merged unvalidated). |
| 2026-10-30 | v1.31: `BUILD-CONTENT-008` Step 0 run → decision 2. v1.0 table was cross-checkout and is corrected; platform PR #12 is the T1 reconciliation at loader level. N-54 (3 ungrounded T2 items) and N-55 (auth-stub) added; B-31 and N-52 corrected. Packet v1.1. |
| 2026-10-30 | v1.30: platform #13 merged `00:43:17Z`. md5 measurement inverts B-31 — the validator is circular (N-51), `_src` vs chain unmeasured (N-52), no global binding assertion (N-53). B-31 rewritten around the measured direction. Added [[BUILD-CONTENT-008-chain-is-truth-v1.0]]. N-48 resolved, N-49 superseded. |
| 2026-10-30 | v1.29: items validator run 150/150 clean against B-31's prediction of failure. B-31 note (did not reproduce, two caveats). N-48 ambiguous ref / #13 contradiction, N-49 manifest-only gate, N-50 gate not in CI. Added [[RECON-BR-007-content-authority-pr-12-v1.0]]. |
| 2026-10-30 | v1.28: `BUILD-CI-006` Steps 1-2 run — chain green for the first time (`0098` resolved by business key; 38/38 suites). api main `2436e93` carries production (parity at ref level). N-45 sequence inversion, N-46 seed collision, N-47 queued production wording change; B-25 to IN PROGRESS with an explicit closure condition. |
| 2026-10-30 | v1.27: `BUILD-CI-005` Steps 1A/2 run. `0083` defer proven (0086 applied for the first time). Chain then failed at `0098` — same class, new instance. Added [[BUILD-CI-006-migration-chain-reproducible-v1.0]]; N-41…N-44; N-40 marked executed. Fix site 1A again (`0098` is on platform tip `1d10c56`, 13 Oct, after the last deploy). |
| 2026-10-30 | v1.26: `BUILD-CI-005` Step 1A halted on a genuine conflict. 0083/0086 mutually exclusive (N-40); v1.1 had the presumption inverted; packet v1.2 makes 0083 defer to 0086. N-39 corrected accordingly. Nothing written to any repository. |
| 2026-10-30 | v1.25: `BUILD-CI-005` Step 0 run — fix site 1A, `0083` never deployed. Root cause `0058:765` vs `0083:9`. New N-39: `0086` is unreachable and has never applied. Packet v1.1 carries the measured values. |
| 2026-10-30 | v1.24: `RECON-BR-004` bundle verified. api CI red since 13 Oct (N-35), non-hermetic CI (N-37), no alerting (N-38); stray PRs closed, frontend strays merged and verified harmless (N-36). Added [[BUILD-CI-005-make-api-ci-green-v1.0]]. Frontend half of B-25 merged; api half blocked. |
| 2026-10-30 | v1.23: api PR #8 blocked by a red check; three unrequested api PRs (#9-#11) appeared after Step 1. Added [[RECON-BR-004-pr-check-diagnosis-v1.0]] and N-35, N-36. Frontend #11 merged, ancestors to be confirmed. No api merge executed. |
| 2026-10-30 | v1.22: `BUILD-BR-003` Step 4 verified — six content items surfaced, nothing merged. platform #12 MERGEABLE/CLEAN (not B-31), #9 UNKNOWN then CLEAN on re-run. N-27, N-31, N-32 and B-31 notes. |
| 2026-10-30 | v1.21: `BUILD-BR-003` Step 3 verified — frontend reconcile branch `df1237a`, true merge of `a9aa8aa` + `7421c03`, 31 commits, 0 conflicts, `cert_fix_retained=yes`, tsc rc=0, PR #11 open and unmerged. B-25, N-20, C-05, C-06, C-21, C-22, B-13 notes. |
| 2026-10-30 | v1.20: `BUILD-BR-003` Step 2 verified — api reconcile branch `14f69ba`, 26 commits, 0 conflicts, 325/325 tests, PR #8 open and unmerged. B-25, N-19, N-33, C-21, C-22 notes. Note for B-44: the suite now reports 325 tests where the row records 285 serial. |
| 2026-10-30 | v1.19: `BUILD-BR-003` Step 1 verified — five at-risk branches pushed fast-forward, absence 2 clean in all five repositories. N-22 closed as a preservation step; N-23 and B-05 notes. No merge executed. |
| 2026-10-30 | v1.18: `BUILD-BR-003` Step 0 preflight verified — all five gates pass, both targets match the predicted values, both dry merges clean. B-25 and I-04 notes. No merge executed. |
| 2026-10-30 | v1.17: `RECON-BR-002` verified and recorded in [[Recon-BR-002-Results-2026-10-30-v1.0]]. Six new rows, N-29 to N-34; B-25 now carries the measured topology; C-21/C-22 noted as landable by the parity merge; L-01/L-02 flagged against merging `programme-catalogue`. No row moved to DONE. |
| 2026-10-30 | v1.16: `AUDIT-BR-001` branch reconciliation across all five repositories verified and recorded in [[Branch-Reconciliation-Results-2026-10-30-v1.0]]. Ten new rows, N-19 to N-28 (three pilot gates); B-25 quantified and raised to OPEN; notes on B-15, C-21 and C-22. Tutor and infra clean on both absence checks. No row moved to DONE. |
| 2026-10-30 | v1.15: five repository audit bundles verified and recorded in [[Audit-Results-2026-10-30-Academy-Repos-v1.0]]. New section M (N-01 to N-18, nothing folded into the section 11 counts yet). Notes on B-03, B-19, B-27, B-35, B-38, B-51, C-01, F-02 and I-04. No row moved to DONE: the api audit ran at v11 against a v19 production, so its findings are static evidence at a commit, not production proof. |
| 2026-10-16 | v1.14: added section L (programme catalogue and Start here, L-01 to L-06) and B-66 to B-68; B-45 -> DONE (test 6 repaired, gate 9/0/1), B-52, B-64 and K-01 notes; open decisions 15 to 17; evidence rows for the P-ENG05-F7v/F7v2/REL3/REL3b/P-ENG06-HS0/HS0b/P-ENG07-UI0-UI1-UI1v/REL5/REL6 digests, the 16 Oct releases and the rollback chain. Counts recomputed. |
| 2026-10-15 | v1.13: added B-59 to B-65 (production findings) and new section K, the hackathon module (K-01 to K-08, M2); B-45 and B-55 notes; evidence rows for the P-ENG05-B7/B7b/F7/F7v/REL3 and P-ENG06-HS0 digests, the current production images and rollback targets; open decision 14 (post-demo ship rule). Counts recomputed. |
| 2026-10-15 | v1.12 re-baseline: Institutional core C-02, C-03, C-05, C-06 -> DONE (org flow proven on production) and C-04 note; M1 milestone state rewritten; PILOT-GATE phase introduced (section 12, 13 rows, 0 DONE); new C-23 close-out row; notes on F-08, B-05b, B-15, F-06, G-01, D-01 to D-03. Counts recomputed. |
| 2026-10-15 | v1.11: added B-47 to B-58 and C-21, C-22 (org console and admin hardening findings); B-40 -> DONE (sponsored learner reaches a lesson through the real route, proven on production); B-28 note; open decisions 12 and 13; evidence rows for the P-ENG05-DIAG1 / H2 / F4 / H2B1 / AUD1 / B6 / F5 / F6 / REL2 digests, the 15 Oct releases and rollback targets. Counts recomputed. |
| 2026-10-14 | v1.10: C-02 to C-06 -> REVIEW and B-41 -> DONE (deployed to production 14 Oct); B-40 production-proven note; added B-45 and B-46; open decision 11 (differential hosted e2e gate); evidence rows for the P-ENG05-REL1/DIAG1/REL1b/DNS1/DNS2 digests and rollback targets. Counts recomputed. |
| 2026-10-14 | v1.9: B-43 -> DONE (F3 premise not reproduced); open decision 10 (demo moved to 16 Oct; REL1 daylight-rule waiver; pilot; QA robot password rotated; SMTP via Resend); H-11 note; P-ENG05-REL0 evidence row. Counts recomputed. |
| 2026-10-14 | v1.8: C-02 to C-06 and B-41 -> LOCAL; B-40 note (production grant present; local-database drift); added B-43 and B-44; evidence rows for the production restore point and the P-ENG05-B5/B5b/B5c/F2 digests. Counts recomputed. |
| 2026-10-14 | v1.7: added B-39 to B-42 (Engineering) and C-16 to C-20 (Engineering, NOT STARTED); open decision 9 (founder ruling, organisation model live for the 15 Oct date); B-34 and D-06 notes; evidence row for the P-ENG05-C1 plan and the B1/B2/B3 digests. Direction separator fixed in open decision 7. Counts recomputed. |
| 2026-10-14 | v1.6: academy-institutional-model-v1.md added (Model A). Added B-34 to B-38, C-12 to C-15, open decision 8; decision 7 direction recorded. Counts recomputed. |
| 2026-10-14 | v1.5: demo runbook added (academy-tnsdc-demo-runbook.md); H-11 -> IN PROGRESS, D-16 -> REVIEW, E-11 -> IN PROGRESS; B-28 R1 findings; B-24 not reproduced; R16 likelihood raised; added B-32, B-33; counts recomputed. |
| 2026-10-13 | B-27 and R15 updated: migration ledger ends at 0061; platform-deploy workflow disabled manually; ENG-CTOPOD-04 recap committed. |
| 2026-10-13 | v1.4: evidence sweep from the 13 Oct hosted E2E. DONE: D-09, D-10, D-12, E-06, J-02, E-09, E-10. IN PROGRESS: D-14. Added B-22 to B-31, D-16, E-11, H-11, R14 to R16, open decisions 6 and 7, three evidence rows. Defects found and fixed on production this window: capstone gate read lessons.tenant_id (column does not exist); assessor could not read the certificate at viva time (RLS); bucket prefix doubled when re-signing a stored artifact; raw storage URI returned by the enrollment route; public verify route rendered inside the app shell; signed-out API client threw before reaching the public verify endpoint. Counts recomputed. |
| 2026-10-12 | Evidence sweep 12 Oct: D-06, A-03, F-09, B-08 -> IN PROGRESS; J-11 DONE; F-11 added |
| 2026-10-11 | C2 PRs open (api #5, frontend #6); D-06 bulk accept not accepted; CI token finding |
| 2026-10-11 | F-08 evidence: rollback tags/digests recorded |
| 2026-10-11 | C-01 NOT STARTED -> LOCAL; B-04, B-05, B-05b, B-09, C-00, F-09 evidence cells (F-08 deferred: rollback table not in vault) |
| 2026-10-11 | B-01 DONE; C-00 LOCAL; B-04, B-09, F-09 evidence cells |
| 2026-10-11 | J-10, J-12 DONE; B-03/B-04 evidence cells corrected |
| 2026-10-11 | v1.2: moved to `02_Functions/03_Engineering-and-Technology/`; renamed Tracker; hand-off and amendments merged into one document; update protocol made mandatory; J-10 to J-12 updated |
| 2026-10-11 | v1.1: merged Register v1.0 with Amendment 1 and Amendment 2 rulings; AG's section A answers recorded; ENG status as of 04:40 IST; added B-05b, B-09, B-10, A-13 to A-15, F-09, F-10, H-10, J-10 |
| 2026-10-11 | v1.0: initial register |
| 2026-10-12 | C2 and C2-R2 merged and deployed (api v11 d29eec5, frontend v14); B-12 DONE; B-11 and D-13 IN PROGRESS; 11 rows added (B-13 to B-21, D-14, D-15); hosted proof: e2e 10/10, stub-render 15/15 |
| 2026-10-12 | v1.3: Domain column added to every task row (73 Engineering; 47 assigned by Strategy: Strategy 10, Legal 5, GTM 9, Finance 6, Founder 8, Vault 9); legend in section 1; counts by domain in section 11 |

# 11. Counts

(Computed from the task tables, as of the status date. Section M's 34 audit findings are excluded until the next full recount.)

| Status | Tasks |
|---|---|
| NOT STARTED | 83 |
| OPEN | 47 |
| DEFERRED | 5 |
| DECIDED | 5 |
| LOCAL | 1 |
| IN PROGRESS | 14 |
| WAITING | 3 |
| DONE | 34 |
| REVIEW | 6 |
| **Total** | **198** |

Counts by domain (computed from the task tables, as of the status date):

| Domain | Tasks | DONE | In motion (IN PROGRESS, LOCAL, REVIEW) | NOT STARTED | Other (OPEN, DECIDED, DEFERRED, WAITING) |
|---|---|---|---|---|---|
| Engineering | 144 | 26 | 16 | 61 | 41 |
| Strategy | 13 | 1 | 0 | 9 | 3 |
| Legal | 6 | 1 | 0 | 4 | 1 |
| GTM | 10 | 0 | 1 | 3 | 6 |
| Finance | 6 | 0 | 0 | 1 | 5 |
| Founder | 8 | 2 | 3 | 2 | 1 |
| Vault | 11 | 4 | 1 | 3 | 3 |
| **Total** | **198** | **34** | **21** | **83** | **60** |

# 12. Phases

PILOT-GATE = must be DONE before the first real institutional roster.

- PILOT-GATE rows (13): B-07, B-25, B-27, B-28, B-34, B-48, B-56, C-23, F-01, F-03, F-04, F-06, G-01; DONE 0 as of 15 Oct 2026.
- Every other row is POST-PILOT (scale, quality, assessor governance, invites) or M3 (section I).

- Update the PILOT-GATE count line with each batch.

