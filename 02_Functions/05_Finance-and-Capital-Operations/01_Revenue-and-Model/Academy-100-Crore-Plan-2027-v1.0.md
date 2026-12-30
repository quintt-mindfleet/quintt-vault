---
title: "Academy ₹100 Crore Plan — CY2027"
type: plan
status: draft
version: v1.0
last_updated: 2026-12-27
review_cycle: 30d
review_owner: Founder
last_reviewed: 2026-12-27
review_triggers: [month-close, gate-miss, price-change, capital-change]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: founder-only
persona_routing: [cfopod, salespod, masterpod]
related:
  - "[[Numbers-Register-v1.0]]"
  - "[[business-sales-and-gtm-blueprint-v2.0]]"
  - "[[Academy-100-Crore-Plan-2027-v1.0]]"
cadence: "monthly actual against plan; quarterly gate"
measure: "revenue through Academy FDE, against ₹100 crore by 31 Dec 2027"
vault_path: "Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/01_Revenue-and-Model/Academy-100-Crore-Plan-2027-v1.0.md"
tags: [finance, plan, revenue, academy, pan-india]
---

# Academy ₹100 Crore Plan — CY2027

**The target: ₹100 crore of revenue through Academy FDE between 1 January and 31 December 2027.**

This document is the arithmetic behind that number: what it requires, what it costs, what binds first, and what would have to be true for it to happen. It is written so that a month of actuals can be dropped in beside it and the difference will be obvious.

> **The honest framing.** ₹100 crore is not a forecast. It is a plan with a required mix, and every one of its seven load-bearing assumptions is currently unproven. What makes it a plan rather than a wish is that each assumption has a number, an owner and a gate.

## Operating Card

| | |
|---|---|
| **Owner** | Founder |
| **Trigger** | Every month close; every quarterly gate |
| **Inputs** | Collected revenue by lane, learner counts, CAC, capstone backlog, cash |
| **Output** | Actual-against-plan, and a gate decision: continue, reallocate or restate |
| **Cadence** | Monthly actuals; quarterly gates |
| **Measure** | Revenue through Academy FDE against ₹100 crore by 31 Dec 2027 |

---

## §1 — The arithmetic, in one line

**₹100 crore ÷ ₹25,000 = 40,000 bundles.** Everything else is mix, discount and timing.

At the modelled mix the number is **45,800 learners**, because the college lane sells at the ₹17,500 floor rather than list.

| Lane | Learners | Unit price | Revenue | Share |
|---|---|---|---|---|
| **Individual (B2C)** | 20,000 | ₹25,000 | **₹50.00 Cr** | 50% |
| **College (B2B2C)** | 24,000 | ₹17,500 | **₹42.00 Cr** | 42% |
| **Organisation (B2B)** | 1,800 | ₹45,000 | **₹8.10 Cr** | 8% |
| **Total** | **45,800** | | **₹100.10 Cr** | 100% |

**1.1 Two things this arithmetic says immediately.**

**The college lane is the load-bearing one.** It delivers 42% of revenue on 24,000 seats at a fraction of the acquisition cost of selling 24,000 bundles one at a time. Remove it and the plan does not close — see §6.

**The individual lane sets the brand, not the volume.** 20,000 direct learners at ₹25,000 is what makes the price credible to a college. Without it, the college lane is buying a product nobody has heard of.

**1.2 What is deliberately excluded.** The launch concession (500 bundles × ₹7,500 = **₹0.38 Cr**), the Step-1 price rise to ₹30,000 (upside, not counted), FQP certification fees, and Studio services. **The plan is modelled at flat ₹25,000 list and ignores its own upside** — which is the only conservative way to state it.

## §2 — Quarterly shape

The shape matters as much as the total: an even 1/12th per month is not a plan, it is a division.

| Quarter | Individual | College seats | Org seats | Revenue | Cumulative | Colleges signed |
|---|---|---|---|---|---|---|
| **Q1** | 2,100 | 1,800 | 100 | **₹8.85 Cr** | ₹8.85 Cr | 4 |
| **Q2** | 4,700 | 6,900 | 500 | **₹26.08 Cr** | ₹34.93 Cr | 15 |
| **Q3** | 6,300 | 9,000 | 600 | **₹34.20 Cr** | ₹69.13 Cr | 20 |
| **Q4** | 6,900 | 6,300 | 600 | **₹30.98 Cr** | **₹100.11 Cr** | 21 |
| **Total** | **20,000** | **24,000** | **1,800** | **₹100.11 Cr** | | **60** |

