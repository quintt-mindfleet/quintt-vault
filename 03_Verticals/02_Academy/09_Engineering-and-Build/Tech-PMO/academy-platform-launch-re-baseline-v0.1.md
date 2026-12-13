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
**external commitment from people waiting to pay and join**, that publishing the loaded curriculum is
**approved**, and that Razorpay is the standing payment vendor.

**Then, on 2026-12-12, the Founder rejected the reduced-release scope outright:** *"we need to complete
the full phases of development… we are not skipping anything and launching an unfinished product, just
because we are late to launch. You will never skip a phase just because we are delayed."*

**That ruling governs this document, and it overturns §2 and §5 below.** The four-screen first release
is withdrawn. Launch is Phase 10 (G4), after Phases 3 through 9 are built and accepted. What survives
from the earlier analysis is the work on **how we move**, not **what we ship**: vertical slices instead
of design-all-then-connect, one concern per dispatch, and evidence over claims. The time saved comes
from pace and from working in parallel where the plan allows — **never from dropping a phase.** Those three answers change the governing plan:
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

## 2. Launch scope — the full phase plan, nothing removed

**Ruled by the Founder, 2026-12-12.** Launch happens at **Phase 10 / G4**, after Phases 3, 4, 5, 6, 7,
8 and 9 are each built and accepted against their own done-when. **No phase is skipped, deferred or
merged to buy time.**

| Phase | Status | Done when | Founder decision needed first |
|---|---|---|---|
| 0 Restart foundation | Not accepted | Gate run on the consolidation branch | D-04 toolchain pin |
| 1 Content in the database | Accepted (D-31, D-23) | — | — |
| 2 Identity and access | Accepted (D-36) | — | — |
| **3 Learner experience** | **In progress** | Learner journey end to end, WCAG 2.2 AA recorded | O1, O2 (palette, leaf-green hex), O3 (mobile behaviour) |
| 4 Commercial and assessment | Frozen | Simulated payment and human-review paths tested; no automatic pass or certificate | **O6** (offer, terms, sandbox provider), **O7** (FQP placement) |
| 5 AI and support | Frozen | Denial and safe-stop tested, a denied request staying denied | **O5** (T17 persona charter and audience) |
| 6 Mac consolidation | Parked | Founder runs one command set; output compared with restart results | Mac access (O-2) |
| 7 AWS validation (G1) | Not started | Founder review of the working B2C build recorded | Explicit AWS authority; Phases 0–6 accepted |
| 8 B2B (G2) | Frozen | Founder review; cross-account and seat-privacy negative tests | D-604, D-647 holds in force |
| 9 Platform operations (G3) | Frozen | Founder review; negative scope tests per role | — |
| 10 Production and launch (G4) | Not started | The separate Founder launch decision recorded | **Production, data and DNS authority for T56** |

**Four decisions block phases from starting.** They are named O5, O6, O7 and the O1–O3 token set, and
they are all Founder decisions. **They are now on the critical path** — a phase cannot begin without
its decision, so time spent not deciding is time added to the end. O5 (persona charter and audience)
gates all of Phase 5. O6 (offer, terms, sandbox provider) gates all of Phase 4. O7 (FQP placement)
gates T28 inside Phase 4.

**Razorpay does not bypass Phase 4 (D-50).** The vendor is agreed, and the pre-restart platform already
ran `POST /v1/enrollments/:id/payments` and `POST /v1/webhooks/razorpay`. Phase 4 nonetheless requires
*simulated* payment paths tested first, with live charging out of scope, because that is the phase's
rule. Live charging returns at Phase 10 cutover, not at Phase 4 sign-off.

## 3. Critical path — to Phase 10, not to a reduced release

Ordered. Each line is a gate that must be closed by evidence, not by a claim.

| # | Gate | Blocks | Evidence that closes it |
|---|---|---|---|
| 1 | **Finish Phase 3** — S04 to S16 in sequence, live data, WCAG 2.2 AA | Phase 4 entry | Sentry-by-sentry screenshots plus a keyboard-only run; each screen renders real data |
| 2 | **Publish the curriculum** (approved; D-46) | Any learner, in any phase | Publish run: N rows published, none refused by the 0019 trigger; ledger re-run recorded |
| 3 | **O1–O3 decided** — palette, leaf-green hex, mobile behaviour | Phase 3 final tokens | Founder decision recorded |
| 4 | **O6, O7 decided** — offer, terms, sandbox provider; FQP placement | Phase 4 entry, T28 | Founder decisions recorded |
| 5 | **Phase 4 accepted** — simulated payment, entitlements, expiry, assessment paths | Phase 7–10 | Simulated payment and human-review tests; no automatic pass or certificate |
| 6 | **O5 decided** — persona charter and audience | Phase 5 entry | Founder decision recorded |
| 7 | **Phase 5 accepted** — denial and safe-stop | Phase 10 | A denied request stays denied after a later re-check |
| 8 | ~~Phase 6~~ — **replaced by a clean-state migration reproduction** | **Phase 7 entry** | Migrations and seeds run from a clean database; row counts match the restart results |
| 9 | **Phase 7 (G1)** — AWS validation on synthetic data; entry is Phases 0–5 plus the clean-state reproduction | Phase 8 | Founder review of the working B2C build recorded; AWS authority |
| 10 | **Phase 8 (G2)** — B2B | Phase 9–10 | Founder review; cross-account and seat-privacy negative tests |
| 11 | **Phase 9 (G3)** — platform operations | Phase 10 | Founder review; negative scope tests per role |
| 12 | **Durability proven** — backup retention and one performed restore | Phase 10, T58 | Restore output on a disposable target, dated |
| 13 | **Phase 10 (G4)** — production tests, cutover, monitoring | **Launch** | Founder's recorded launch decision; production, data and DNS authority for T56 |

