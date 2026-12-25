---
title: "Decision Record — Legal and Commercial Positions"
type: decision-log
status: draft
version: v1.6
last_updated: 2026-12-26
review_cycle: 90d
review_owner: Founder
last_reviewed: 2026-12-24
review_triggers: [counsel-review, dpdp-rules, instrument-change]
owner: Anand Ganesan (Founder & MD)
function: 08_Legal-and-Governance
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - legalpod
  - masterpod
vault_path: "Quintuple-KB/02_Functions/08_Legal-and-Governance/00_Overview/decision-record-v1.0.md"
tags: [legal, decisions, dpdp, record]
---

# Decision Record — Legal and Commercial Positions

**Five positions. Every instrument in this folder depends on at least one.** They are recorded here so that no position is ever invented in a meeting, and so that a firm reviewing our paper sees the reasoning rather than the residue.

Each entry gives the question, the options with their consequences, a recommendation marked as mine, and the line to answer with.

> **Status.** All five are **open**. Nothing has been decided, nothing has been applied to a document, and an instrument drafted before an answer exists is a draft in state 1 — not a proposal to a counterparty.

---

## D-01 — Who is responsible for student data

**The question.** When a college sends a roster, are we a processor acting on its instruction, or a fiduciary responsible for the data in our own right?

| Option | Consequence |
|---|---|
| **A — Institution is fiduciary, we are processor** | Matches how the product works: they hold the parent and student relationship, we hold a platform. Caps our exposure to our own acts |
| **B — We are fiduciary** | We answer to the regulator for consent we never collected, in a relationship we do not own. Requires consent machinery, a grievance officer, a much larger compliance surface |
| **C — Joint** | Every regulator question becomes a negotiation with the counterparty mid-incident |

**Recommendation: A.** It is the truthful description of the architecture, and DPDP's own structure supports it — the institution is the Data Fiduciary, we are the Data Processor.

**The cost of A, stated honestly:** the college must obtain and hold verifiable parental consent for any student under eighteen, and we must be able to show we did not process beyond instruction. That evidence burden lands on the platform — which is the governance-first argument in operational form.

**DECIDED — 26 December 2026.** Option A was applied to the privacy notice and the institutional addendum, and both were approved with option A on their face. The institution is the fiduciary; we are the processor.

**Blocks:** the DPDP addendum, the privacy notice, every college MoU.

---

## D-02 — The refund position

**The question.** Someone pays, then wants out. What happens?

| Option | B2C | Institutional | Consequence |
|---|---|---|---|
| **A — Cooling-off, then no refund** | Full refund within 7 days if no module completed; none after | Second tranche refunded if the cohort never starts; first non-refundable once curriculum onboarding begins | Simple to administer, protects cash, defensible at ₹17,500 |
| **B — Pro-rata by modules** | Proportional to unstarted modules | By session | Fairer on paper; an accounting exercise every time, at volume we do not have |
| **C — No refunds** | None | None | Cheapest to run, hardest to sell; chargebacks cost more than the refund |

**DECIDED — 7 November 2026, by Founder ratification.** The position in force is **15-day cooling-off**, then **pro-rata against undelivered scheduled sessions**, with Quintuple absorbing gateway fees. It is already applied in the refund policy.

**Note for the record:** my recommendation was 7 days and a single reschedule. The ratified position is longer and more generous, and it stands — 15 days is defensible at ₹10,000 and it removes the argument that the policy is unfair. The open question is not the length but the **unit**: pro-rata by scheduled session, confirmed in the policy.

**Blocks:** consumer terms §5, college MoU clause 9, organisation contract, and the publication wording in the refund policy §11.

---

## D-03 — The liability cap

**The question.** What is the most we can be made to pay if something goes wrong?

| Option | Form | Consequence |
|---|---|---|
| **A — Cap at fees paid** | Fees paid under the instrument in the preceding 12 months; carve-outs for DPDP breach and IP indemnity at 2× | Negotiable, standard, what an institutional legal team expects |
| **B — Fixed figure** | e.g. ₹10,00,000 regardless of contract size | A ₹2,25,000 pilot carrying a ₹10,00,000 cap is worse for us than A |
| **C — Uncapped** | None | Uninsurable and indefensible; no firm will endorse it, and no client should accept it |