**2.1 Why Q1 is small and Q4 does not grow.** Q1 is the launch quarter with no case study, no reference and no price credibility. Q4 flattens because college intake follows the academic calendar — admissions land in Q2 and Q3, not December. **A plan that grows in every quarter is a plan written by someone who has not sold to a college.**

**2.2 The college count**: 60 colleges × 400 seats average = 24,000. Five signatures a month, starting in February, after a 90-day sales cycle that begins before launch.

## §3 — What delivery this requires

| Constraint | At 45,800 learners | Mitigation |
|---|---|---|
| **Learner-hours** | 8.24 M (180 h × 45,800) | 24,000 of those are delivered by college faculty (train-the-trainer), leaving 3.92 M for us |
| **Mentors** | **73** at 1:300 for Quintuple-delivered learners | Practitioners at ₹45,000/month; hire 6/month from March |
| **Capstone reviews** | **137,400** (3 per learner) at 20 min = **45,800 hours** | **This is the binding constraint.** Human-only needs ~31 FTE. AI-first marking with 30% human sampling needs ~9 |
| **Support conversations** | ~22,900 (0.5 per learner) | Orbi, with 09's review loop sampling 10% = 44 reviews a week, ~1 FTE |
| **College faculty trained** | 60 colleges × 4 faculty = 240 | Train-the-trainer kit, 2 days per college |

**3.1 The capstone queue is the real ceiling.** Sales can sign 60 colleges; the business still fails if 137,400 capstones cannot be marked inside a fortnight. **Every other number in this plan is downstream of that one**, and it is the most under-designed part of the whole system today.

**3.2 73 mentors is a hiring programme, not a line item.** Six a month, trained, from March. That is a function that does not exist yet.

## §4 — Unit economics by lane

| | Individual | College | Organisation |
|---|---|---|---|
| Price | ₹25,000 | ₹17,500 | ₹45,000 |
| Mentor and delivery | ₹1,807 | ₹0 (faculty) | ₹3,000 |
| Content, platform, certification | ₹900 | ₹900 | ₹900 |
| Support and review | ₹243 | ₹300 | ₹600 |
| **Variable cost** | **₹2,950** | **₹1,200** | **₹4,500** |
| **Contribution** | **₹22,050 (88%)** | **₹16,300 (93%)** | **₹40,500 (90%)** |
| Acquisition cost | ₹1,800 | ₹333 | ₹1,111 |
| **Contribution after acquisition** | **₹20,250** | **₹15,967** | **₹39,389** |

**4.1 Why the college margin is highest and should not be celebrated.** The college carries the teaching cost; we carry the platform, the content and the certificate. **The margin is real but it is rented** — it depends entirely on faculty quality we do not control. That is why §5 funds a train-the-trainer programme properly rather than treating delivery as free.

**4.2 What this table does not contain.** Salaries of the founding team, the platform's fixed cost, compliance, insurance and the sales organisation's base pay. **This plan stops at contribution margin deliberately.** Printing an EBITDA figure from assumptions this unproven would be a lie with arithmetic in front of it.

## §5 — Capital allocation of ₹10 crore

| Allocation | Amount | Why |
|---|---|---|
| **Acquisition** — individual | ₹3.60 Cr | 20,000 learners at ₹1,800 |
| **Acquisition** — college | ₹0.80 Cr | Field team, travel, MoU pipeline: ₹333/seat |
| **Acquisition** — organisation | ₹0.20 Cr | ₹1,111/seat |
| **Delivery** — mentors and faculty training | ₹2.20 Cr | 73 mentors, 240 faculty, train-the-trainer kit |
| **Product and platform** | ₹1.20 Cr | The 45,800-learner platform is not the 500-learner one |
| **Support and QA** | ₹0.90 Cr | Orbi, review capacity, capstone marking |
| **Compliance, CA, legal, insurance** | ₹0.40 Cr | GST, TDS, audit, IP |
| **Buffer** | ₹0.70 Cr | One quarter of a missed assumption |
| **Total** | **₹10.00 Cr** | |

