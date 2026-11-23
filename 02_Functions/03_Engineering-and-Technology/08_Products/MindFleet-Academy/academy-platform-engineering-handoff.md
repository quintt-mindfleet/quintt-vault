---
title: "MindFleet Academy Platform: Engineering Hand-off (build authority)"
type: child-document
status: living
version: v1.3
last_updated: 2026-10-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/academy-platform-engineering-handoff.md
tags: [academy-platform, handoff]
related:
  - "[[academy-platform-completion-tracker]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod

# How to read this document

Single build authority for the Academy platform. Part A is the original fast-track hand-off (v1.1). Part B (Amendment 1) and Part C (Amendment 2) override Part A where they differ; Part C overrides Part B. Task status lives only in [[academy-platform-completion-tracker]]. Every completed package updates the tracker.

# Part A: Fast-track hand-off v1.1

# 0. How to use this document (token economy)

1. This file is self-contained. Do **not** re-read Blueprint v1.0 or Addendum A unless a work-item ID here points to them.
2. Do **not** load `03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme` into project context. It is a legacy classroom archive. When content is needed, address it by vault path through OpenCode (Vault Agent) and ask for a bounded excerpt (see section 9, Content Reference Protocol).
3. Read code with targeted reads (grep, line ranges, `head`). Never paste whole files into a packet or a reply.
4. Emit one packet per work package. Report as a table by package ID (section 9.6). No narrative recaps.
5. If a decision here looks wrong, escalate to Strategy with a one-paragraph PROPOSAL. Do not silently deviate. Do not re-litigate locked decisions (section 2).

# 1. Mission

Make the live MindFleet Academy platform (learn.quintt.co.in) usable by **institutions** so that a college and TNSDC/Naan Mudhalvan can both onboard learners and staff, with completion measured by **activity and mastery**, in two releases:

- **R1 (target Fri 16–Sat 17 Oct 2026): institutional demo live in production.** TNSDC expects a working institutional flow in about a week.
- **R2 (target ~21–23 Oct): safe to onboard real learners.** No real cohort starts before the R2 gate.

TNSDC has already seen the end-to-end product demo. The concept note given to TNSDC promises: 25-lesson programme (Tier 1: 10, Tier 2: 15), about 55–75 hours, 95% mastery gate, capstone and viva, certificates, a grounded tutor with human escalation, an immutable audit log, DPDPA consent logging, admin batch progress and completion reporting, a pilot of 100–200 learners, English only, 18+ learners, college-level dashboards on the roadmap.

# 2. Locked decisions (do not relitigate)

| # | Decision |
|---|---|
| D1 | Institutions are **organisations inside the single existing tenant**. Not one tenant per institution. |
| D2 | Quintuple creates organisations (sales-led). **No self-serve org signup.** An `org_admin` of an organisation can add and revoke their own staff and students within the seat cap. |
| D3 | Roles inside an organisation: `org_admin` (manage roster, view reports), `staff` (view reports, **and can take the course**), `student` (takes the course). Everyone with `is_learner = true` receives a learning entitlement. `org_admin` defaults to `is_learner = false`. |
| D4 | Seats are consumed at claim time by learner members. Cap and dates are per organisation. Quintuple sets them. |
| D5 | Sponsored access is a **`sponsored` entitlement**, not a discounted Razorpay payment. Organisations pay by invoice outside the platform. |
| D6 | Roster-matched auto-claim: a learner who signs up (or signs in) with a **verified** email that matches an invited roster row is enrolled automatically. Exceptions use the existing admin grant-access tool. No cohort-code flow in R1/R2. |
| D7 | TNSDC is **one organisation**. Per-member `attributes` jsonb carries `college`, `district`, Naan Mudhalvan ID, `batch`. No hierarchy. |
| D8 | Org-scoped reads use `SECURITY DEFINER` SQL functions that check org membership. Do **not** rewrite existing row-level-security policies. |
| D9 | Price register (proposed canon, quoted ex-GST): B2C list 10,000 rupees (the Razorpay checkout is the single source of truth); institutional pilot 5,000; volume 3,500; floor 3,000. Coupons are capped at 50%. No Tier 3. Classroom prices are legacy. TNSDC pilot terms are not settled ("cost recovery" was signalled) and are **not** a build input. |
| D10 | Production truth: Fly.io (five apps, region `sin`), Supabase, Bedrock Mantle (ap-south-1) via LiteLLM. Cloudflare Workers, Langfuse, Trophy.so are **not in production**. Residency deviation from ADR P-001 (`bom`) is conditionally ratified for the pilot. |
| D11 | Programme taxonomy stays single (`ai_governance`, per migration 0054). Reintroducing multiple programmes is a later, designed change. Tier 3 is discontinued. |
| D12 | Schools and minors are out of scope. Learners are 18+ (declaration captured in R2). |
| D13 | Deploys with `fly deploy --local-only` (the Fly remote and Depot builders have been failing for this account; the old builder app is suspended). |
| D14 | Hard safety rule: production migrations and deploys only in daylight, only after CI is green, only with a fresh restore point (once B1 exists; before that, a manual `pg_dump` taken by AG). |

# 3. Completion model (single definition)

