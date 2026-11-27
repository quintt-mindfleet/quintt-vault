---
title: MindFleet Academy — Pilot Readiness Blueprint
type: plan
version: v1.0
status: draft
status_note: "Original status string preserved verbatim: PROPOSED (Brain / masterpod) — for hand-off to Engineering (ctopod). Normalised to the sanctioned vocabulary on 2026-10-30; the proposal has not been superseded and is not canonical."
date: 2026-10-09
last_updated: 2026-10-30
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/Root-Documents/Academy-Pilot-Readiness-Blueprint-v1.0.md"
basis: OpenCode read-only audit of 6 Academy repos (2026-10-09); DPR v3; Pitch Deck v4; Strategy memory
supersedes: none
canon: NOT canonical. Proposal for Decision-Log; no 01_Canonical write.
tags: [vertical-kb, academy-platform, pmo, pilot-readiness, gates, plan]
related:
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.
>
> **Known divergence — five items answered since writing.** **V-05** is moot (the Mumbai question was whether Mumbai is possible *on Fly*, and Fly is being left). **V-07** is invalidated — six apps were inventoried, and the domain itself is now the open question. **V-08** is answered (secrets inventoried 29 Oct; they become SSM parameters). **C7** is half-answered (Mumbai arrives with AWS; Supabase stays). **B3** is superseded (Fly is not being kept healthy, it is being left). **F1** and **F5a** remain open, and F5a's processor list now names the wrong host. Item-by-item mapping in [[Vertical-Core-Docs-Linkage-Registry-v1.0]] §4.

# MindFleet Academy — Pilot Readiness Blueprint v1.0

## 0. How to use this document

Planning artefact only. No code is written in Strategy. Engineering (ctopod) turns §5 into Codify Agent packets, in the order in §6. Every work item has an ID, an acceptance test and an effort. Do not start a work item without reading its acceptance test. Do not change scope without sending a PROPOSAL back to Strategy.

Labels used: **FACT** = verified in code or live tooling by the audit. **READING** = Brain's interpretation of audit data. **HYPOTHESIS** = needs verification (see Day-0 checks). **DECISION** = taken by Brain within its lane.

---

## 1. Vision, strategy, tactics

| Layer | Statement |
|---|---|
| Vision | Academy is the proof that a governed AI platform can run public-scale skilling with an audit trail: the credibility asset for Edu-OS and the state relationship. |
| Strategy | Win a first sponsored cohort (Naan Mudhalvan / TNSDC or a college) with zero governance incidents, then use cohort data as the sales asset. Do not build for state scale yet. |
| Tactics | (1) Remove honesty and safety defects. (2) Add a sponsor-paid cohort path that does not touch Razorpay. (3) Prove capacity honestly. (4) Produce the cohort report the sponsor will ask for. |
| Immediate | Day-0 verification (§4), then Sprint 0 hotfixes (§6). |

## 2. What the audit established, and where Brain disagrees with it

### 2.1 Facts that stand (VERIFIED-BY-CODE unless stated)

- Stack: Hono API, Express tutor, TanStack frontend, Supabase Postgres (RLS on all ~34 tables), LiteLLM on Fly, Bedrock Mantle ap-south-1. All five Fly apps in `sin`. 25 lessons seeded (T1=10, T2=15).
- Price is server-side: 1,000,000 paise (₹10,000) in `academy-api/src/config/pricing.ts`. The earlier worry that the API still charged ₹2,500 or ₹2,000 is **resolved**: the code is correct. The stale e2e figure (₹2,360) is a test-hygiene item only.
- Razorpay path is sound: HMAC verify, webhook amount match, idempotent on `provider_reference`, activation + coupon redemption in one transaction.
- No bulk-enrol, no cohort, no seat-cap, no CSV import or export, no backup or restore evidence, no staging, no frontend tests or CI, no erasure path, no consent-withdrawal UI, no age or guardian gate.
- Tutor default model (`bedrock/anthropic.claude-3-5-sonnet…`) is not in the LiteLLM model list (`glm-5`, `gpt-oss-20b`). `LITELLM_DEFAULT_MODEL` is absent from local `.env`.
- `litellm.provider.ts:76-79` returns a fake "answer" on connection failure and metrics count it as success.

