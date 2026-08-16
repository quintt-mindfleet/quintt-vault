---
title: "MindFleet Academy Platform — AP-S8 Blocker & Screen Tracker"
type: vertical-kb
status: living
version: v1.6
last_updated: 2026-08-16
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG) — sole approver"
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
governs: "Consolidated backend blocker list + frontend screen-completion status produced during AP-S8 (2026-08-15). Supplements the stale Academy-Platform-Tech-PMO-and-Execution-Register-v1.0 (last updated 2026-08-13, does not reflect AP-S7/AP-S8 work). This doc is the interim source of truth for 'what's blocking launch' until the main register is reconciled."
related:
  - "[[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]]"
  - "[[Academy-Platform-Engineering-Session-AP-S7-2026-08-15]]"
vault_path: "Quintuple-KB/07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/AP-S8-Blocker-and-Screen-Tracker.md"
tags: [academy-platform, ap-s8, blockers, frontend-screens, launch-readiness]
---

# AP-S8 — Blocker & Screen Tracker

> Produced during AP-S8 (2026-08-15). The main Tech PMO register (v1.24, last updated
> 2026-08-13) does not reflect AP-S7 or AP-S8 work — its frontend row still shows 0% green,
> and it has no record of the backend fixes/additions below. This doc is the authoritative
> "what's actually blocking launch" reference until that register gets a proper reconciliation
> pass. Read this alongside it, not instead of it, for anything pre-dating 2026-08-14.

---

## §1 — Launch-Critical Path

**One hard blocker remains** between a real student and "logged in, enrolled, paid, learning."
Everything else in this doc is real, verified engineering progress — but none of it matters for
launch until this one closes.

1. **Curriculum is empty.** 0 modules, 0 lessons, 0 assessment items in the real production
   tenant (`33333333-3333-4333-8333-333333333333`) — confirmed live, repeatedly, throughout
   AP-S7 and AP-S8 (blocker #3). Every frontend screen built this session correctly shows an
   honest empty state as a *result* of this, not a frontend bug.
2. **Payment activation path is fully closed.** Blocker #2 closed AP-S9 (admin-verify route,
   commit `b939881`); blocker #1 closed AP-S9-P6 — the complete loop (initiate → test-card
   capture → `payment.captured` webhook 200, signature-verified → enrollment `pending_payment`
   → `active` → `succeeded` ledger row) proven end-to-end in production. A student reaching
   `pending_payment` can now be moved to `active`. ⚠️ Production currently runs TEST-mode
   Razorpay keys — live keys must be restored before real launch (see §2 row 1 and §6 P6).

---

## §2 — Backend Blocker Register (15 total, 7 closed)