- **Lesson complete** = all required activities complete AND lesson-assessment mastery ≥ threshold (default 95%, configurable in R2).
- **Tier 1 complete** = all 10 Tier 1 lessons complete.
- **Tier 2 complete** = all 15 Tier 2 lessons complete AND capstone assessed. Viva per the concept note (scheduling and capacity are an R2 verification item).
- **Programme complete / certificate** = Tier 1 and Tier 2 complete.
- Reports show **activity %** and **mastery %** as separate columns.
- "Required activity" must be derived from what the platform actually records (see V-14). If the platform records only assessment results, add minimal activity tracking in R2 (package AT). Strategy will rule on any mismatch with what was told to TNSDC and colleges.

# 4. Scope

| Release | In scope |
|---|---|
| **R1** | A1, A2, A3, A4, A6, O1, O2, O3, O4, F1, F2, T1 (section 6) |
| **R2** | B1, B3, B4, E1, P1, B7, L1, M1, C1V, HARD, AT if needed (section 7) |
| **Later** | Cohort-code fallback, LiteLLM spend persistence, frontend CI and smoke tests, tutor eval tuning (RAGAS gate), erasure and data export, staging environment, migration dry-run on snapshots, Fly/GitHub org migration, classroom FDP content conversion, Tamil, SSO, white-label, multi-programme |
| **Not doing** | Tier 3, classroom attendance, schools/minors, Distributor OS (frozen), region migration, multi-tenant content authoring |

Effort (agent-assisted engineer-days, ±40%): R1 about 13.5, R2 about 10.5 to 12. With two lanes (lane 1: platform/api/tutor; lane 2: frontend/infra/QA) R1 is about 7 calendar days at AG's pace. Confidence of R1 by 17 Oct: about 45–55%. The cut line in section 10 defines what to drop to protect the date.

# 5. Day-0 verification (read-only; return one short results file per check)

Run these first, in this order. Return a table: ID, result, evidence (file:line or command), and impact on scope. Stop and report to Strategy at once if V-01, V-02 or V-15 fail. V-16 runs once the source map is committed.

| ID | Check | Why |
|---|---|---|
| V-01 | Production tutor: which model is served, and is the mock-answer fallback firing? Authenticated test turn on a test account; read the `TUTOR_RELAY` audit row (model, decision). Also record production secret **names** only for LITELLM_* (`fly secrets list`, never values). | The tutor default model is not in the LiteLLM catalogue; fallback returns a fake answer counted as success. |
| V-02 | Load-test truth. Re-read `loadtest/results` for the status-code split; read the tenant rate limiter key and window (`academy-api/src/middlewares/rateLimiter.ts`). Hypothesis: the Aug-20 test failed 89.4% (not 10.6%) because of the 100/min per-tenant limit (about 922 req/min offered, about 10.6% passed). | Real capacity has never been measured. |
| V-03 | Supabase project region, plan, backups, pause policy. **AG checks the dashboard** (CLI is unauthenticated). | Concept note claims India-region deployment. |
| V-06 | Production `supabase_migrations.schema_migrations`: confirm 0053, 0054 and 0043–0050 applied; record the highest number and the exact current `entitlements.source` allowed values. | Next migration number and entitlement extension. |
| V-09 | Production `chunks`: any rows from answer-key or rubric sources (agent_scope not `tutor`, or text markers such as "answer key", "rubric", "correct option")? One tutor probe asking for an answer key. | Assessment integrity. |
| V-13 | Curriculum compliance matrix for all 25 lessons: segments, activities, assessment items, items drawn per attempt, mastery calculation inputs. Flag lessons with no activities or fewer than 3× attempt-size items. | Completion model and 95% gate validity. |
| V-14 | How the platform records progress: lesson-level, segment-level, or activity events? Which table and columns? Is "activity complete" derivable? | Decides whether package AT is needed. |
| V-15 | Supabase Auth: is "Confirm email" enforced for password signups? Does the JWT carry a verified-email claim, or must `auth.users.email_confirmed_at` be read? | Roster claim must not be spoofable. |
| V-16 | Reconcile the map's lesson IDs and titles (vault map, S01..S10 and S01..S15) with the seeded lessons (`0041/0042` seed SQL and `seed-content/ws-t1-s01..s10`, `ws-t2-s01..s15`): same count, same order, same titles. Report any mismatch. Also confirm that ingestion into `chunks` strips embedded question banks and rubrics (several primary source files embed banks; see map, answer-key list). | The map was built from vault session maps, not the seed. Assessment integrity (V-09). |
| V-10 | (R2) Production state of capstone, viva, assessor and escalation flows, one end-to-end test path. | Concept-note promise. |
| V-11 | (R2) Which embedding path serves production queries (Nomic cloud, Ollama on Fly, other) and whether query text leaves Fly. | Processor register and privacy notice. |

# 6. R1 build briefs

Conventions: next migration number follows V-06 (expected 0055+). Migrations are additive. Never edit applied migrations. Every package ships with tests and is a separate commit.

## A1 — Coupon failure never charges full price (0.5 d) — api, frontend

