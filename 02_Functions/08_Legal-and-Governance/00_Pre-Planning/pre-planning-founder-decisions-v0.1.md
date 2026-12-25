---
title: "Pre-planning — Founder Decisions, Legal and Commercial"
type: pre-planning-note
status: living
version: v0.1
last_updated: 2026-12-24
review_cycle: 90d
review_owner: legalpod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [dpdp-rules, counsel-opinion, instrument-change]
owner: Anand Ganesan (Founder & MD)
function: 08_Legal-and-Governance
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - legalpod
  - masterpod
vault_path: "Quintuple-KB/02_Functions/08_Legal-and-Governance/00_Pre-Planning/pre-planning-founder-decisions-v0.1.md"
tags: [legal, decisions, dpdp, stage-0, founder]
---

> **PRE-PLANNING INPUT. NOT DOCTRINE, AND NOT RATIFIED.** These five positions were drafted so that 06 could name what it is waiting for. They are recommendations with consequences attached, written for 08's planning session. Nothing here has been decided, and no instrument may be built on it until the Founder answers the record at the end of the document.

# Pre-planning — Founder Decisions, Legal and Commercial

**Five decisions. They stand between this company and its first rupee.** Each is a position that legalpod cannot choose, salespod cannot improvise, and a counterparty will test.

Every option below carries a consequence rather than a preference. The recommendation is mine and is marked as such — a recommendation is not a decision, and nothing in this document has been applied to an instrument.

**A disclaimer that is itself a position:** this is not legal advice. Two of these five — data responsibility and minors — should be confirmed by counsel before the first institutional instrument is signed. Counsel does not exist yet; that gap is recorded in the instruments register.

---

## D-01 — Who is responsible for student data

**The question.** When a college sends us a roster, are we a processor acting on the institution's instruction, or a fiduciary responsible for the data in our own right?

| Option | What it means | Consequence |
|---|---|---|
| **A — Institution is fiduciary, we are processor** | The college collects consent, defines purpose, and answers to the student. We process under written instruction and delete on termination | Matches how the product actually works: they hold the parent and student relationship, we hold a platform. Caps our exposure to our own acts |
| **B — We are fiduciary** | We collect consent, define purpose, and answer to the regulator directly | We become liable for consent we never collected, in a relationship we do not own. Requires consent machinery, a grievance officer, and a much larger compliance surface |
| **C — Joint** | Both responsible | Every regulator question becomes a negotiation with the counterparty mid-incident |

**Recommendation: A.** It is the truthful description of the architecture, and DPDP's own language supports it — the institution is the Data Fiduciary, we are a Data Processor.

**This is not free.** Option A means the college must obtain and hold verifiable parental consent for any student under eighteen, and we must be able to show that we did not process beyond instruction. That evidence obligation lands on the platform, which is the governance-first argument in operational form.

**Blocks:** the DPDP addendum (instrument 5), every college MoU, the privacy notice.
**Nothing can be signed institutionally until this is decided.**

---

## D-02 — The refund position

**The question.** What happens when someone pays and then wants out?

| Option | B2C | Institutional | Consequence |
|---|---|---|---|
| **A — Cooling-off then no refund** | Full refund within 7 days of payment if no module has been completed; none after | Second tranche refunded if the cohort never starts; first tranche non-refundable once curriculum onboarding begins | Simple to administer, protects cash, defensible at ₹17,500. Risk: a determined buyer disputes the boundary "module completed" |
| **B — Pro-rata by modules completed** | Refund proportional to unstarted modules | Same, by cohort session | Fairer on paper, and an accounting exercise every time. At our volume, that is hours per case |
| **C — No refunds** | None | None | Cheapest to run, hardest to sell, and invites chargebacks that cost more than the refund |

**Recommendation: A**, with one addition — a single rescheduling right inside twelve months, which costs nothing and removes most of the anger that produces a refund request.

**Why not C:** a ₹17,500 purchase with no refund path is the shape of a complaint, and consumer-protection exposure on a digital course is not where a cash-poor company should be experimenting.

**Blocks:** enrolment terms (instrument 3), college MoU clause 9, organisation contract.

---

## D-03 — The liability cap

**The question.** What is the most we can be made to pay if something goes wrong?

| Option | Form | Consequence |
|---|---|---|
| **A — Cap at fees paid** | Total fees paid under the instrument in the preceding 12 months, with carve-outs for DPDP breach and IP indemnity at 2× | Negotiable, standard, and the version an institutional legal team expects to see |
| **B — Cap at a fixed rupee figure** | e.g. ₹10,00,000 regardless of contract size | Simple, and arbitrary: a ₹2,25,000 pilot carrying a ₹10,00,000 cap is worse for us than option A |
| **C — Uncapped** | No cap | Uninsurable, indefensible, and it will be refused by any counsel we eventually hire |