### 2.2 Corrections to the audit (Brain's reading; confidence stated)

| # | Audit said | Brain's reading | Confidence | Consequence |
|---|---|---|---|---|
| C1 | Load test failed ~10.6%; cause = shared-cpu exhaustion | The k6 summary shows `http_req_failed` value 0.8937, i.e. **89.4% of requests failed**. The audit used the `fails` counter (2,255), which in k6 Rate metrics counts the *non-failures*. In this legacy export `thresholds: true` means breached. | High (arithmetic) | The Aug-20 test was a near-total failure. |
| C2 | Root cause = machine capacity | 21,215 requests over ~23 min is ~922 req/min. The API tenant limiter allows 100 requests/60 s **per tenant**. 100/922 = 10.8% pass; observed pass rate 10.6%; ~98 successes per minute observed. Median latency of 162 ms with 89% failure is the signature of fast 429 rejections, not CPU starvation. | ~75% (needs `status` breakdown) | **Real capacity has never been measured.** The limiter would cap an entire single-tenant cohort at ~1.7 req/s. This is the single most dangerous defect for any cohort. |
| C3 | Cold starts at `min_machines_running=0` are a risk | `auto_stop_machines = "off"`, and both API and tutor machines show `started`. Cold start is not the issue. **Missing health checks** is. | High | Fix = health checks, not min-machine tuning. |
| C4 | Email is entirely mock; Supabase auth capped at 2/hour | Those are repo and local-config facts. AG states production uses Resend (free) as Supabase SMTP. `NotificationService` (app notifications) is a mock; auth mail is a different path. | Medium | Verify production SMTP (V-04). Resend free is capped at ~100 mails/day, which is below one 200-learner onboarding day. |
| C5 | LLM spend not persisted is risk #4 | Margin risk is small: at an assumed 40 tutor turns × ~5k tokens per learner on an open-weight model, cost is in the tens of rupees per learner (assumption; to be measured). Spend telemetry is an audit and governance need, not a margin emergency. | Medium | Demoted to P1. **The model mismatch is the real P0** (functionality and honesty). |
| C6 | 100% coupon and sponsored seats are one problem | They are two. Sponsored seats are paid by invoice, not by a discounted Razorpay order. The 100%-coupon bug is a **live** defect today (the creator playbook promises "full free access" coupons). | High | Hotfix the bug now; build sponsored seats as a separate entitlement path (WS-C). |
| C7 | Residency gap = move Fly and Supabase to Mumbai | (a) Fly `bom` appears dead for this account (commit b0e898e "dead region bom→sin"). (b) DPDP Act 2023 does not itself prohibit processing outside India except notified countries; Singapore is not restricted. The residency requirement, if any, will come from the **sponsor's contract or TN government policy** (often MeitY-empanelled cloud), not from the statute. | Medium | Do not spend 5+ days on a region move until TNSDC states a requirement (§9). |

## 3. Pilot definition (assumptions to confirm — see §10)

| Parameter | Planning assumption | Source |
|---|---|---|
| Programme | AI Governance, 25 sessions, Tier 1 + Tier 2 | DPR v3 |
| Pilot size | 100–200 learners, single cohort (G1). Up to 1,000 learners only after G2. | Deck v4 (100–200 college pilot) |
| Sponsor price | ₹3,500–5,000 per learner, invoiced, paid outside Razorpay | AG, Oct 2026 |
| TNSDC option | Proposal 1: Quintuple curriculum on Academy. Proposal 2 (TNSDC curriculum on platform) is **not** built now. | AG |
| Scale beyond | >1,000 learners or a state-wide Naan Mudhalvan roll-out triggers an architecture review (hosting, region, Supabase tier, multi-tenant authoring). It is a rebuild decision, not a sprint item. | Brain |