| # | Blocker | Status | Repo | Notes |
|---|---|---|---|---|
| 1 | ~~Razorpay credentials unconfigured~~ | ✅ Closed AP-S9 | academy-api | Full loop proven end-to-end in production (Fly Mumbai, commit `d9f3965` build, image `deployment-01M03QKYSF9S6XRS4C9Y9F6PK3`): real test-mode order created (`order_TQDs9fOg9zHVy5`, ₹2360), test-card payment captured (`pay_TQE0PKV72VHgPB`), `payment.captured` webhook arrived → 200 signature-verified (23:21:39Z), enrollment → `active`, `succeeded` ledger row keyed by payment_id (original claim unchanged, append-only). Seeded data cleaned up, baseline exact match. ⚠️ PRE-LAUNCH ACTION ITEM (standing, not done): production currently runs TEST-mode `rzp_test_…` keys — restore LIVE keys + a mode-scoped live webhook + one live-mode smoke check before real launch. Do not treat "blocker #1 closed" as launch-ready-as-is. |
| 2 | ~~No admin-verify payment route~~ | ✅ Closed AP-S9 | academy-api | `POST /v1/admin/payments/{id}/verify` shipped, commit `b939881`, live E2E 13/13 (`scripts/e2e-admin-verify.ts`); reuses shared verifyPayment transition (status=`succeeded`, spec's `verified` wording confirmed stale) |
| 3 | Curriculum seeding absent | 🟡 In Progress | academy-platform | AP-S9 P8-P22 — full 25-session curriculum (10 Tier 1 + 15 Tier 2) built, seeded, and verified in DEV database only. Every session: fresh canon read, verbatim-first assembly with disclosed provenance, automated classification, placeholder scan, SQL + API GET verification. Remaining to fully close: (1) production seeding — deliberate decision, not yet made; (2) frontend lesson-player rendering verification — API confirmed correct, UI unconfirmed; (3) two content defects found and fixed during build (P15, P22 — [INSTITUTION_SHORT_NAME]/[Institution Name] template placeholders); one factual correction made (P16 — DPDPA 'right to object' does not exist in the actual statute, corrected to real mechanism) |
| 4 | ~~`module_progress` view unexposed~~ | ✅ Closed AP-S8 | academy-api | `GET /v1/module-progress` shipped, RLS-isolation verified live with two real students (commit `844d86f`) |
| 5 | ~~`academy-api` `npm run build` fails, 2 errors~~ | ✅ Closed AP-S9 | academy-api | Was deploy-blocking (Aug 12→fix), not non-blocking — proven by P5 `fly deploy` failing at Docker `npm run build`. Root cause: dead `@academy/contracts` import (`ProfileUpdate` never existed in the shared contracts source — broken since 72dd443, not a session regression) + missing `.js` ext on metrics dynamic import. Fixed in `d9f3965` (dependency dropped, `app.ts:81` → `.js`); local + Docker build exit 0, 49/49 tests, 13/13 E2E, production deploy re-run succeeded |
| 6 | Reading-estimate formula undefined | 🟡 Open | — | `difficulty_multiplier`/`language_factor` spec'd (AP-S6 §5), never defined anywhere; frontend uses a disclosed client-side approximation |
| 7 | No server-side pacing-assurance enforcement | 🟡 Open | academy-api | `time_spent_seconds` fully client-trusted, no validation |
| 8 | ~~No legitimate lesson-completion write path~~ | ✅ Closed AP-S8 | academy-frontend/api | Mechanism proven correct (real assessment submission at ≥95% mastery advances `progress.status`); navigation gap also closed (module overview → lesson → assessment now a real click-through chain) |
| 9 | ~~Retry-after-fail 422 on assessment resubmit~~ | ✅ Closed AP-S8 | academy-api | Root cause: `updateProgress` treated same-state PATCH as invalid transition. Fixed to idempotent no-op (commit `c93656c`). Exercised for real in Assessment E2E, not just unit-tested |
| 10 | No Capstone read/history endpoint | 🟡 Open | academy-api | RLS would permit; no route. Blocks submission history, "already submitted" state |
| 11 | No rubric-fetch endpoint | 🟡 Open | academy-api | Rubrics are real and seeded; nothing serves them to the client |
| 12 | Capstone availability spec/code divergence | 🟡 Open | academy-api | Assessment-Engine spec gates capstone on formative mastery; live code only checks active enrollment |
| 13 | ~~Production tenant had zero seeded rubrics~~ | ✅ Closed AP-S8 | academy-platform | Would have 500'd any real capstone submission once curriculum exists. Seeded live (`e77a958c-...`) + mirrored into `seed.sql` (commit `bb15077`), verified via rolled-back transaction test |
| 14 | No student-facing Viva endpoint at all | 🟡 Open | academy-api | Every `/v1/assessor/*` route is assessor/admin-only; RLS permits student self-read, no route exists. Mirrors #10 |
| 15 | No enrollment/certificate-list endpoint | 🟡 Open | academy-api | `GET /v1/certificates/:enrollmentId` works but nothing lets a student discover their own enrollment ID to call it with |

---

## §3 — Frontend Screen Status (13/24 real, as of AP-S8 close)

All 13 below are **verified real** — real backend calls, real DB writes where applicable, proven via live Playwright E2E with actual seed/assert/cleanup, not just "code exists."

| Screen | Status | Session |
|---|---|---|
| Auth | ✅ Real | AP-S7 |
| Onboarding | ✅ Real | AP-S7 |
| Pricing | ✅ Real | AP-S7 |
| Payment (initiation UI) | ✅ Real, blocked downstream | AP-S7 — UI correctly shows `pending_payment`; nothing can advance it (see §1) |
| Dashboard | ✅ Real | AP-S7 |
| Progress | ✅ Real | AP-S8 |
| Course overview | ✅ Real | AP-S8 |
| Module overview | ✅ Real | AP-S8 |
| Lesson player | ✅ Real (content + progress-tracking); pacing/protection layers deferred | AP-S8 |
| Assessment | ✅ Real | AP-S8 |
| Capstone | ✅ Real (submission only; no history/rubric display — blockers #10/#11) | AP-S8 |
| Viva | ✅ Honest empty state (no backend surface exists at all — blocker #14) | AP-S8 |
| Certificate | ✅ Honest empty state (no reachable enrollment path — blocker #15) | AP-S8 |

**Not yet built (11 screens, per AP-S6 §4 taxonomy):**
- Faculty group (4): Faculty dashboard, Capstone review, Viva session (assessor), Escalation queue — net-new, no prior frontend existed for any of it
- Utility group (4): Profile, Preferences, Billing, Notifications — route files exist, untouched this session
- Public Certificate-verify page (Kombai §5.13 — separate screen, no nav, minimal header)
- Assessor-side Capstone/Viva review consoles (distinct from the student-facing screens above)
- Lesson-player content-protection layers (watermark, right-click block, print-CSS, DevTools blur) + full pacing-assurance server enforcement

---

## §4 — Real Bugs Found and Fixed This Session (not just tracked)

1. **Lesson-player false-completion claim** — UI said "your progress has been recorded" while the backend rejected the write with a 400. Caught before push, root-caused (completion is architecturally assessment-gated, not directly settable), fixed to disclose honestly.
2. **Retry-after-fail 422** — see blocker #9.
3. **Production-tenant rubric gap** — see blocker #13.
4. **Two stale `origin/main` remotes discovered and fixed** — `academy-api` and `academy-platform` were both stuck at Aug 12–13 states, never pushed past that point despite real local work continuing. Fast-forwarded, nothing lost. `academy-frontend` had the same issue found and fixed in AP-S7. All three repos now fully remote-synced.

---

## §5 — Canon Corrections Still Owed (queued, not yet actioned)

- Reconcile `Academy-Platform-Tech-PMO-and-Execution-Register-v1.0` — frontend row is completely stale (0% green vs. actual 13/24), no record of §2/§4 above.
- Strike the stale "two diverged checkouts, blocking prerequisite" flag from [[PMO-academy-frontend-v1.0]] — confirmed AP-S8 as a dead branch, not a live fork.
- Add "`git push` to origin at the end of every packet, not just session boundaries" to [[Technical-Standards-and-Practices-v1.0.1]] — three-for-three repos found with the identical stale-remote gap this session; this is a process fix, not a one-off.

---

## §6 — AP-S9 Session Log (2026-08-16)

Session-log additions for AP-S9 (2026-08-16). Appended — AP-S8 content above is unchanged.

- **P1:** Blocker #2 closed — `POST /v1/admin/payments/{id}/verify` shipped, commit `b939881`.
- **P2:** Blocker #1 discovery — config-only verdict reached; three env vars identified (`RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`); code path confirmed complete and correct at P2 discovery, no engineering gap.
- **P3:** `.env.example` created; `test-razorpay-webhook.ts` port fix; commit `0fd78cd`.
- **P4:** Complete — webhook handler listens on `payment.captured` only (all other events 200-ack'd, by design); no custom domain; Fly app live at `mindfleet-academy-api.fly.dev` (bom). Deployed-secrets list initially lacked RAZORPAY_* → P5 first run aborted on the abort condition (no deploy attempted).
- **P5 (re-run):** STEP-0 cleared after RAZORPAY secrets added; `fly deploy` FAILED at Docker `npm run build` — exposed tracker #5 as deploy-blocking (see §2 row 5).
- **P5B:** Root cause confirmed — `ProfileUpdate` never existed in `academy-platform/contracts` (only 7 inter-service schemas; contracts never published, only git-pinned); broken since 72dd443.
- **P5C:** Fixed + verified in `d9f3965` (dep dropped, `app.ts:81` `.js` fix); local + Docker build exit 0, 49/49 tests, 13/13 E2E, image smoke `/metrics`+`/health` 200/200.
- **P5-DEPLOY:** Deploy succeeded — image `deployment-01M03QKYSF9S6XRS4C9Y9F6PK3` (was `deployment-01KZVRERP8G876BP5AQWB1B1QC`), machine v7 `started`, health checks passed, clean boot logs. Live probes: admin-verify no-auth → **401**; webhook missing signature → **401**; invalid signature → **401** (proves RAZORPAY_WEBHOOK_SECRET read by new build); `/metrics` → **200**. P6 (production payment-initiation E2E) explicitly NOT run — next.
- **P6 (PROD E2E — closing packet for blocker #1):** Two STEP-0 re-verifies hard-aborted — container ground-truth showed LIVE keys (`rzp_live_…`); after AG swapped to test-mode keys, verify #3 cleared (`rzp_test_`, 64-hex webhook secret, empty-tenant baseline payments=0/enrollments=0/pending=0). Seeded test student + `pending_payment` enrollment; `POST /v1/enrollments/:id/payments` → **200**, real order `order_TQDs9fOg9zHVy5` (₹2360, `rzp_test_` key in use). Browser checkout, test card 4111… → payment `pay_TQE0PKV72VHgPB` **captured** (order `paid`, amount_paid 236000). Webhook arrived **`23:21:39Z POST /v1/webhooks/razorpay → 200`** (114ms, signature verified); enrollment `pending_payment` → **`active`**; **`succeeded`** ledger row appended keyed by `pay_TQE0PKV72VHgPB`; original pending claim unchanged (append-only). Cleanup verified: 2 payments + enrollment + auth.users deleted (public.users cascaded), baseline re-checked exact match (0/0/0, orphan 0); all credential-bearing temp files removed. ⚠️ Standing pre-launch action item: production is deliberately on TEST-mode keys for this verification — restore LIVE keys + live-mode webhook (mode-scoped, separate) + one live smoke check before real launch.
- **Open item (monitored, not resolved):** remote-rewind on `academy-api`/`academy-platform` `origin/main` during AP-S8 — cause unknown; Founder confirmed no knowledge; logged as monitored per §3.5 push-cadence mitigation.
- **Note (AG-accepted, not an oversight):** `RAZORPAY_WEBHOOK_SECRET` is shared between test-mode and live-mode Razorpay webhooks (same `8661a2cd…` value, same endpoint URL). AG reviewed and explicitly accepted this — no shared data path exists between test and live traffic, so a cross-mode signed request would only fail downstream on a non-existent `order_id`, not corrupt state. Founder-accepted risk, not an oversight. Revisit if a second team member gains test-dashboard access, or before any security review.
- **P11 (VAULT-NOTE — curriculum canon, no backend impact):** P11 complete (4 commits: `d1ee551`, `2c3556a`, `01db2a6`, `1101342`) — 18 canon/delivery files corrected from stale MYLK-LIVE framing to founding-deployment/historical framing; Edu-OS added as case study material in G3 Case 2, T2.G2 Stage 5, and V2.4.1 Step 3. Register-A red line (no efficiency/token/ratio content) held throughout, verified via diff grep. Two items flagged, not yet actioned: (1) `V3.2.1-Delivery:178` "2 onboarding clients" needs reconciliation against Canonical-Facts §7.1 (0 active tenants); (2) `AG-Persona-Prompt-v2:150` stale MYLK-live line remains in `01_Canonical/` — requires a Strategy & Capital PROPOSAL packet (canon-write gate), not yet drafted.

---

## §7 — AP-S9 Session Log (2026-08-16, close)

### PRODUCTION (all verified against live Fly Mumbai deployment, not just dev)

- **P1:** Admin-verify payment route built, deployed, E2E proven (commit `b939881`).
- **P2–P3:** Razorpay blocker #1 discovery + env hygiene (config-only verdict).
- **P5C:** Build failure root-caused (dead `@academy/contracts` import — never existed in source) and fixed (commit `d9f3965`).
- **P5/P6:** Full production deploy + live Razorpay test-mode payment loop proven end-to-end (initiate → capture → webhook → activate → cleanup), zero residual data.
- **Live keys rotated in for verification, then deliberately rotated back to test-mode** — production currently runs TEST credentials; standing pre-launch action item to restore live keys + live webhook before real launch.

### CURRICULUM CONTENT INTEGRITY (P11, 5 commits: `d1ee551`, `2c3556a`, `01db2a6`, `1101342`, `a4f0626`)

- 18 canon/delivery files corrected: stale "MYLK Factory LIVE" present-tense claims → accurate historical/founding-deployment framing, across G0–G3, V2.4.1, T2.G2 case studies, and a full Layer B/C sweep.
- Edu-OS added as case study material (G3 Case 2 replacement, T2.G2 Stage 5 worked example, V2.4.1 Step 3 production-proof addition) — grounded strictly in verified Founding Thesis claims (abstention, DB-layer tenant refusal, append-only ledger), zero token/efficiency content per Register-A red line (Narrative-Doctrine-v0.1 §3), held throughout and verified by diff at every commit.
- Known remaining gap: `01_Canonical/Identity/AG-Persona-Prompt-v2.md:150` still has a stale MYLK-live line — outside engineering's canon-write authority, needs a PROPOSAL packet to Strategy & Capital (not yet drafted).

### CURRICULUM SEEDING (P8–P22, DEV DATABASE ONLY)

- P8–P9: discovery established curriculum was at 0% platform-readiness — no design mapping, 0/47 canon files renderer-ready, no seeding pipeline.
- Module=Tier, Lesson=session-guide design ruling made and validated.
- Tier 1 (P12–P17): all 10 sessions (S01–S10) built from real delivery guides + canon, seeded, verified. Assessment content (S10) deliberately EXCLUDED from the open lesson-content endpoint — Closed IP/Trade Secret, correctly not served to students on-demand.
- Tier 2 (P18–P22): all 15 sessions built. No delivery guides exist for Tier 2 (confirmed vault gap, DT-013 "Not Started") — sessions built directly from canon + Tier-2-expansion pairs, with disclosed compression (each session's internal 3-session architecture compressed to one external 180-min slot; excluded material logged per session, deferred to direct canon reference). S14/S15 (no canon chapter, process/logistics content) built from WS3.6.D1/D2/D4; WS3.6.D3 (Examiner Training/scoring rubric) deliberately EXCLUDED, same principle as Tier 1's S10.
- Provenance discipline: every session canon-only classified (no guide exists for Tier 2), verbatim-canon percentage 58.3%–73.9% across all 25 sessions. Framework-chapter sessions cluster 68–74% canon; S14/S15 (process/synthesis documents, not framework chapters) legitimately lower at 51.5%/58.3% — documented as an honest difference in source material shape, not a quality gap.
- Two real content defects caught and fixed: P15 (S01 `[INSTITUTION_SHORT_NAME]`), P22 (S14 `[Institution Name]`) — both template placeholders that leaked from shared source documents into seeded lesson content; full 25-session re-sweep confirmed no further instances.
- One factual correction made mid-build: P16 caught DPDPA's Tier 2 material teaching a "right to object" that does not exist in the actual 2023 statute; corrected to the real mechanism (consent withdrawal + grievance redressal) before seeding.

### KEY DECISIONS/RULINGS MADE THIS SESSION (for decision-log)

1. Module=Tier, Lesson=session-guide mapping (P9/AG) — chosen over pillar-based grouping; matches how students actually progress.
2. `lessons.frontmatter` jsonb column added (migration, P12) — Phase-1 architecture decision, computed at seed-time rather than re-parsed per request.
3. Assembly discipline: verbatim-first extraction, model answers as launch-stub text ("Your response has been recorded") per Lesson-Module-Architecture §9 Q1's own recommendation, never full model answers or marking schemes in student-facing content.
4. Hour1/Hour2/Hour3 compression pattern for Tier 2 (full framework in Hour 1, ONE case study chosen by the chapter's own internal cross-reference signal in Hour 2, capstone progression in Hour 3) — established P18, held through all 13 Tier 2 sessions.
5. `pillar` field = canon vertical ID (V1/V2/V3), verified per-chapter from actual frontmatter, never assumed from a prior session's value (caught and corrected an assumption-based error at P19).
6. S12/S13 pillar-vs-capstone-anchor distinction: canon frontmatter (V2) is the rendering source of truth; DT-00's V3 capstone-artefact classification is a separate programme-design axis, not a pillar override — both are correct, documented in-lesson.
7. `pillar: null` accepted for S14/S15 — genuinely cross-cutting process content, refusing to fabricate a false single-vertical precision.

### STANDING OPEN ITEMS (not resolved this session, carried forward)

- Production curriculum seeding — deliberate decision not yet made.
- Frontend lesson-player rendering verification (incl. null-pillar handling) — unconfirmed.
- Live Razorpay key restoration + live-mode webhook — pre-launch, not yet done.
- AG-Persona-Prompt-v2:150 PROPOSAL packet to Strategy — not yet drafted.
- V3.2.1-Delivery:178 "2 onboarding clients" vs Canonical-Facts reconciliation — not yet resolved.
- Remote-rewind flag (academy-api/academy-platform, AP-S8) — monitored, cause never identified, no recurrence since.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.6 | 2026-08-16 | AP-S9-VAULT-CLOSE: blocker #3 curriculum seeding 🔴 Open → 🟡 In Progress (full 25-session curriculum built/seeded/verified in DEV; production seeding + frontend lesson-player rendering + closed content gaps remain). §7 AP-S9 session-log close added (PRODUCTION, CURRICULUM CONTENT INTEGRITY, CURRICULUM SEEDING, KEY DECISIONS/RULINGS, STANDING OPEN ITEMS). §1 unchanged — production tenant still unseeded. | ctopod (Engineering) |
| v1.5 | 2026-08-16 | §6 addendum (append-only, AP-S9-P11-VAULT-NOTE): P11 complete — 4 commits (d1ee551, 2c3556a, 01db2a6, 1101342); 18 canon/delivery files corrected from stale MYLK-LIVE framing to founding-deployment/historical; Edu-OS added as case study material (G3 Case 2, T2.G2 Stage 5, V2.4.1 Step 3); Register-A red line held (verified via diff grep). Two items flagged, not yet actioned: V3.2.1-Delivery:178 "2 onboarding clients" reconciliation vs Canonical-Facts §7.1; AG-Persona-Prompt-v2:150 stale MYLK-live line (canon-write gate) — Strategy & Capital PROPOSAL packet not yet drafted. No backend/launch-path impact. | Chief Product Architect via AP-S9-P11 |
| v1.4 | 2026-08-16 | §6 addendum (append-only, AP-S9-VAULT-NOTE): RAZORPAY_WEBHOOK_SECRET shared between test- and live-mode Razorpay webhooks (same 8661a2cd… value, same endpoint URL). AG reviewed and explicitly accepted — no shared data path between test and live traffic; cross-mode signed request would only fail downstream on a non-existent order_id, not corrupt state. Founder-accepted risk, not an oversight. Revisit if a second team member gains test-dashboard access, or before any security review. | ctopod (Engineering) |
| v1.3 | 2026-08-16 | AP-S9 P6 (blocker #1 closed): full payment loop proven end-to-end in production — real test order (order_TQDs9fOg9zHVy5, ₹2360) → test-card capture (pay_TQE0PKV72VHgPB) → payment.captured webhook 200 signature-verified (23:21:39Z) → enrollment active → succeeded ledger row (append-only claim preserved); seeded data cleaned, baseline exact match, credential temp files removed. §1: payment activation path fully closed, curriculum remains sole hard blocker. §2 count 6→7 closed. ⚠️ Standing PRE-LAUNCH action item added: production deliberately on TEST-mode keys — restore LIVE keys + live-mode webhook + one live smoke check before real launch (blocker #1 closed ≠ launch-ready-as-is). | ctopod (Engineering) |
| v1.2 | 2026-08-16 | AP-S9 P5/P5C/P5-DEPLOY: tracker #5 closed — build failure reclassified from "non-blocking" to deploy-blocking (Aug 12→fix, proven by `fly deploy` failing at Docker `npm run build`), root-caused (dead `@academy/contracts` import — `ProfileUpdate` never existed in the shared contracts source, broken since 72dd443; metrics dynamic import missing `.js`), fixed in `d9f3965` (dependency dropped). Production deploy re-run succeeded (image `deployment-01M03QKYSF9S6XRS4C9Y9F6PK3`, machine v7 started, health passed, clean boot logs); live probes admin-verify no-auth 401 / webhook missing-sig 401 / invalid-sig 401 / `/metrics` 200; §6 session log extended P4→P5-DEPLOY; P6 production payment-initiation E2E explicitly not run. | ctopod (Engineering) |
| v1.1 | 2026-08-16 | AP-S9 update: blocker #2 closed (admin-verify route live, commit `b939881`, E2E 13/13; spec's `verified` wording confirmed stale — actual shared transition is `succeeded`); blocker #1 downgraded 🔴→🟡 in-progress (key id/secret set, webhook secret pending event-type confirmation AP-S9-P4; config-only, no engineering gap). §1 reprioritized — curriculum remains the single hard blocker; payment activation path now exists. §6 AP-S9 session log appended (P1–P4 + monitored remote-rewind open item). | ctopod (Engineering) |
| v1.0 | 2026-08-15 | Initial creation. AP-S8: consolidated 15-item backend blocker register (4 closed this session — module_progress endpoint, lesson-completion mechanism+navigation, retry-422 idempotency fix, production-tenant rubric gap) and 13/24 real frontend screen status (Auth through Certificate, all verified via live E2E with real backend writes), reconciled against the stale main Tech PMO register (v1.24, last updated 2026-08-13, predates AP-S7/AP-S8 and still shows 0% frontend green). Flags three canon corrections still owed: main register reconciliation, stale two-diverged-checkouts flag in PMO-academy-frontend-v1.0, and a proposed standing rule to push to origin at end of every packet (three code repos found this session with stale/unpushed remotes going back to Aug 12–13). | ctopod (Engineering) |
