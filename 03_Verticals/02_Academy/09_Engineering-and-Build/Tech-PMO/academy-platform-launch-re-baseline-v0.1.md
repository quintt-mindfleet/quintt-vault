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
**external commitment**, that the first release is the **four screens the API already supports**, and
that publishing the loaded curriculum is **approved**. Those three answers change the governing plan:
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

## 4. The risk that outranks the schedule

The vault records the current database as **"Mumbai, Supabase Free/Nano, no backups"**, with
Supabase Pro deferred ("No funds yet", A-01) and the backup-and-restore drill **not started** (F-03,
needs Pro for managed backups).

**An external commitment with real learners on a free-tier database with no backups is not a schedule
risk; it is a data-loss risk.** Learner accounts and their progress would exist only in that instance.
If it fails, there is nothing to restore, and the learners who were told to use it have lost their
records. The same entry records auth email deliverability and DKIM as **not started** (F-06), which
affects verification emails a real learner must receive.

This is a spend decision, which makes it the Founder's, not mine. Three options, and I have a
recommendation:

| Option | Effect | Cost |
|---|---|---|
| **A — Supabase Pro before any real learner** *(recommended)* | Managed backups, restore drill becomes possible, higher limits | Monthly subscription |
| **B — Ship on free tier with manual dumps before every write** | No managed restore; recovery depends on the last dump being recent and tested | Staff time, and a real recovery gap |
| **C — Defer real learners; launch to a controlled pilot only** | No external users until the database is paid for | Moves the external date |

**I recommend A.** An external commitment makes "no backups" unacceptable, and it is the cheapest of
the three in the only currency that matters here — a lost cohort's trust.

## 5. What we stop doing

To protect the critical path, design work pauses on everything without a live route: S07, S08, S09,
S10, S11, S12, S13–S14, S15, S16, B2B, the platform screens, and commercial. Their studies are
approved and recorded in
[[academy-frontend-screen-build-plan-and-study-register-v0.1|the screen build plan]]; they resume in
release 2, after the endpoints exist.

**This is the actual time saving.** Not designing faster — designing less, until something real works.

## 6. What is still unknown, and needed

| # | Unknown | Why it matters |
|---|---|---|
| L1 | **Who the external commitment is, and the exact date** | The plan cannot be sequenced backwards without it. "External" is recorded; the counterparty and date are not |
| L2 | Whether the launch is public or an invited cohort | Changes the risk profile of §4 and the onboarding need |
| L3 | Paid or free at launch | Phase 4 commercial is frozen; if launch must take payment, the critical path grows substantially |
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
| v0.1 | 2026-12-12 | Created after the Founder's answers: external commitment, four-screen first release, publish approved. Records the vertical-slice change, the critical path, the free-tier/no-backup risk as a spend decision, the stop-list, and a proposed Phase 3 amendment. | Arena 1 prepared. Founder approval of the strategy, the scope change and the infrastructure option is required. |