- **Defect:** `academy-api/src/routes/payments.ts` (around lines 66 and 79) falls back to the gross price when the coupon quote returns no row (net ≤ 0, per `0053_coupons.sql:254-262`).
- **Change:** if a coupon code is supplied and the quote is null or net ≤ 0, return 422 `COUPON_NOT_APPLICABLE` with a reason; create **no** Razorpay order. Never fall back to gross when a code was supplied.
- **Admin validation:** coupon create/update rejects `percentage > COUPON_MAX_PERCENT` (env, default 50) and any fixed discount ≥ the price. Existing coupons are not rewritten.
- **Frontend:** `payment/$enrollmentId.tsx` and the coupon-apply control show the message; no zero-amount branch is added.
- **Tests (extend `tests/coupons.test.ts`):** 100% coupon → 422 and no order; fixed ≥ price → 422; valid 50% → order amount 500000 paise; unknown code → 422.

## A2 — Tutor fails closed (0.5 d) — tutor, api, frontend

- **Defect:** `academy-tutor/src/.../litellm.provider.ts` (around lines 76–79) returns a mock answer on connection failure and metrics count it as success.
- **Change:** unless `TUTOR_ALLOW_MOCK=true` (never set in production) throw `TutorUnavailableError`; controller returns 503 `{error:"tutor_unavailable", retryable:true}`; `relay.ts` writes the audit row with decision `error` and returns no answer; metrics increment an error counter, not success.
- **Frontend:** honest "tutor temporarily unavailable" state in the tutor panel.
- **Tests:** simulate LiteLLM down → no fabricated answer, error counter increments, audit row decision `error`.

## A3 — Model alignment (0.5 d) — tutor, infra

- Remove the hard-coded default (`bedrock/anthropic.claude-3-5-sonnet-...`). Require `LITELLM_DEFAULT_MODEL` at boot; on startup query LiteLLM `/v1/models` and exit(1) with a clear message if the model is absent. Document the catalogue (`glm-5`, `gpt-oss-20b` per `academy-infra/deploy/litellm/config.yaml`). Production value follows V-01; setting the Fly secret is an AG/infra step. Never print secrets.
- **Test:** boot with a wrong model name → process exits non-zero.

## A4 — Rate limiting re-keyed (1.0 d) — api

- **Defect:** `rateLimiter.ts` limits 100 requests/60 s **per tenant**, so a whole cohort shares about 1.7 req/s.
- **Change:** learner routes keyed by user `sub`: `LEARNER_RPM` default 300/min per user; tenant ceiling `TENANT_RPM` default 6000/min; admin routes 600/min per user; `POST /v1/tutor/relay` 10/min per user; apply limits to assessment routes too. Strict routes (auth/payment) and coupon (20/60 s) unchanged. Note: in-memory fallback is per machine (two machines) so limits are approximate unless `REDIS_URL` is set.
- **Tests:** key and window unit tests; two users do not share a budget; tenant ceiling still enforced.

## A6 — Migration gate (0.5 d) — platform

- `platform-deploy.yml` currently pushes migrations to production on every main push with no test gate. Make it depend on the CI workflow (success required) and a GitHub environment protection rule (required reviewer = AG). Keep `workflow_dispatch` for manual runs.
- **Acceptance:** a failing CI run cannot push migrations.

## O1 — Organisation schema (1.5 d) — platform (migration)

Create (additive):

```
organisations(
  id uuid pk, tenant_id uuid not null, name text not null,
  org_type text not null check (org_type in ('college','university','agency','other')),
  group_code text, sponsor_ref text, seat_cap int not null check (seat_cap >= 0),
  starts_at timestamptz, ends_at timestamptz,
  status text not null default 'active' check (status in ('active','suspended','closed')),
  is_demo boolean not null default false,
  created_by uuid, created_at timestamptz default now(), updated_at timestamptz default now())

org_members(
  id uuid pk, tenant_id uuid not null, org_id uuid not null references organisations(id),
  email_normalized text not null, full_name text,
  role text not null check (role in ('org_admin','staff','student')),
  is_learner boolean not null default true,
  external_ref text, attributes jsonb not null default '{}',
  status text not null default 'invited' check (status in ('invited','claimed','revoked')),
  user_id uuid, entitlement_id uuid, claimed_at timestamptz,
  created_at timestamptz default now(), updated_at timestamptz default now(),
  unique (org_id, email_normalized))
```

- Extend the `entitlements.source` allowed values with `'sponsored'` (read exact current definition via V-06; do not drop existing values).
- Indexes: `org_members(user_id)`, `org_members(email_normalized)`, `org_members(org_id, status)`.
- RLS: enable on both tables. Platform `is_admin()` full access. A user may select their own `org_members` row (`user_id = auth.uid()`). **No direct insert/update/delete for ordinary users**; writes happen through the API under service-role escalation, as in `PaymentRepository` activation.
- Functions (`SECURITY DEFINER`, `search_path` pinned, execute granted to `authenticated` only): `is_org_viewer(p_org uuid)` (caller is claimed `org_admin` or `staff`), `is_org_admin(p_org uuid)`, and `org_progress_report(p_org uuid)` returning, per member: `member_id, full_name, email, role, external_ref, attributes, status, claimed_at, lessons_completed (of 25), tier1_complete, tier2_complete, mean_mastery, activity_pct (NULL if not derivable, V-14), last_active_at, capstone_status, certificate_issued_at`. It raises unless `is_org_viewer(p_org)` or `is_admin()`.
- **Tests (extend `tests/rls.test.ts` pattern):** org A admin cannot read org B's members or report; student cannot call the report; revoked member loses access; migration applies on an empty database and on a production-shaped snapshot.