Revenue context: 200 learners × ₹5,000 = ₹10L; 1,000 × ₹3,500 = ₹35L. Lifetime collections to date are ₹1.65L, none recurring. The roughly 40 engineer-days below are justified only because the pilot is the credibility gate for the TNSDC relationship, not because of pilot revenue alone.

## 4. Day-0 verification (read-only, before any code)

| ID | Check | How | Why it matters |
|---|---|---|---|
| V-01 | Production tutor: which model is actually served, and is the mock fallback firing? | Authenticated test turn on a test account; read the `TUTOR_RELAY` audit row (model, decision) | If `LITELLM_DEFAULT_MODEL` is unset in prod, every tutor reply may be the fake fallback. |
| V-02 | k6 failure breakdown | Re-read the raw results for status-code split; check `tenantRateLimiter` key and window in code | Confirms or kills C2. |
| V-03 | Supabase region, plan, backups, pause policy | AG in the Supabase dashboard (CLI is unauthenticated) | Free projects pause after inactivity and have no backups. |
| V-04 | Production Supabase Auth SMTP, sender domain SPF/DKIM/DMARC, Resend plan | AG in dashboards | Gate for onboarding mail (WS-E). |
| V-05 | `fly platform regions` for `bom` availability | OpenCode | Decides whether Mumbai is even possible on Fly. |
| V-06 | Production `schema_migrations` vs repo (0053, 0054 applied; 0043–0050 applied?) | OpenCode, read-only | Closes the "pending production delta" note. |
| V-07 | Which Fly app serves `learn.quintt.co.in` | `fly certs` / DNS | The Aug-20 register still names old `mindfleet-academy-*` apps. |
| V-08 | Prod Fly secrets inventory (names only) | `fly secrets list` for api, tutor, litellm | Confirms LITELLM_*, REDIS_URL, FOUNDER_ALERT_WEBHOOK_URL are set. |

Output of Day-0 is a one-page record in the vault. Stop and send results to Strategy if V-01 or V-02 confirm.

## 5. Work items

Effort = agent-assisted engineer-days, ±35%. Repos: **plat** = academy-platform (SQL), **api** = academy-api, **fe** = academy-frontend, **tut** = academy-tutor, **inf** = academy-infra. Gate: G1 = safe to onboard the first sponsored cohort; G2 = safe to claim pilot success or add cohorts.

### WS-A Safety and honesty (all G1)

| ID | Item | Acceptance test | Repo | Days |
|---|---|---|---|---|
| A1 | **Coupon zero-net defect.** If a coupon is supplied and its quote is null or net ≤ 0, return 422 `COUPON_NOT_APPLICABLE`; never fall back to gross. Block creating coupons that can zero the price (percentage ≥100, fixed ≥ price). Creator "comp" access goes through admin grant-access, not coupons. | Tests: 100% coupon → 422 and no Razorpay order; fixed ≥ price → 422; 50% → order amount 500000; invalid code → 422 not full price. UI shows a clear message. | api, fe | 1.0 |
| A2 | **Tutor fails closed.** Remove mock-answer fallback when `NODE_ENV=production`. On LiteLLM failure the relay returns 503 `tutor_unavailable`; UI shows an honest "unavailable" state; metrics count it as an error. | Kill LiteLLM in a test: no fabricated answer, error counter increments, audit row records decision `error`. | tut, api, fe | 0.5 |
| A3 | **Model alignment.** Tutor requires `LITELLM_DEFAULT_MODEL` at boot and verifies it against LiteLLM `/v1/models`; refuses to start otherwise. One documented model catalogue. | Boot with a wrong model name → process exits with a clear error. | tut, inf | 0.5 |
| A4 | **Rate limiting re-keyed.** Learner routes: per-user limit (start 300/min), per-tenant ceiling (start 6,000/min), strict routes (auth, payment, coupon) unchanged. Apply limits to assessments and admin routes. Tutor relay: per-user cap (start 10/min). | Unit tests for key and window; load test F1 shows no 429 under target load. | api | 1.5 |
| A5 | **Surface hardening.** `/metrics` on API and tutor reachable only with a bearer token or private network; tutor accepts RS256 only (remove HS256); per-user redemption limit on coupons; add rate limit to tutor. | `/metrics` without credentials → 401/403; HS256 token → rejected. | api, tut | 1.0 |