**Recommendation: A**, with the two carve-outs named, and a hard rule: **never sign an uncapped instrument, at any size, for any buyer.**

**DECIDED — 26 December 2026.** Option A was applied to consumer terms §12 and to clause 9 of both institutional instruments, and they were approved as drafted. Fees paid in the preceding 12 months, with data and IP carve-outs at 2×.

**Blocks:** college MoU, organisation contract, DPDP addendum, instructor agreement.

---

## D-04 — Students under eighteen

**The question.** DPDP requires **verifiable parental consent** for children and restricts behavioural monitoring and targeted advertising at them. Do we accept under-18 learners, and who carries the consent?

| Option | Consequence |
|---|---|
| **A — B2C is 18+; institutional cohorts may include minors via the institution** | Moves the consent machinery to the party with the parent relationship. Keeps our B2C surface simple |
| **B — B2C accepts 16+ with guardianship proof** | Real engineering and a support burden, for a data category we do not need in a first cohort |
| **C — No under-18s anywhere** | Cuts out much of the college market, where second and third-year students are often seventeen |

**Recommendation: A.**

**The product consequence, which is a real one:** if any feature profiles individual learners — adaptive sequencing, risk scoring, engagement nudges — it must be **disabled or degraded for under-18s**, because profiling is what the Act restricts. That is an engineering requirement flowing from a legal position, and it should reach the Academy build before a college cohort contains minors.

**DECIDED — 26 December 2026.** Option A was applied to the privacy notice, the addendum and both institutional instruments, and they were approved as drafted. B2C is 18+; institutional minors carry the institution's verifiable parental consent; no behavioural monitoring of under-18s.

**Blocks:** privacy notice, DPDP addendum, college MoU clause 6, the B2C age gate.

---

## D-05 — The payment provider

**The question.** Which instrument turns a waitlist reply into cash? Nothing can be collected until this exists.

| Candidate | What must be verified, not assumed |
|---|---|
| **Razorpay** | Per-transaction rate · settlement timing · GST invoice adequacy · refund flow |
| **Cashfree** | Same, plus whether invoice generation is native or exported |
| **Instamojo** | Whether it supports the GST fields finance needs |

**DECIDED — 26 December 2026: Razorpay.**

The comparison below is kept for the record of why. The reasoning that matters is the reconciliation rule at the end, and it still governs how the integration is built.

**Original recommendation:** run a thirty-minute setup test on two candidates and choose on five criteria — UPI and cards · GST-compliant invoice or an export that reaches finance without hand-keying · webhooks or export that updates the register · a refund path a human can execute · an Indian entity carrying the PCI obligation.

**The rule that decides it:** finance must be able to reconcile without a spreadsheet built by hand. Cost is a consideration, not the criterion. No spend without the Founder, and no commitment beyond month-to-month.

**Settled by the decision:** Razorpay is named in the consumer terms, the privacy notice and the addendum, and is no longer a placeholder anywhere.

**Blocks:** nothing now. Stage 0 is unblocked once the account is live and the terms are approved.

---

---

## D-06 — POSH: the two named members