## O2 — Org management and roster API (1.5 d) — api

- Platform admin: `POST /v1/admin/orgs`, `PATCH /v1/admin/orgs/:id` (name, cap, dates, status, `is_demo`, group).
- Roster (platform admin **or** that org's `org_admin`): `POST /v1/orgs/:id/roster` with JSON rows and `mode=preview|commit` plus `idempotency_key`, mirroring the existing admin batch progress preview/commit pattern (`academy-api/src/routes/admin/`). Max 1000 rows per request. Columns: `email, full_name, role (student|staff|org_admin), external_ref, college, district, batch` (extras go to `attributes`). Validations: email format, normalise to lower-case trimmed, duplicates, roles. Preview writes nothing and returns a row-level report. Commit upserts `invited` rows; never downgrades `claimed` members.
- `POST /v1/orgs/:id/members/:mid/revoke` (admin or that org's `org_admin`): sets `revoked`, revokes the sponsored entitlement through the existing entitlement revoke path (`admin/students.ts`, around lines 260–498), frees the seat.
- Audit rows for org create/update, roster commit, revoke.
- **Tests:** idempotent re-submit is a no-op; preview writes nothing; org_admin cannot touch another org; invalid email rows rejected with row numbers.

## O3 — Claim flow (1.5 d) — api (+ frontend hook in F2)

- `POST /v1/orgs/claim` (authenticated, idempotent). Steps inside one transaction under service-role escalation:
  1. Require the caller's email to be verified (per V-15: check `auth.users.email_confirmed_at IS NOT NULL`, or the verified claim).
  2. Require onboarding complete (profile and consents exist, per the check in `routes/enrollments.ts`, around lines 24–59). If not, return `pending_onboarding`; the frontend retries after onboarding.
  3. Find `invited` rows for the normalised email in organisations that are `active` and within dates.
  4. For each: `SELECT ... FOR UPDATE` the organisation row; if the member `is_learner` and claimed learner count ≥ `seat_cap`, return `seat_cap_reached` for that org (no claim).
  5. Otherwise create the `ai_governance` enrolment as `active` if absent, create a `sponsored` entitlement linked to the member (replicate the activation semantics of `PaymentRepository.ts`, around lines 150–192), mark the member `claimed` with `user_id`, `entitlement_id`, `claimed_at`, and write an `ORG_SEAT_CLAIMED` audit row.
- A learner who already has a paid active enrolment keeps it; link the sponsored entitlement without a second enrolment.
- **Tests:** race on the last seat (two simultaneous claims → exactly one succeeds); unverified email never claims; pending_onboarding path; duplicate claim idempotent; seat freed by revoke can be claimed.

## O4 — Org-scoped endpoints (1.5 d) — api

- `GET /v1/orgs/me` → the caller's memberships (org, role, status).
- `GET /v1/orgs/:id/members` (viewer) with status filter and pagination.
- `GET /v1/orgs/:id/report` (viewer) → calls `org_progress_report`; `?format=csv` returns CSV with the columns above, filename including org name and date.
- Counters: seats used, seat cap, invited, claimed, revoked.
- **Tests:** viewer vs non-viewer authorisation; CSV column order and escaping; demo orgs flagged in the response.

## F1 — Org console, frontend (3.0 d) — frontend

Follow the existing design system (read the design-system notes in the frontend repo; do not invent tokens). Routes under `/org`:

- **Home:** organisation name, seats used/cap, dates, counts by status.
- **Members table:** search and status filter; for `org_admin` shows revoke action.
- **Add people:** CSV template download, file picker (parse CSV client-side to JSON), **preview step** showing row-level errors, then commit.
- **Report tab:** table of the columns from O4, CSV download.
- **Navigation:** the entry appears only for users whose `GET /v1/orgs/me` returns a viewer or admin role.
- Empty, loading, error and seat-cap-reached states.

## F2 — Platform admin and learner integration (1.0 d) — frontend

- Platform admin page `/admin/orgs`: create and edit organisation, set cap and dates, `is_demo`.
- After onboarding completes, call `POST /v1/orgs/claim`; on success show a "Sponsored by <organisation>" banner on the dashboard and skip the payment page for sponsored enrolments.
- Staff who are learners see both the course and the org console entry.

## T1 — Demo seed and end-to-end test (0.5 d) — platform, api

- Seed script creating one `is_demo` organisation with a small roster (including one staff, one org_admin, five students). Demo organisations are excluded from any cross-org reporting.
- One end-to-end test: org create → roster commit → learner claim → completion visible in the report.

**R1 gate (all must pass before declaring R1):** Day-0 results returned; A1–A4 and A6 deployed; end-to-end demo path works in production with the demo organisation; org A cannot see org B (tested); demo walkthrough recorded by AG.

# 7. R2 build briefs (short)

| Package | Work | Days | Notes |
|---|---|---|---|
| B1 | Supabase Pro; daily backups on; nightly `pg_dump` to separate storage (S3 ap-south-1); **restore drill** into a scratch project with row-count and RLS checks; record RTO/RPO in the vault | 1.0 | AG upgrades the plan; Engineering scripts and drills |
| B3 | Fly HTTP health checks on API, tutor, frontend; at least 2 machines each (already true); upgrade size only if L1 demands | 0.5 | `fly.toml` change |
| B4 | External uptime probe; alert to the founder webhook on 5xx rate, `AUDIT_FAILURE`, tutor unavailable, Razorpay webhook failure, DB errors | 1.0 | `FOUNDER_ALERT_WEBHOOK_URL` exists in `.env.example` |
| E1 | Verify Supabase Auth SMTP (Resend), sender SPF/DKIM/DMARC, paid Resend plan, raise Supabase auth email rate limit above onboarding peak | 0.5 | AG handles DNS; test with a seeded domain |
| P1 | Consent withdrawal UI; new consent purpose `org_reporting` ("your institution can see your progress") shown at claim; `org_progress_report` excludes or pseudonymises members without it; 18+ declaration recorded as a consent event; privacy notice updated | 1.5 | Appends `consent_events`; no deletes |
| B7 | Processor register (Supabase, Fly, AWS Bedrock, embeddings provider per V-11); AG accepts the AWS DPA in AWS Artifact; privacy notice lists all processors | 0.5 | Vault doc |
| L1 | Load test: dedicated test organisation, 200 concurrent learners, think time 20–60 s, mix of dashboard, lesson, progress write, assessment submit, tutor on 1 in 10 turns; 10-minute ramp, 20-minute hold; cleanup script. Pass: error < 1%, API p95 < 1.5 s, tutor p95 < 8 s | 1.5 | After A4 deployed |
| M1 | Mastery threshold configurable (env default 0.95, per-programme setting); telemetry for attempts per lesson and gate-stall rate; hard-coded value at `AssessmentService.ts:67` replaced | 0.75 | Pilot may tune after rehearsal |
| C1V | End-to-end verification of capstone, viva, assessor and certificate flows (V-10); fix findings; viva capacity plan note (200 learners × about 20 min ≈ 67 assessor-hours) | 1.0 + 1.5 buffer | Report to Strategy for scheduling decision |
| HARD | `/metrics` requires bearer token or private network; tutor accepts RS256 only (remove HS256 in `jwt.service.ts`); per-user coupon redemption limit | 0.75 | |
| AT | Minimal activity tracking **only if V-14 shows a gap** (segment or activity completion events feeding `activity_pct`) | 1.5 | Strategy approves the definition first |

**R2 gate:** B1 restore drill evidenced; B3/B4 proven by a fault test; E1 passed at 200 signups/hour; P1 and B7 live; L1 passed; M1 deployed; C1V reported; HARD done. Only then may real learners be onboarded.

# 8. Gates and evidence

Evidence goes to the vault (Vault Agent) under `03_Verticals/03_MindFleet-Academy-Platform/`: Day-0 results, restore record, load-test report, rehearsal log, R1/R2 gate statements. Strategy ratifies a gate on evidence, not on assertion.

# 9. Engineering rules

1. **Packet form:** STEP-0 read-only discovery; assert-gated writes (count assertions, abort before write); explicit-path staging; one atomic commit per package; verification. On any assertion failure stop and print the abort line. No self-editing.
2. **Repositories and accounts:** `academy-platform`, `academy-api`, `academy-frontend` are under `quintt-ai`; the tracker (section 3) records all Academy repos as consolidated there. The vault repo `quintt-vault` is under `quintt-mindfleet`. Packets that touch Academy repos switch to `quintt-ai`, act, then restore the previously active account. Verify with `git remote -v` and `gh auth status`, then `gh auth switch --user <account>` before pushing. Never force-push.
3. **Order of change for each release:** platform (migration, via the A6 gate) → api → tutor → frontend. Deploy with `fly deploy --local-only`. After any push, tell AG to re-sync the Engineering project.
4. **Migration safety:** additive only; run on an empty database and on a production-shaped snapshot in CI; manual restore point before applying to production; daylight-only (D14).
5. **Secrets:** never print values. List names only. Do not commit `.env`.
6. **Report format** (one table per message): `Package | Status (DONE/BLOCKED/ABORT) | Commit | Evidence | Deviations | Next`.
7. **Content Reference Protocol:** the vault is the source of truth for curriculum and design text. When you need content (lesson source, rubric, spec wording), ask OpenCode (Vault Agent) to read a named vault path and return a bounded excerpt (at most 80 lines, or headings only). Use `03_Verticals/03_MindFleet-Academy-Platform/curriculum-source-map-v1.0.md` (committed; Founder override of the AGENTS.md reference-only rule, 2026-10-10) to find the path for any lesson ID. The 25 lessons that run in production are `academy-platform/seed-content/ws-t1-s01..s10` and `ws-t2-s01..s15`; those are the build reference, not the legacy folder.
8. **Escalate to Strategy only for:** a logic break; a scope or price change; anything affecting what was promised to TNSDC; any claim that would be false in the concept note or deck.
9. Distributor OS and other verticals stay untouched.

10. **DIGEST rule (binding, every packet, every chat window).** The executor (Codify Agent or Vault Agent) ends every run with a block headed `DIGEST:` of at most 15 lines. It holds only: pass or fail per step, commit SHAs, counts, versions, and error lines. No file bodies, no command echo, no thinking. Packets print heads and counts, never whole files. AG pastes the DIGEST only; the full transcript is pasted only after an ABORT or a failed step. Brain reads the tracker by row ID and the vault by bounded excerpt. Reason: pasting whole transcripts burned tokens (13 Oct 2026).

# 10. Cut line (if R1 slips; drop in this order)

1. CSV export of the report (table view only).
2. Org-admin revoke UI (use the platform admin tool).
3. Platform admin orgs UI (create organisations by seed script or API call).
4. "Sponsored by" banner.
5. Staff learner entitlement polish.

Never cut: A1, A2, A4, A6, O1 RLS tests, O3 claim safety (verified email, seat lock), the cross-org isolation test.

# 11. Open inputs and assumptions

| # | Item | Default assumed |
|---|---|---|
| 1 | Exact wording told to TNSDC and colleges about "activity-based plus mastery completion" | Section 3 definition |
| 2 | Whether the concept note went out with "India-region deployment (Mumbai)" | Assume yes; Strategy drafts a correction once V-03 returns |
| 3 | What is due in a week | A demo of the institutional flow in production, not learners starting |
| 4 | Capstone and viva scheduling at pilot scale | Capstone required for Tier 2; viva capacity decided after C1V |
| 5 | GST treatment of sponsored supply | Quote ex-GST; CA to confirm |
| 6 | TNSDC procurement route and pilot terms | Not a build input |

# 12. Risks to watch

- **Spoofable claims** if email confirmation is not enforced (V-15). Never skip the verified-email check.
- **RLS regressions** from new functions; cross-org isolation test is mandatory.
- **Small item pools** making a 95% gate a memorisation exercise (V-13, M1).
- **Rate-limit state** differs per Fly machine without Redis.
- **Supabase free-tier behaviour** (no backups, inactivity pause) until B1.
- **Single-founder load:** two organisations running at once share one support queue and one tutor budget.
- **Concept note claims** that exceed reality (Mumbai region, "college-level dashboards" before they exist) must be corrected or delivered; Strategy owns the correction.

# 13. Reference file map (per the 9 Oct audit; line numbers may have moved)

| Area | Path |
|---|---|
| Payment order and coupon fallback | `academy-api/src/routes/payments.ts` (66, 79); `academy-api/src/repositories/PaymentRepository.ts` (150–192) |
| Pricing | `academy-api/src/config/pricing.ts` |
| Rate limiting | `academy-api/src/middlewares/rateLimiter.ts` (81–174); `/metrics` at `academy-api/src/app.ts` (116–120) |
| Auth, RLS, RBAC | `academy-api/src/middlewares/auth.ts`, `rls.ts`, `rbac.ts` |
| Enrolment | `academy-api/src/routes/enrollments.ts` (24–59) |
| Admin entitlement ops | `academy-api/src/routes/admin/students.ts` (260–498) |
| Admin batch preview/commit pattern | `academy-api/src/routes/admin/` (batch progress operations) |
| Tutor relay and audit | `academy-api/src/routes/relay.ts` (47–162) |
| Mock fallback, default model | `academy-tutor/src/.../litellm.provider.ts` (15, 76–79) |
| Tutor JWT | `academy-tutor/src/.../jwt.service.ts` (8) |
| Mastery gate | `academy-api/src/services/AssessmentService.ts` (67) |
| Migrations | `academy-platform/supabase/migrations/` (0001–0054; gaps 0007, 0010) |
| Migration deploy workflow | `academy-platform/.github/workflows/platform-deploy.yml` |
| Seed lessons | `academy-platform/seed-content/ws-t1-s01..s10`, `ws-t2-s01..s15` |
| Frontend payment page and onboarding | `academy-frontend/src/.../payment/$enrollmentId.tsx`, `onboarding/route.tsx` |
| LiteLLM config | `academy-infra/deploy/litellm/config.yaml` |
| Load test | `loadtest/` (k6 script, report, results) |

# Part B: Amendment 1 (Day-0 findings)

# 0. Why this exists

Day-0 found that completion, mastery and certificates are not trustworthy today. The TNSDC and college promise ("activity-based and mastery completion") rests on exactly those columns. This amendment fixes the model before anything institutional is built on top of it. Read v1.1 for everything not changed here.

# 1. Facts (from Engineering's Day-0 report; not re-verified by Strategy)

| # | Fact |
|---|---|
| F1 | A learner can PATCH progress to `in_progress` then `completed` with a self-chosen score. This sets `mastery_pct` and fires certificate auto-issue (R-9). |
| F2 | `assessment_items` = 0 rows, attempts = 0, yet 12 progress rows are `completed`. None is earned through the 95% gate. |
| F3 | Activity responses are never saved (R-4). |
| F4 | `gate_met` is never shown. The UI shows "Mastery recorded" whenever `progress_state` is completed. |
| F5 | Tutor model in production: gpt-oss-20b via Bedrock Mantle. 15 tutor turns ever logged. The mock fallback is not evidenced. |
| F6 | Auth email is live on Resend. The Master KB (ZeptoMail) is stale. |
| F7 | Corpus: 1,152 tutor chunks. Answer-key/marking-scheme phrases appear in about 19 canon files. Whether a bank is leaked is NOT proven either way. |
| F8 | Database is in Mumbai (true). Fly compute is in `sin`. |

# 2. Rulings (binding for the build)

| ID | Ruling |
|---|---|
| D15 | **Completion is computed by the server, never set by a client.** Lesson complete = every activity saved AND every required segment attested by a server-recorded event AND (where the lesson has assessment items) the mastery gate met. Where a lesson has no items yet, its state is "Activities complete, mastery pending". It does not count toward a certificate. |
| D16 | **Certificates are never issued from a lesson click.** Disable auto-issue (R-9) behind `CERT_AUTO_ISSUE=false` now. Tier 1 certificate (if offered) issues only when all 10 Tier 1 lessons are server-complete with mastery verified. Tier 2 certificate only via the viva path (migration 0049). Do NOT revoke existing certificates; list them and report to Strategy. |
| D17 | **The mastery promise stays.** Assessment items are sourced from the legacy question banks (vault map section 3) and loaded into `assessment_items`, sequenced Tier 1 first (needed for R2), Tier 2 before Tier 2 unlocks for pilot learners (weeks 3 to 4 of the learning window). Items and keys must never enter the tutor corpus. |
| D18 | **Tutor corpus integrity.** Exclude by path every file in map section 3. For canon files that embed banks, strip bank sections at ingest. Re-run V-09e (see section 5) before any real learner. |
| D19 | **No B2C claim ahead of the build.** Until D15/D17 are live, check the public Academy page, checkout and any email copy: remove or soften any statement that implies verified mastery or a certificate earned through a mastery gate. Report the exact strings found; do not edit the website without Strategy sign-off. |
| D20 | **R1 is redefined as R1-min** (section 4). The demo may not show completion or mastery numbers that D15 does not support. |
| D21 | Concept-note corrections (Strategy owns): model name (gpt-oss-20b via Bedrock Mantle) and Fly compute region (Singapore). The Mumbai database statement stands. |

# 3. New and changed packages

| ID | Package | Detail | Days (assumption) |
|---|---|---|---|
| A7 | **Progress integrity hotfix (ship first, with A1/A2)** | (a) Client PATCH may set only `in_progress`; reject `completed`, `mastery_pct`, `score` from learners (403 or 422 with a code `CLIENT_COMPLETION_FORBIDDEN`). (b) Add `progress.completion_source` enum: `server`, `legacy_unverified`, `admin_override`. Backfill the 12 existing completed rows to `legacy_unverified`. Reports and org dashboards count only `server`. (c) Admin batch completion tool stays but requires a reason string and writes an audit row. (d) `CERT_AUTO_ISSUE=false`. (e) Report: number of certificates ever issued, by whom, by source. | 1.0 |
| A8 | **Activity persistence and server completion** | Table `lesson_activity_responses(user_id, lesson_id, activity_key, response jsonb, submitted_at, UNIQUE(user_id, lesson_id, activity_key))`, RLS own rows; org viewers via the O1 SECURITY DEFINER functions. SQL function `lesson_completion(user, lesson)` implements D15. Segment attestation recorded as server events. Activity responses are stored, not graded. | 2.0 |
| F3 | **Honest UI states** | Four states: Not started, In progress, Activities complete, Mastery verified. "Mastery recorded" shown only when `gate_met` is true. Course page and org reports use the same states. Activity % and mastery % are separate columns in every report. | 0.5 |
| I1 | **Assessment item pipeline** | Ask the Vault Agent for the bank sections of the Delivery files named in map section 3, one file at a time, bounded excerpts. Produce a structured JSON seed (fields: lesson_id, item_type, stem, options, key, rationale, source_path, reviewer_status) in the code repo, never in the vault and never in the tutor corpus. Loader writes `assessment_items`. Keys must not be readable by learners (verify RLS and column exposure). Founder or named SME reviews each item (`reviewer_status`) before it is live. Target: Tier 1 items for R2; first 3 Tier 1 lessons if possible for the R1 demo. | 1.5 loader + review time (AG/SME, about 100 Tier 1 items; assumption) |
| V-09e | Re-run with context | Return, per file, the count of matches and for at most 20 matches a 200-character window around the phrase. Do not dump files. Classify each as bank/key (leak) or harmless sentence. Any leak: quarantine the chunks (exclude from tutor scope) and report. | 0.25 |
| E1 | Shrinks | Confirm (1) auth email deliverability to a non-Gmail domain address (for example a college domain) and (2) the Resend sender/DKIM state for `quintt.co.in`. | 0.25 |

# 4. R1-min scope (what must exist for the TNSDC demo)

Must: A1, A2, **A7**, O1, O2, O3, O4 (view only), F1, T1, plus **A8 minimal** (activity responses saved and counted for at least the demo lessons) and **F3**.
If I1 yields items for the first 3 lessons, the demo shows real mastery on those; otherwise the mastery column shows "pending: assessment bank loading" and the demo says so. Never a made-up number.

Cut order if R1 slips (drop in this order): CSV export; A6 deploy gate polish; A4 per-endpoint tuning (keep tenant-level limits); org revoke UI; admin orgs UI (seed instead); Sponsored banner; A3 boot model check (keep the env-var requirement).
Do not cut: A1, A2, A7, O1 to O3, F1, F3, T1.

Revised effort (assumption, single lane): R1-min about 16 to 17 days of effort versus 13.5 before; R2 about 12 to 14 including I1 and V-09e. Confidence in R1-min by 17 Oct is about 35 to 45 percent. Say plainly in every report which cuts have been taken.

# 5. Day-0 follow-ups

1. V-09e (D18). 2. Certificates issued count (A7e). 3. D19 string sweep. 4. V-03 Supabase region and plan (still AG). 5. V-14 and V-15 results if not yet reported. 6. V-16 now that the map is committed.

# 6. Report format

Unchanged from v1.1 section 9. Add one line per message: "Cuts taken: none / <list>".

# 7. Escalate to Strategy

Anything that changes what was promised to TNSDC or the colleges (completion, mastery, certificates, prices, residency wording).

# Part C: Amendment 2 (Founder decisions, 11 Oct)

# Context

Founder constraints: no money to spend until funds arrive (a few days away); pilots with colleges may start at any time (walk-ins in progress); TNSDC concept note already sent, response expected; 18+ learners only; AG is the SME reviewer for all assessment items; AG handles legal.

# Rulings

| ID | Ruling |
|---|---|
| D22 | **Free-tier operations until funds arrive.** No paid upgrade is assumed. Before every migration: logical dump (`pg_dump` or `supabase db dump`) stored encrypted on AG's machine, never in git or CI artifacts. Weekly full dump. Supabase Pro and a paid mail plan are hard gates for onboarding real learners at cohort scale, not for the seeded demo. Until then cap real sign-ups at 80 per day (Resend free plan is 100 emails per day including password resets). Prepare Brevo (free, 300 per day, SMTP activation by Brevo support after domain verification) as a config-only alternative: write the Supabase Auth SMTP change as a runbook; AG does the verification. |
| D23 | **Mastery gate is 90% per lesson, configurable, with retries.** Replace the hard-coded 95 (`AssessmentService.ts:67`) with config, default 90. Attempt size 10 items. Item pool per lesson at least attempt size + 5. Random draw per attempt, shuffled options, configurable cooldown between attempts (default 3 minutes), configurable daily attempt cap (default 10). Every attempt recorded. |
| D24 | **Item source.** The question bank is in the vault: Delivery files listed in section 3 of `curriculum-source-map-v1.0.md`, plus bank sections embedded in some canon files. Ask the Vault Agent for one file at a time (bounded excerpts). Produce a coverage matrix: lesson, items found, items still needed to reach the pool target; report the totals against the 250 and 810 figures. Draft the missing items (clearly marked `draft`). Output: one review sheet per lesson (markdown table: id, stem, options, key, rationale, source_path, status) for AG to approve, edit or reject. Items live in the private code repo seed and `assessment_items`, never in the vault, never in the tutor corpus. |
| D25 | **Walk-in fallback (colleges may say yes at any time).** Before O1 ships, write a runbook and scripts so a college can start now: students sign up through the normal flow; platform admin grants entitlements with the existing admin batch tool (audit-logged with a reason); a read-only SQL script outputs a per-cohort CSV (activity % and mastery % separately; server-verified completions only). When O1 ships, a migration script maps manually granted members into an organisation. |
| D26 | **18+ only.** Signup records "I am 18 or older" with timestamp and terms version. Roster commit (O2) requires the org admin to attest that every listed student is 18+, stored with the roster. Schools: staff and 18+ students only. |
| D27 | **GST.** AG is not GST-registered. While unregistered, all quoted prices are final: remove or avoid "+GST" / "ex-GST" wording in site, checkout, emails and org screens. Invoicing is AG's to handle. Strategy updates the price register wording. |
| D28 | **AWS DPA.** Nothing to accept: the AWS DPA is part of the AWS Service Terms and applies automatically (AWS Security Blog). B7: record that, link the DPA, and list the equivalent online DPA status for Supabase, Fly, Resend and the embeddings provider. If any needs a signature, flag it to AG. |
| D29 | **CI token.** AG replaces it later (7-day validity). Meanwhile attach local test output to PRs and proceed. Track the expiry as a register item so CI does not silently break. |
| D30 | **Cost guardrails (no spend).** Per-user and per-tenant daily tutor message caps (configurable, default 30 per user). Log token usage per user. Weekly report: Bedrock spend per active learner. AG sets an AWS Budgets alert (free). |
| D31 | **Document alignment (Strategy owns).** The concept note (already sent) says 95% mastery, the Mumbai claim and a model name. Curriculum and platform text must say 90% per lesson. Strategy sends a short correction covering model name, compute region and the gate. |

# Work order for Engineering (parallel where noted)

1. B-01 to B-05 (serial deploys, daylight only), with D22 backups before each migration.
2. In parallel while deploys wait: D25 runbook and report script; D24 coverage matrix (read-only).
3. C-00, then C-01 to C-04; F1 against the mock in a second lane. Include D26 in C-02 and D27 in copy.
4. D-01, D-02, F3 with D-04 loader; D-07 and D-08 implement D23.
5. Report after each package, format unchanged, add "Cuts taken".

# Escalate to Strategy

Promise changes (completion, mastery, certificates, price, residency), anything a free tier cannot carry, and any clause in D22 to D31 that proves unworkable (with evidence).