### WS-B Platform resilience (B1, B3, B4 in G1)

| ID | Item | Acceptance test | Repo | Days |
|---|---|---|---|---|
| B1 | **Supabase Pro + backups.** Upgrade; daily backups on; add independent nightly `pg_dump` to separate storage (S3 ap-south-1). **Restore drill** into a scratch project with row-count and RLS checks; record RTO/RPO. PITR add-on only if the sponsor demands RPO under 24 h. | Restore evidence file committed to the vault; RTO measured. | inf | 1.5 |
| B2 | **Sizing.** Choose Supabase compute from load-test results; confirm pooler mode is compatible with `SET LOCAL ROLE` per request; size pg pools (currently max 20 per machine). | Written sizing note tied to F1 numbers. | inf, api | 0.5 |
| B3 | **Fly health and headroom.** HTTP health checks on API, tutor, frontend; keep ≥2 machines each; upgrade to shared-cpu-2x only if F1 demands it. | Killing a machine does not drop requests; check status visible in `fly status`. | inf | 1.0 |
| B4 | **Alerting.** External uptime probe; alert (founder webhook) on 5xx rate, `AUDIT_FAILURE`, tutor unavailable, Razorpay webhook failures, DB connection errors. | Induced fault triggers an alert in under 5 minutes. | api, inf | 1.5 |
| B5 | **Migration safety (G2).** `platform-deploy.yml` depends on CI success and a required reviewer; rehearse risky migrations on a restored snapshot. Full staging environment is parked (§8). | A failing CI run cannot push migrations. | plat | 1.0 |
| B6 | **LiteLLM spend persistence (G2).** Add a database to LiteLLM, set the master key, pass a pseudonymous learner id and cohort in the `user` / metadata field. | Query returns spend per cohort for the last 7 days. | inf, tut | 1.5 |

### WS-C Cohort and sponsored enrolment (G1)

Design (DECISION): a sponsor-paid seat is an **entitlement**, not a discounted payment. Roster-matched auto-claim, so no bulk invite email is required.

| ID | Item | Acceptance test | Repo | Days |
|---|---|---|---|---|
| C1 | **Schema (next migration after 0054).** `cohorts` (tenant, name, sponsor_name, sponsor_ref [PO/MoU], programme, seat_cap, starts_at, ends_at, status). `cohort_members` (cohort, normalized email, full_name, external_ref [e.g. Naan Mudhalvan ID], `attributes jsonb`, status invited/claimed/revoked, user_id, claimed_at, entitlement_id). Extend entitlement source with `sponsored`. RLS: admin/trainer; member reads own row. | Migration applies on empty DB and on a prod-shaped snapshot; RLS tests; no change to existing rows. | plat | 1.0 |
| C2 | **Roster upload API.** Dry-run then commit, reusing the batch preview/commit + `idempotency_key` pattern. Validates email, duplicates, seat cap; max 1,000 rows. | Re-submitting the same upload is a no-op; dry-run writes nothing; over-cap upload rejected with a row-level report. | api | 2.0 |
| C3 | **Claim flow.** On verified-email login or onboarding completion, a matching `invited` row in an active cohort with a free seat atomically creates the enrollment, a `sponsored` entitlement and an audit row, and marks the member `claimed`. Learner skips payment and sees "Sponsored by …". | Race test: two simultaneous claims at the last seat → exactly one succeeds. Unverified email never claims. | api | 2.0 |
| C3b | **Unmatched-learner path.** Learner enters a cohort code; creates a pending claim in the admin support queue for approval. (Learners often register with personal addresses, not roster emails.) | Pending claim visible and approvable; rejection leaves no entitlement. | api, fe | 1.0 |
| C4 | **Seat management.** Revoke, replace, extend end date; expiry job; seat usage counters. | Revoked seat frees capacity; expired cohort members lose paid-content access per entitlement rules. | api | 1.0 |
| C5 | **Admin UI.** Cohort list/create, roster upload with dry-run preview, roster status table, revoke/replace, export. | Operator completes upload-to-claim-status flow without engineering help. | fe | 3.0 |