**The gate that had never run is now resolved (D-52).** Phase 6 is void because its premise dissolved.
What remains from it, and still matters, is **reproducibility**: the committed migrations and seeds must
run from a clean database and produce the same row counts the restart recorded. That is now a Phase 7
entry condition rather than a separate phase, and it should be run before AWS work begins.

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

## 5. What this changes about pace

**Nothing is dropped.** The saving comes from three places, none of which removes a phase.

**5.1 Sequential screens, not batches.** Design and connect one screen at a time. A screen is not
accepted until it renders live data. This is why S04 stalled for seven dispatches: it was briefed as a
batch of changes rather than one verified step.

**5.2 One concern per dispatch.** Every dispatch has exactly one deciding number or screenshot. Large
multi-step dispatches invite the executor to iterate indefinitely, which is what cost a day and $10 on
191D/191E.

**5.3 Parallelism inside the plan, where it is safe.** The plan is largely sequential because later
phases depend on earlier ones, but four things can run in parallel with Phase 3 and each removes
weeks from the end:

| Parallel track | Depends on | Why it can start now |
|---|---|---|
| **O5, O6, O7 and O1–O3 decided** | Founder only | These are decisions, not builds. They gate Phases 4 and 5 at their entry, so deciding now costs nothing and unblocks later |
| **Backups and a tested restore** | Engineering | Phase 10 requires recovery exercises (T58); doing the first restore drill now means it is proven when it is needed |
| **DKIM and auth email deliverability** | Engineering | Recorded as not started (F-06). Needed by real learners at Phase 10, and testable long before |
| ~~Phase 6 consolidation~~ | — | **Void (D-52).** The slot it freed goes to a clean-state migration reproduction, which is the one part of it that still earns its place |

**What is explicitly *not* a time saving:** shipping with a phase unbuilt, taking real payments before
Phase 10 cutover, or launching on unverified infrastructure. Those convert a delay into a defect.

## 5.5 Format of a dispatch — one block, nothing else

**Founder requirement, 2026-12-12:** conversation and instruction must be visually separated, because a
dispatch buried in prose is unclear to relay and easy to half-copy.

Every dispatch follows this shape, without exception:

1. **A one-line label** naming the dispatch number and its single concern.
2. **Exactly one fenced block.** Everything the executor needs — goal, the edits, the verification
   command, the stop rule and the result format — lives inside it. **Nothing outside the block is an
   instruction.**
3. **At most two sentences after the block**, and only to say what happens next.
4. **No analysis, no reasoning, no alternatives inside the block.** Reasoning belongs in the
   conversation, above the block, or in a separate message.

**Why.** The executor has no context beyond what it is given, and a dispatch that mixes argument with
instruction invites it to satisfy the argument instead of the instruction. 191D failed this way: seven
steps, a restructure and a verification suite in one message, and the executor iterated for hours
because it could not tell when it was done. **A dispatch should be short enough to read in one screen and
specific enough that "done" is a single checkable fact.**

## 5.4 Payment, given the no-skip ruling

**The question changed.** With no phase skipped, payment is no longer a scope choice between "invoice
now" and "checkout later" — Phase 4 builds the commercial chain and Phase 10 turns it on. Razorpay is
the vendor, and this is settled precedent rather than a new decision (D-50):

- `POST /v1/enrollments/:id/payments` creates the order, server re-priced and coupon-aware
- `POST /v1/webhooks/razorpay` verifies the HMAC and is idempotent on `provider_reference`
- The pilot blueprint records the whole path as sound, including webhook amount match and coupon
  redemption

**Three things must be true before Phase 4 can be called accepted:**

1. **Simulated first.** Phase 4's done-when is *simulated* payment paths tested, with live charging out
   of scope. Restoring the parked routes does not change that; live charging belongs to Phase 10.
2. **O6 decided.** Phase 4 cannot enter without the offer, terms and sandbox provider settled. This is
   the single largest schedule exposure in the plan, because it gates an entire phase and it is a
   decision, not a build.