**DECIDED — by Founder, 25 December 2026.** The committee is constituted with **two named people: Srinidhi** (named on the live website's About page) **and Anu** (holder of 5% of the company).

**What this settles.** The company is not relying on being below any threshold, and is not waiting for a headcount event. It has a constituted committee, which is the posture an institutional buyer expects to see and the posture that matters the day a complaint arrives.

**What is still open, and must close in wave 2:**

| # | Open item | Why it matters |
|---|---|---|
| 1 | **A third, external member** | An ICC is normally composed with an external member alongside internal ones. Two internal names is a start, not the standard composition |
| 2 | **Who presides** | One member presides; the policy must name them |
| 3 | **The written policy** | Names, routes, timelines and confidentiality — the committee needs a document, not a conversation |
| 4 | **Awareness** | Every person in the company must know who to approach and how |

**Progress — 26 December 2026:** the policy is drafted at [[posh-statutory-tracker-v1.0]] with both members named. The external member, the presider's written confirmation and the circulation record remain open, and the policy is not complete until they close.

**Blocks:** the institutional questionnaire that will ask whether a committee exists, and whether it is properly composed.

## The record

| # | Decision | Answer | Date | Applied to |
|---|---|---|---|---|
| D-01 | Data responsibility | **A — institution fiduciary, we processor** | 2026-12-26 | Privacy notice, addendum, MoU 7 | DPDP addendum, privacy notice, MoU clause 6 |
| D-02 | Refund position | **15-day cooling-off · pro-rata by session · gateway fees absorbed** | 2026-11-07 | Refund policy v1.0 |
| D-03 | Liability cap | **A — fees paid in 12 months; data and IP carve-outs at 2×** | 2026-12-26 | Terms §12, MoU 10, org 9 | All institutional instruments |
| D-04 | Minors | **A — B2C 18+; institutional consent with the institution; no under-18 profiling** | 2026-12-26 | Notice §4, addendum §7, MoU 7.3 | Privacy notice, addendum, age gate |
| D-05 | Payment provider | **Razorpay** | 2026-12-26 | Terms, privacy notice, addendum |
| D-11 | Founder vesting | _open_ — Option A (none) vs **B (recommended)** | | Term sheet |
| D-10 | ESOP pool | **8% authorised** | 2026-12-26 | ESOP scheme |
| D-09 | Brand estate and credential | **Quintuple · IaaGS (method) · QUINT (layer) · MindFleet · Academy (proof); credential QUINT-anchored** | 2026-12-26 | IP doctrine, filings, certificate |
| D-08 | IP ownership | **Curriculum authored personally; assigned to the company by deed, retrospective to creation** | 2026-12-26 | Assignment deed, IP register |
| D-07 | GST | **Not registered; none charged now; registration before any institutional signature** | 2026-12-26 | Terms §4, MoU §3.4, organisation contract |
| D-12 | I = MC² | **Not taught in the current AG curriculum** — confirmed against M1–M8; survives as canon, covered by the deed's catch-all, unbranded | 2026-12-26 | IP doctrine |
| D-06 | POSH committee | **Srinidhi · Anu** (two named; external member and presiding officer still open) | 2026-12-25 | POSH policy, wave 2 |

**How to answer.** One line is enough: *"D-01 A, D-02 A + reschedule, D-03 A, D-04 A, D-05 run the test."* Amend in the sentence if you want a different option; the record takes the amendment.

## What each answer unlocks

```
D-05 alone        → a payment link is possible, but terms are missing, so nothing may go live
D-02 + D-05       → consumer terms and refund policy reach review-ready → Stage 0 closes → first revenue
D-01 + D-04       → privacy notice and DPDP addendum → institutional paper can be drafted
D-03              → college and organisation instruments become signable
All five          → four instruments at review-ready in one working week
```

**The cost of deferral.** Every week these stay open is a week the waitlist cannot pay. No engineering, content or pricing work substitutes for it.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.6 | 2026-12-26 | D-09 brand estate and QUINT-anchored credential; D-10 ESOP at 8%; D-11 founder vesting options; D-12 I = MC² confirmed out of the curriculum. |
| v1.5 | 2026-12-26 | D-08 scope extended: all assets authored by the Founder alone; deed widened to v1.1; founder agreement added. |
| v1.4 | 2026-12-26 | D-08 added: curriculum authored personally, assignment deed required. |
| v1.3 | 2026-12-26 | D-01, D-03 and D-04 confirmed by the approval of all seven wave-1 instruments. **Four of seven positions now closed**; D-06 remains partly open (external member). |
| v1.2 | 2026-12-26 | D-05 decided: Razorpay. D-07 added: GST position and trigger. |
| v1.1 | 2026-12-25 | D-02 recorded as decided (15-day, ratified 7 Nov 2026). D-06 added: POSH committee with two named members. D-01, D-03 and D-04 marked as applied in the wave-1 drafts, awaiting confirmation by approval. |
| v1.0 | 2026-12-24 | Formalised out of `00_Pre-Planning/pre-planning-founder-decisions-v0.1` when 08 was planned. Same five positions; consequences tightened, and each now names the instruments it blocks. |