### WS-D Reporting (G2, except D1 minimal in G1)

| ID | Item | Acceptance test | Repo | Days |
|---|---|---|---|---|
| D1 | **Cohort progress report + CSV.** Per learner: external_ref, name, email, enrolled, lessons completed of 25 (by tier), mean mastery, last active, tutor questions and abstention rate (from `audit_log`), certificate status. | CSV opens cleanly; counts reconcile to `progress` and `audit_log`. | api | 1.5 |
| D2 | **Cohort dashboard.** Completion funnel, weekly active, at-risk list (inactive ≥7 days). | Figures match D1 on a seeded cohort. | fe | 1.5 |
| D3 | **Sponsor-reporting consent.** Add a `sponsor_reporting` consent purpose shown at claim time; reports exclude learners who withhold it, or show them as pseudonymous. | Withheld consent is honoured in export. | api, fe | 0.5 |

### WS-E Email (E1 and E2 in G1)

| ID | Item | Acceptance test | Repo | Days |
|---|---|---|---|---|
| E1 | Verify Supabase Auth SMTP via Resend; SPF/DKIM/DMARC on the sender domain; Resend to a paid plan; raise the Supabase auth email rate limit above onboarding peak. | 200 test signups in one hour: ≥99% delivered within 2 minutes (seeded test domain). | inf (AG for DNS) | 0.5 |
| E2 | Replace the mock `NotificationService` with Resend API: claim confirmation, payment receipt, certificate issued. Post-commit, one retry, failures logged and alerted. | Webhook payment → receipt email sent exactly once. | api | 2.0 |

### WS-F Quality and proof

| ID | Item | Acceptance test | Gate | Repo | Days |
|---|---|---|---|---|---|
| F1 | **Load test v2.** Dedicated test tenant, 200 concurrent learners, think time 20–60 s, mix of dashboard, lesson, progress write, assessment submit, 1-in-10 tutor turn; 10-minute ramp, 20-minute hold; cleanup script. Pass: error rate <1%; API p95 <1.5 s; tutor p95 <8 s; Supabase and Fly metrics captured. | Report in vault; failing run blocks G1. | G1 | inf | 2.0 |
| F2 | **Tutor eval gate.** Current RAGAS v3: contextPrecision 0.656 (gate 0.80), answerRelevancy 0.831 (gate 0.85). Improve retrieval, or lower a threshold **only with an ADR**. Run in CI on tutor changes. | Gate passes or ADR approved by Strategy. | G2 | tut | 2.5 |
| F3 | **Frontend CI.** Typecheck + build on every PR; Playwright smoke: sign-up → onboarding → sponsored claim → lesson → tutor question → sign-out. | Smoke green on main. | G2 | fe | 2.0 |
| F4 | **Dress rehearsal.** 20 users incl. at least 5 sponsored claims, one revoked seat, one unmatched learner, one withdrawn consent. Defects triaged. | No P0/P1 open. | G1 | all | 1.0 |
| F5a | **DPDP minimum (G1).** Consent-withdrawal UI; privacy notice listing processors and cross-border locations (Fly Singapore, Nomic cloud, AWS Mumbai); age declaration at onboarding with under-18 blocked pending a guardian-consent decision. | Withdraw → `consent_events` row and downstream effect verified. | G1 | fe, api | 1.0 |
| F5b | **DPDP completion (G2).** Admin-triggered erasure/anonymisation that preserves append-only audit integrity; learner data export; runbook. | Erased user cannot be re-identified from non-audit tables; audit chain intact. | G2 | api, plat | 2.0 |