3. **The coupon zero-net defect fixed.** Blueprint item A1: a coupon whose quote is null or net ≤ 0 must
   return 422 `COUPON_NOT_APPLICABLE`. On a discounted paid launch, leaving this open ships a revenue
   defect at cutover.

**Invoice-paid sponsored seats remain a real commercial path** — the blueprint prices them at INR
3,500–5,000, paid outside Razorpay — and that is a sales mechanism, not a shortcut around Phase 4.

## 6. What is still unknown, and needed

| # | Unknown | Why it matters |
|---|---|---|
| L1 | **The date promised to the waiting cohort** | Still not in the vault. With a full-phase launch, the honest answer to those people is a date derived from §3 — and it will be later than they were told. That conversation is unavoidable and better held once, with a plan, than again as an excuse |
| L2 | **O1–O3, O5, O6, O7** | Five Founder decisions gate Phases 3, 4 and 5 at their entry. Undecided means the phase cannot start, so each day undecided is a day added at the end |
| ~~L3~~ | **Answered 2026-12-12 (D-52): Phase 6 is void**, so O-2 closes. Phase 7 entry is now Phases 0–5 plus a clean-state migration reproduction | Unblocks the G1 chain |
| L4 | **AWS authority** | Phase 7's entry requires explicit authority, and Phase 10 needs production, data and DNS authority for T56 |
| L5 | Whether the Academy schema and data live on the RDS instance, and its backup retention | Presumed, not evidenced (D-48) |

**L2 and L3 are the two that cost the most and are the cheapest to close.** Neither is engineering work.

## 7. Phase 3 definition of done — amended, consistent with the no-skip ruling

> **Phase 3 — Learner experience.** Done when the learner journey (S04 discovery through S16 onboarding)
> runs end to end **on the live API against published curriculum**, with learner accounts synthetic,
> lesson completion persisted, and WCAG 2.2 AA checks recorded, using final tokens from O1–O3.

This replaces "learner journey tested end to end on synthetic accounts", which permitted fixtures
throughout and did not require anything to persist. It **narrows nothing** — it requires more than the
original text did, which is consistent with building every phase rather than trimming one.

## 8. What this document is not

It is not a schedule. It records the ruling, the gates and the order, and it names what must be
decided. A defensible date requires L2 and L3 closed and an estimate for the remaining phases; until
then any date is a guess dressed as a commitment, and this vault has already lost one plan to
plausible-sounding values that were never true.

## Sources

The Founder's three answers of 2026-12-12; [[academy-tech-pmo-restart-phase-plan-v1.0|the restart phase
plan]]; [[academy-tech-pmo-restart-status-and-log-v0.1|the status log]] (D-16 publish gate, D-25
content counts, D-31/D-36 phase acceptances); [[academy-platform-completion-tracker|the completion
tracker]] (database tier, no backups, A-01, F-03, F-06); and the route inventory in the Platform
repository.

## Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.6 | 2026-12-12 | Added §5.5: every dispatch is one labelled block containing all instructions; nothing outside the block is an instruction; no reasoning inside it. | Founder, chat 2026-12-12. |
| v0.5 | 2026-12-12 | D-52: Phase 6 void, its premise dissolved; Phase 7 entry amended to Phases 0–5 plus a clean-state migration reproduction. D-53: Razorpay is B2C only, B2B invoiced, recorded for Phase 4. | Founder, chat 2026-12-12. |
| v0.4 | 2026-12-12 | **Founder rejected the reduced-release scope: no phase is skipped; launch is Phase 10 (G4).** §2 rewritten to the full phase plan with each phase's done-when and blocking decision; §5 rewritten from a stop-list to pace, with four safe parallel tracks. The four-screen release is withdrawn. Vertical slices and one-concern-per-dispatch survive as pace discipline, not as scope reduction. | Founder, chat 2026-12-12. |
| v0.3 | 2026-12-12 | D-50: Razorpay is the standing vendor and route B is a restoration, not an invention; adds the invoice-paid sponsored-seat precedent and the coupon zero-net defect to §5.1. Recommendation unchanged. | Founder, chat 2026-12-12. |
| v0.2 | 2026-12-12 | Corrected §4: the database is AWS RDS, not a free tier (D-48); the gate is now backup retention and a tested restore, plus DKIM. Added §5.1: a paid launch does not fit four screens, and three routes are put to the Founder (D-49). | Founder corrections, chat 2026-12-12. |
| v0.1 | 2026-12-12 | Created after the Founder's answers: external commitment, four-screen first release, publish approved. Records the vertical-slice change, the critical path, the free-tier/no-backup risk as a spend decision, the stop-list, and a proposed Phase 3 amendment. | Arena 1 prepared. Founder approval of the strategy, the scope change and the infrastructure option is required. |
