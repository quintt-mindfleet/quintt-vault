---
title: "Academy Platform — Launch Re-baseline: Vertical Slices and First-Release Scope"
type: decision-record
doc_kind: launch-plan
status: draft
version: v0.1
date: 2026-12-12
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, launch, plan, scope, vertical-slice, phase-3, risk]
---

# Launch re-baseline: vertical slices and first-release scope (v0.1)

**Why this exists.** The Founder recorded on 2026-12-12 that the 5 December date was an
**external commitment from people waiting to pay and join**, that the first release is the **four
screens the API already supports**, and that publishing the loaded curriculum is **approved**. Those three answers change the governing plan:
[[academy-tech-pmo-restart-phase-plan-v1.0|the restart phase plan]] sequences design by phase and defers
all live data until Phase 7. This document records the change, the critical path, and the risks that
are now business decisions rather than technical ones.

**This is a proposal for Founder approval, not an approved plan.** Where it contradicts the restart
plan, it says so explicitly. Nothing here authorises a deployment, a database write or a launch.

---

## 1. The strategy change

**Was:** design every screen on fixtures, then connect the API once in a later phase.

**Becomes:** **one vertical slice per screen** — design, connect the live API, verify with real data,
approve, then the next screen. No batch of designs followed by a batch of connections.

**Why.** S04 alone consumed seven dispatches without reaching a finished screen. That was not caused
by the API being deferred; it was caused by dispatches that bundled restructuring, redesign and seven
verification steps into one instruction. Connecting the API would not have shortened it. What shortens
it is **one concern per dispatch, verified before the next**, and a screen is not "designed" until it
reads live data.

**The honest cost.** Phase 3's definition of done ("learner journey tested end to end on synthetic
accounts") becomes "on the live API with published curriculum and synthetic learner accounts". That is
a scope change to an accepted phase and needs the Founder's approval, recorded as a decision. Phases 4
and 5 (commercial, AI and support) stay frozen; they are release 2.

## 2. First release — the four screens, and why these four

The learner journey that already has live routes:

| Screen | Live route | State |
|---|---|---|
| **S04 Programmes** | `GET /v1/programmes`, `GET /v1/preview`, `GET /v1/entitlements` | Routes exist |
| **S05 My learning** | `GET /v1/progress` | Route exists |
| **S06 Lesson list** | `GET /v1/direct/programmes/:programme/lessons` | Route exists |
| **S06 Lesson + progress** | `GET /v1/lessons/:id`, `POST /v1/lessons/:id/progress` | Routes exist; **progress persists** |

**This is the product.** A learner finds a programme, opens a real lesson from the approved curriculum,
completes it, and the completion is saved. Everything else is release 2.

**Explicitly out of first release** — because the routes do not exist, not because the design is
unfinished:

| Out | Blocking fact |
|---|---|
| S07 Ask Lumi | Tutor chat has no route; `tutor.allowed` is false |
| S08 Practice | No practice route |
| S11 Results, feedback, certificates | No results or certificate route |
| C01–C03 commercial | Phase 4 frozen; payment provider not approved |
| S09, S10 assessment and review | No submission or review route |
| S12 Orbi, S13–S14 account | Support and account routes exist in part; not needed for a lesson |
| B2B, platform users | Phases 8 and 9 frozen |
| S01 login, S02 verification, S16 onboarding | Auth exists; onboarding and verification flows are Phase 3 UI and can follow the four screens |

## 3. Critical path

Ordered. Each step is a single concern with one deciding piece of evidence.