### WS-G Hygiene (G2)

Archive `academy-frontend-deployed`; delete dead `devops/pipelines` files and stale Cloudflare/Render claims in READMEs; update the production baseline register to the current `quintt-academy-*` apps; fix orphaned contract tests; ignore `.DS_Store`; move Fly apps and GitHub repos from personal accounts to an organisation (founder single-point-of-failure; do it after G1, not during). 1.0 day for the code and doc items.

### Effort summary

| Workstream | Days | In G1 |
|---|---|---|
| Day-0 | 1.0 | yes |
| A | 4.5 | all |
| B | 7.0 | B1, B2, B3, B4 = 4.5 |
| C | 10.0 | all |
| D | 3.5 | D1 only = 1.5 |
| E | 2.5 | all |
| F | 10.5 | F1, F4, F5a = 4.0 |
| G | 1.0 | no |
| **Total** | **40.0** | **~28 for G1** |

Two parallel lanes (lane 1: plat/api/tut; lane 2: fe/inf/QA) gives G1 in about 3 weeks and G2 in about 5. A single lane roughly doubles that. State this to the sponsor honestly.

## 6. Sequence

| Phase | Window (from Day 0) | Content | Exit |
|---|---|---|---|
| Day-0 | Days 1–2 | V-01…V-08; AG dashboard checks | Record in vault; stop-and-report if V-01/V-02 confirm |
| Sprint 0 "stop the bleeding" | Week 1 | A1–A5, B1, B3, E1 (hotfix A1 and A2 first, deploy independently) | Production no longer fabricates tutor answers, charges full price on a failed coupon, or rate-limits a cohort to ~1.7 req/s |
| Sprint 1 "cohort" | Weeks 2–3 | C1–C5, C3b, E2, B4, F5a, D1 | Operator can upload a roster and learners can claim sponsored seats |
| **Gate G1** | End week 3 | F1 load test v2 + F4 rehearsal | **Safe to onboard the first sponsored cohort** |
| Sprint 2 "prove it" | Weeks 4–5 | D2, D3, F2, F3, F5b, B5, B6, B2, G | **Gate G2: safe to claim pilot success or add cohorts** |

Sequencing rules: migrations first (plat), then api, then fe; hotfixes A1/A2 ship alone, ahead of Sprint 1.

## 7. Gate criteria

**G1, first sponsored cohort**
1. V-01 confirmed or cleared; tutor serves the intended model; no fabricated answers possible in production (A2, A3).
2. Coupon failure never charges gross (A1).
3. Rate limit re-keyed; load test v2 passes at 200 concurrent learners (A4, F1).
4. Supabase on Pro with a **tested restore** (B1); health checks and ≥2 machines per service (B3); alerts proven (B4).
5. Cohort roster upload → claim → seat cap works end to end, including race and unmatched cases (C1–C5, C3b).
6. Auth and notification email deliver at onboarding volume (E1, E2).
7. Consent withdrawal, privacy notice and age declaration live (F5a).
8. Dress rehearsal complete with no open P0/P1 (F4).

**G2, scale or claim success**
Cohort report and dashboard (D1–D3); tutor eval gate passed or ADR (F2); frontend smoke CI (F3); erasure and data export (F5b); migration gate (B5); spend telemetry per cohort (B6).

## 8. Capital and cost

Incremental recurring cost at pilot scale (approximate; verify current vendor pricing before purchase):

| Item | Assumption | ₹/month |
|---|---|---|
| Supabase Pro + compute add-on | $25 base + small/medium compute | 4,000–8,000 |
| Resend paid plan | ~$20 | ~1,700 |
| Fly (extra headroom, LiteLLM DB, health-check machines) | a few shared-cpu-2x | 3,000–5,000 |
| Backup storage (S3) | few GB | <500 |
| **Total** | | **≈ 10,000–15,000** |

One-off: roughly 40 engineer-days (internal agents + founder time). Opportunity cost: all Distributor OS feature work stays frozen for the duration; maintenance-only coverage continues.