**5.1 Capital is not the constraint. Revenue arrives before cost.** At ₹25,000 collected upfront against ₹2,950 of variable cost, each learner funds the next. **The binding constraints are acquisition capacity and capstone review capacity** — both of which are hiring and process problems, not money problems.

**5.2 What the ₹10 crore actually buys** is the fixed base and the ramp to the point where revenue funds growth. It does not buy 45,800 learners; it buys the machine that sells and marks them.

## §6 — Sensitivity: what breaks the plan

| Change | Revenue | Gap to ₹100 Cr | What it means |
|---|---|---|---|
| **Base** | ₹100.11 Cr | — | The plan |
| **College lane halves** (12,000 seats) | ₹78.9 Cr | **−₹21.2 Cr** | Needs 8,400 more individual learners — **₹15 Cr more marketing than we have**. Cannot be recovered |
| **Price floor everywhere** (₹17,500 / ₹17,500 / ₹31,500) | ₹82.7 Cr | **−₹17.3 Cr** | The launch concession becoming permanent is a ₹17 Cr decision |
| **Individual CAC doubles** (₹3,600) | ₹100.11 Cr | — | Revenue intact, **capital short ₹3.6 Cr** — buffer and product spend gone |
| **College CAC triples** (₹1,000/seat) | ₹100.11 Cr | — | ₹2.4 Cr extra; survivable |
| **Q1 slips one quarter** | ₹92 Cr | **−₹8 Cr** | Not recoverable inside CY2027; the year simply ends short |

**6.1 The asymmetry that governs everything.** The individual lane **cannot** rescue a college shortfall: closing ₹21 Cr through B2C needs ₹15 Cr of marketing against a ₹3.6 Cr budget. **The college lane is not one of three channels — it is the plan, with two supporting lanes.**

## §7 — What must be true

Seven assumptions carry the whole number. Each has a confidence level and the action that raises it.

| # | Assumption | Value | Confidence | How it becomes true |
|---|---|---|---|---|
| 1 | **60 colleges sign in 12 months** | 5/month | **Low** | Field team hired by Feb; 20 discovery meetings in January; **zero MoUs today** |
| 2 | **Individual CAC ₹1,800** | Blended | **Low** | Referral, content, college feeder pipeline; measured weekly from week 4 |
| 3 | **Price holds ₹25,000** | No discounting | **Medium** | Price never falls; the ladder rises after outcomes |
| 4 | **73 mentors hired and trained** | 6/month | **Medium** | Recruitment pipeline opened in February |
| 5 | **Capstone marking at scale** | 137,400 reviews | **Low** | AI-first rubric with 30% human sampling; **not built** |
| 6 | **20,000 individual learners** | ~200,000 qualified conversations | **Low** | Channel mix: referral, content, college graduate pipeline |
| 7 | **Collections upfront** | 100% before cohort start | **High** | Razorpay, standard terms |

**7.1 Three of seven are low confidence, and all three are acquisition or delivery capacity** — not demand, not price, not product. **The market is not the risk. Our ability to sell and mark at volume is.**

## §8 — Gates

Every quarter, three questions and one decision.

| Gate | Check | Threshold | If missed |
|---|---|---|---|
| **Q1 end** | Colleges signed · CAC · capstone backlog | 4 colleges · ≤₹2,500 · <7 days | Reallocate: individual lane paused, college accelerated |
| **Q2 end** | Cumulative revenue · college count | ₹34.9 Cr · 15 colleges | Restate the year; do not "make it up in Q4" |
| **Q3 end** | Cumulative revenue · mentor count | ₹69.1 Cr · 55 mentors | Restate, and report the miss to the investor in the month it is known |
| **Q4 end** | ₹100 Cr | — | Year-end close, RCA, and an honest restatement for CY2028 |

**8.1 A missed gate is reported in the month it is missed.** A plan that is allowed to drift quietly for two quarters is not a plan, it is a hope with a spreadsheet attached.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-27 | Created. ₹100 Cr CY2027, three-lane mix, quarterly shape, capacity model, unit economics, ₹10 Cr allocation, five sensitivities, seven assumptions, four gates. |