| # | Step | Blocks | Evidence that closes it |
|---|---|---|---|
| 1 | Finish S04 composition (CSS only, dispatch 191F) | S04, then S05 | Screenshot with title inside the container, no empty band |
| 2 | **Publish the curriculum** (approved 2026-12-12) | Any learner seeing a lesson | Publish run output: N rows published, 0 refused by the 0019 trigger; ledger re-run recorded |
| 3 | Connect S04 to `/v1/programmes`, `/v1/preview`, `/v1/entitlements` | S04 approval | Screenshot showing real programme names, not `Example programme A` |
| 4 | S05 in working density, connected to `/v1/progress` | S05 approval | Real progress counts from the database |
| 5 | S06 lesson list, connected to the direct lessons route | S06 | Real lesson titles listed in order |
| 6 | S06 lesson body and `POST /v1/lessons/:id/progress` | The core loop | Complete a lesson; reload; progress persists |
| 7 | WCAG 2.2 AA pass on the four screens | Launch | Measured ratios, keyboard-only run, reduced-motion check |
| 8 | **Infrastructure decision** (see §4) | Any real learner | Founder decision recorded |
| 9 | Deployment and domain | Launch | Live URL serving the four screens against the hosted database |
| 10 | **G4 launch decision** | Launch | Founder's recorded decision |

**Steps 2 and 8 are the two that are not design work, and they are the ones most likely to move the
date.**

## 4. The risk that outranks the schedule — corrected 2026-12-12

**Correction (D-48).** This section originally described the database as a Supabase free tier with no
backups. The Founder corrected that on 2026-12-12: **AWS RDS is in place**, not a free tier. The
free-tier line came from the completion tracker's Day-0 facts dated 2026-10-16 and is superseded as a
description of the current database.

**What is now the gate.** Not the tier, but three facts that are presumed and not evidenced:

| # | Unverified fact | Consequence if absent |
|---|---|---|
| 1 | That the Academy schema **and its data** live on the RDS instance, rather than RDS serving other databases while the Academy remains elsewhere | We would be launching real learners onto the instance we think is unused |
| 2 | Backup retention on that instance | Point-in-time recovery may not extend far enough to matter |
| 3 | That a restore has **actually been performed**, and when | A backup that has never been restored is a hope, not a backup |

The third is the one people skip and the one that fails. A restore drill on a disposable target, once,
before launch, removes this risk almost entirely.

**Also still open from the tracker:** auth email deliverability and DKIM for `quintt.co.in` are
recorded as **not started** (F-06). With a paid, external cohort that is a hard blocker: a learner who
never receives a verification email cannot join, and cannot pay.

**A note on why this matters more than the date.** The Founder's concern is that the launch keeps
slipping and excuses are being given to people who are waiting to pay. That is a real cost. But
launching a paid product whose database has never been restored, and whose email may not arrive, would
convert a delay into a refund event — and would cost far more credibility than a further delay
explained honestly.

## 5. What we stop doing

To protect the critical path, design work pauses on everything without a live route: S07, S08, S09,
S10, S11, S12, S13–S14, S15, S16, B2B, the platform screens, and commercial. Their studies are
approved and recorded in
[[academy-frontend-screen-build-plan-and-study-register-v0.1|the screen build plan]]; they resume in
release 2, after the endpoints exist.

**This is the actual time saving.** Not designing faster — designing less, until something real works.

## 5.1 The paid-launch conflict — the largest open question

**D-49.** The Founder confirmed on 2026-12-12 that the launch is **paid**, and that the people waiting
are ready to pay and join. That does not fit the four-screen first release: **S04, S05 and S06 contain
no payment path.**

Commercial work sits in Phase 4, which is frozen, with no payment provider approved (O6 open). So
"paid launch" and "four screens" cannot both be true without one of three routes:

| Route | What it needs | Effect on the date |
|---|---|---|
| **A — Out-of-band payment** *(recommended for this date)* | An invoice or transfer, and a manual step to grant access after payment clears. No payment code. | Keeps the four-screen critical path. Payment is real; the software does not take it. |
| **B — Add C01–C03 to first release** | Unfreeze Phase 4, approve a payment provider, build checkout, simulated-to-live payment evidence, entitlements, expiry and the three route sets | Adds weeks, not days |
| **C — Invite-only paid cohort** | Payment outside the product, enrolment by invitation, access provisioned per learner | Keeps scope; least automation |

**Update 2026-12-12 (D-50).** Razorpay is the standing vendor and is evidenced in the pre-restart
platform: `POST /v1/enrollments/:id/payments` creates an order, `POST /v1/webhooks/razorpay` verifies
the HMAC and is idempotent on `provider_reference`, and the pilot blueprint records the same path
working. So route B is **not new invention** — it is restoring a path the product already had.