## 9. Second-order effects and risks

| Risk | Effect | Mitigation |
|---|---|---|
| Sponsor demands in-India hosting | Fly `bom` is probably unavailable; Supabase region is immutable | Ask in the TNSDC working session first. If required: AWS ap-south-1 plan as a separate initiative (new Supabase project + data move, ≥5 days, plus hosting change). |
| Sponsored learners register with non-roster emails | Seats unclaimed, support load | C3b code path; communicate "use your college email" in the invite |
| Sponsor reporting shares learner data | DPDP exposure | D3 consent purpose; reports pseudonymised where consent withheld |
| Invoice-paid seats are invisible to Razorpay | Revenue records live outside the platform | `sponsor_ref` on cohorts; finance reconciles PO/invoice to cohort |
| Tutor below its own eval gate | Brand risk for a governance product | F2 gate or ADR; keep abstain-first behaviour |
| Under-18 learners (polytechnic/ITI) | Guardian consent required, not built | F5a age gate blocks until decided; ask TNSDC for the learner profile |
| Success becomes the next risk | >1,000 learners or state roll-out exceeds Fly/Supabase-free assumptions | Architecture review gate in §3 before accepting scale commitments |
| Founder as single point of failure (personal Fly and GitHub accounts) | Access or billing event stops production | Organisation migration after G1 |

## 10. Inputs needed from AG (gather in the TNSDC working session)

1. Pilot size, start date, duration. 2. Learner profile (college/polytechnic/ITI, age, language of instruction). 3. Reporting template and the learner identifier format (Naan Mudhalvan ID, college code, district). 4. Hosting or residency requirement, if any. 5. Payment flow (PO, invoice, GST). 6. Certificate ownership and co-branding. 7. Proposal 1 vs Proposal 2 preference. None of these blocks Day-0 or Sprint 0.

## 11. Deliberately not planned (parked with trigger)

| Item | Trigger to plan |
|---|---|
| Region/residency move | Sponsor requires it in writing |
| Tamil i18n (UI + content, ≥5 days UI plus translation cost) | Sponsor's learners are Tamil-medium or pilot feedback demands |
| Multi-tenant content authoring (Proposal 2) | TNSDC chooses to load its own curriculum |
| Full staging environment | After G2; B5 is the minimum now |
| Guardian-consent pipeline | Any under-18 cohort confirmed |
| Metabase, Grafana dashboards | After G2 |
| `placement_outcomes` table | Naan Mudhalvan placement reporting is formally requested |

## 12. Hand-off rules for Engineering (ctopod)

1. Read this blueprint, then the Day-0 record, before any packet.
2. All packets use the standard form: STEP-0 read-only discovery, assert-gated writes, explicit-path staging, one atomic commit per logical group, verification. On assertion failure stop and print the abort line.
3. Production migrations only after CI is green and the restore drill (B1) has passed. Next migration number follows the audit's latest (0054); do not reuse gaps 0007/0010.
4. Do not touch Distributor OS or any other vertical.
5. Do not write 01_Canonical. Send a PROPOSAL to Strategy for any canon impact (price band, pilot terms, residency stance).
6. Repos live under mixed GitHub owners; switch the `gh` account per repo before pushing.
7. After any push, re-sync the Engineering project, and tell Strategy.
8. Report status against work-item IDs, and send gate evidence (load test report, restore record, rehearsal log) to the vault for Strategy to ratify.

## 13. Provenance

OpenCode audit (2026-10-09, read-only, 6 repos clean except `.DS_Store`); Quintuple DPR v3 and Pitch Deck v4 (30 Sep 2026); Strategy memory (Oct 2026 TNSDC meeting and pricing notes); vault Academy-Platform specs and PMO. NOT-VERIFIED items remain: Supabase region/tier/backups, production Fly secrets, Metabase app, `learn.quintt.co.in` mapping, Bedrock quotas, Nomic data residency, real LLM spend.