**Recommendation: A**, with the two carve-outs named explicitly, and a hard rule: **never sign an uncapped instrument, at any deal size, for any buyer.** A ₹2,25,000 pilot is not worth an unlimited exposure against a college's data.

**Blocks:** college MoU, organisation contract, DPDP addendum, instructor agreement.

---

## D-04 — Students under eighteen

**The question.** DPDP requires **verifiable parental consent** for children and forbids behavioural monitoring and targeted advertising at them. Do we accept under-18 learners, and if so who carries the consent?

| Option | What it means | Consequence |
|---|---|---|
| **A — B2C is 18+, institutional may include minors via the institution** | Age attestation at B2C enrolment; for college cohorts the institution obtains verifiable parental consent as fiduciary | Moves the consent machinery to the party that has the parent relationship. Keeps our B2C surface simple |
| **B — B2C accepts 16+ with guardianship proof** | We build a consent-verification flow | Real engineering, a support burden, and a data category we do not need for a first revenue cohort |
| **C — No under-18s anywhere** | Colleges must restrict cohorts to 18+ | Cuts out a large part of the college market, where second and third-year students are frequently seventeen |

**Recommendation: A.** It keeps the product honest to both markets: colleges educate minors and already hold the parental relationship; our B2C funnel is adults.

**The product consequence, which is a real one:** if any feature profiles individual learners — adaptive sequencing, risk scoring, engagement nudges — it must be **disabled or degraded for under-18s**, because profiling is the thing the Act restricts. That is an engineering requirement flowing from a legal position, and it should be raised with the Academy before a college cohort contains minors.

**Blocks:** privacy notice, DPDP addendum, college MoU clause 6, and the B2C age gate.

---

## D-05 — The payment provider

**The question.** Which instrument turns a waitlist reply into cash? Nothing can be collected until this exists.

| Candidate | Why it is on the list | What must be verified, not assumed |
|---|---|---|
| **Razorpay** | Indian entity, UPI-first, invoicing support, webhooks | Per-transaction rate, settlement timing, GST invoice adequacy, refund flow |
| **Cashfree** | Indian entity, UPI and payouts | Same, plus whether invoice generation is native or exported |
| **Instamojo** | Simple links, low setup effort | Whether it supports the GST fields cfopod needs |

**Recommendation: run a thirty-minute setup test on Razorpay and Cashfree, and choose on five criteria** — UPI and cards · GST-compliant invoice or an export that reaches cfopod without hand-keying · webhooks or an export that updates the register · a refund path a human can execute · an Indian entity carrying the PCI obligation.

**The rule that decides it:** the provider must let finance reconcile without a spreadsheet built by hand. Cost is a consideration, not the criterion.

**No spend without your approval**, including setup fees, and no commitment beyond month-to-month.

**Blocks:** Stage 0 entirely. No provider, no payment link, no revenue, no matter how many decisions are made above.

---

## The decision record

Fill the right-hand column with one line each. Nothing else is needed.

| # | Decision | Answer | Date | Applied to |
|---|---|---|---|---|
| D-01 | Data responsibility | _open_ | | DPDP addendum, MoU clause 6 |
| D-02 | Refund position | _open_ | | Enrolment terms, MoU clause 9 |
| D-03 | Liability cap | _open_ | | All institutional instruments |
| D-04 | Minors | _open_ | | Privacy notice, addendum, age gate |
| D-05 | Payment provider | _open_ | | Stage 0 |

**How to answer.** One line per decision is enough: *"D-01 A, D-02 A + 12-month reschedule, D-03 A, D-04 A, D-05: run the test."* Anything you amend, amend in the sentence — the record takes the amendment, not the recommendation.

## What the sequence unlocks

```
D-05 alone            → a payment link is possible, but terms are missing, so nothing may go live
D-02 + D-05           → enrolment terms drafter can finish → Stage 0 closes → first revenue
D-01 + D-04           → DPDP addendum and privacy notice → institutional paper can be drafted
D-03                  → college and organisation instruments become signable
All five              → four instruments drafted, reviewed, and executable in one working week
```

**The cost of deferral, stated plainly.** Every week these stay open is a week the waitlist cannot pay. There is no engineering, content, or pricing work that substitutes for it.

## Agent specification

**Authority tier:** T1 only.

| Element | Definition |
|---|---|
| **Trigger** | A decision recorded · a counsel opinion received · a DPDP development |
| **Inputs** | This record, the instruments register, the pricing register |
| **Output** | Instruments drafted against the decided position · a clause checklist · flags where a draft departs from a decided position |
| **Refusal conditions** | Will not select an option · will not treat silence as agreement · will not draft a clause that contradicts a recorded position · will not represent this document as legal advice |
| **Escalation** | Any question needing counsel · any counterparty proposing a different position · any decision the Founder wants to revisit |

## Change log

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-12-24 | Created. Five positions with options, consequences and recommendations; the dependency sequence from decision to first revenue; an empty decision record. |