That helps, but it does not make B cheap. The restart phase plan still places checkout in Phase 4,
frozen, with live charging out of scope, and the current route inventory does not include the payment
routes. Restoring them means unfreezing Phase 4, re-constituting the commercial chain, and testing it
with real money. **It is a known path, not a short one.**

Two facts from the blueprint that bear on a paid launch:

- **A house precedent for route A already exists.** Sponsored seats are priced INR 3,500–5,000 and
  "invoiced, paid outside Razorpay". Invoice-and-grant is not improvisation; it is how sponsored seats
  have been sold.
- **The coupon zero-net defect (blueprint A1) is a launch risk.** If a coupon's quote is null or net
  ≤ 0, the API must return 422 `COUPON_NOT_APPLICABLE`. If the first offer includes a discount and this
  is not fixed, the paid launch ships a revenue defect on day one.

**Arena 1's recommendation stands: A now, B in release 2.** A paying learner can be onboarded honestly with an
invoice and a manual grant. Building checkout before a single lesson has ever run live is the same
mistake as designing nineteen screens before touching a database — and it is the mistake this
re-baseline exists to stop.

**What A requires that does not exist yet:** a documented manual access-grant procedure, and an
entitlement that can be set by hand. `PATCH /v1/entitlements` is not in the route inventory, so even
route A needs either that endpoint or a database write under the D-17 gate. That is a small piece of
Platform work, and it should be estimated before the date is promised to anyone.

## 6. What is still unknown, and needed

| # | Unknown | Why it matters |
|---|---|---|
| L1 | **The exact date promised to the waiting cohort** | "External, people ready to pay" is now recorded. The specific date is still not in the vault, so the plan cannot be sequenced backwards from it |
| L2 | Whether the launch is public or an invited cohort | Changes the risk profile of §4 and the onboarding need |
| ~~L3~~ | **Answered 2026-12-12: paid launch.** See §5.1 — commercial flows are now on the critical path and need a route decision | Requires D-49 resolution |
| L4 | Whether AWS validation (Phase 7) is required before this launch | The restart plan puts live data behind Phase 7 |

## 7. Proposed amendment to Phase 3

> **Phase 3 — Learner experience.** Done when the four first-release screens (S04, S05, S06 lesson list,
> S06 lesson body) run end to end **on the live API against published curriculum**, with learner
> accounts synthetic, lesson completion persisted, and WCAG 2.2 AA checks recorded. Everything else in
> the learner journey is release 2.

This replaces "learner journey tested end to end on synthetic accounts", which permitted fixtures
throughout and did not require anything to persist.

## Sources

The Founder's three answers of 2026-12-12; [[academy-tech-pmo-restart-phase-plan-v1.0|the restart phase
plan]]; [[academy-tech-pmo-restart-status-and-log-v0.1|the status log]] (D-16 publish gate, D-25
content counts, D-31/D-36 phase acceptances); [[academy-platform-completion-tracker|the completion
tracker]] (database tier, no backups, A-01, F-03, F-06); and the route inventory in the Platform
repository.

## Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.3 | 2026-12-12 | D-50: Razorpay is the standing vendor and route B is a restoration, not an invention; adds the invoice-paid sponsored-seat precedent and the coupon zero-net defect to §5.1. Recommendation unchanged. | Founder, chat 2026-12-12. |
| v0.2 | 2026-12-12 | Corrected §4: the database is AWS RDS, not a free tier (D-48); the gate is now backup retention and a tested restore, plus DKIM. Added §5.1: a paid launch does not fit four screens, and three routes are put to the Founder (D-49). | Founder corrections, chat 2026-12-12. |
| v0.1 | 2026-12-12 | Created after the Founder's answers: external commitment, four-screen first release, publish approved. Records the vertical-slice change, the critical path, the free-tier/no-backup risk as a spend decision, the stop-list, and a proposed Phase 3 amendment. | Arena 1 prepared. Founder approval of the strategy, the scope change and the infrastructure option is required. |
