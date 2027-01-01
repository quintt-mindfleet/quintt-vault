---
title: "Revenue Recognition and Deferred Revenue Policy v1.0"
type: accounting-policy
status: draft
version: v1.0
last_updated: 2027-01-02
review_cycle: 180d
review_owner: cfopod
last_reviewed: 2027-01-02
review_triggers: [new-product, refund-change, ca-advice, audit]
owner: Anand Ganesan (Founder & MD)
function: 05_Finance-and-Capital-Operations
classification: Closed IP
access: full-read-all-team
persona_routing: [cfopod, masterpod]
related:
  - "[[Chart-of-Accounts-and-Close-Calendar-v1.0]]"
  - "[[Banking-Gateway-and-Reconciliation-Standard-v1.0]]"
  - "[[Academy-Baseline-CY2027-v2.0]]"
cadence: "reviewed half-yearly, and on CA advice"
measure: "collections and recognised revenue reported separately, every month"
vault_path: "Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/04_Stewardship/Revenue-Recognition-Policy-v1.0.md"
tags: [finance, revenue-recognition, deferred-revenue, policy]
---

# Revenue Recognition and Deferred Revenue Policy v1.0

**The rule this policy exists to enforce: cash collected is not revenue.** A learner paying ₹25,000 in January for a six-month programme has not given us ₹25,000 of revenue in January. They have given us a liability and a promise.

**At 31 December 2027 the difference is ₹26.46 crore** — collected, not yet earned. Getting this wrong would overstate the business by a quarter in its first year.

> **Basis.** This policy follows the five-step logic of Ind AS 115 as a *discipline*, not a claim of compliance. The company's accounts are unaudited; the CA's advice governs where this document and practice diverge, and the divergence is recorded here.

## Operating Card

| | |
|---|---|
| **Owner** | cfopod |
| **Trigger** | Every sale; every refund; every new product; month-end |
| **Inputs** | Enrolment record, cohort dates, price, refund status |
| **Output** | Revenue recognised in the month, and the deferred balance carried forward |
| **Cadence** | Monthly at close |
| **Measure** | Collections and recognised revenue reported separately, every month |

---

## §1 — The five steps, applied

| Step | What it means here |
|---|---|
| **1. Identify the contract** | The enrolment confirmation or signed MoU, with price and cohort dates |
| **2. Identify obligations** | The 180-hour programme (AG 60 h + FDE 120 h), the certificate, and continuation of access |
| **3. Determine the price** | Invoice value, less GST, less any launch concession applied at inception |
| **4. Allocate** | Single performance obligation — the programme, including the certificate as part of it. No separate allocation |
| **5. Recognise** | Over the delivery period, as §2 sets out per product |

## §2 — Recognition by product

| Product | Obligation | Recognition | Deferred while |
|---|---|---|---|
| **Academy — individual** | 180-hour programme, 6 months | **Straight-line across the cohort's six months** | Not yet delivered |
| **Academy — college seats** | Same, delivered with faculty | Straight-line, per seat, from the institution's cohort start | Not yet delivered |
| **Campus** | Annual platform subscription | **Straight-line over 12 months** from go-live | Not yet served |
| **Distribution** | Annual subscription | Straight-line over 12 months from go-live | Not yet served |
| **Studio** | A defined engagement | Engagements above ₹1 L: **over time, by days delivered**. Below ₹1 L: **on acceptance** | Until work is delivered |
| **FQP certification** | Certification of a faculty member | **On issue of the certificate** | Until certified |
| **Pilot fees** | A paid pilot semester | Straight-line over the pilot | Until the pilot runs |

**§2.1 Why straight-line and not hours-delivered.** Hours would be marginally more accurate and considerably more expensive to administer at 46,000 learners. **Straight-line over a fixed cohort duration is defensible, auditable and consistent** — and the cohort dates are in the register, so the calculation is mechanical.

**§2.2 If a cohort's dates move**, recognition follows the new dates from the month of the change. **No retrospective catch-up without the CA's written advice.**

## §3 — What reduces revenue

| Item | Treatment |
|---|---|
| **Launch concession — ₹17,500 vs ₹25,000 on the first 500 bundles** | Applied at inception. Revenue is the discounted price, never the list price |
| **Volume discounts to colleges** | Applied at inception, per the pricing ladder |
| **Refunds within the 15-day cooling-off** | Reduce the transaction price; the deferred balance is released |
| **Refunds outside policy** | A Founder decision, recorded; treated as a reduction of revenue unless the CA advises otherwise |
| **Waivers and scholarships** | Recorded as a reduction of revenue, never as an expense |

**§3.1 The refund liability.** A 3% reserve is carried against expected refunds until the first cohorts establish the real rate. **That rate is an assumption, and the policy says so.**

## §4 — What is not revenue

| Item | Where it goes |
|---|---|
| **GST collected at 18%** | A liability to the government, never revenue. ₹18.04 Cr on CY2027 collections |
| **Payment gateway fees** | An expense, presented gross — never netted against revenue |
| **Security deposits or advance against a future cohort** | Deferred revenue, or a liability where no cohort is contracted |
| **Reimbursements** — travel, third-party licences | Pass-through; recorded gross or net per the CA |
| **Interest received** | Other income |

**§4.1 GST must never be counted as turnover.** A ₹118.27 Cr "collections" figure that includes ₹18.04 Cr of GST overstates the business by 18%.

## §5 — Adjustments and edge cases

| Case | Treatment |
|---|---|
| **Learner transfers cohort** | Deferred balance moves; recognition restarts from the new cohort's start |
| **Learner withdraws after the cooling-off** | Revenue already recognised stands; the remaining deferred balance is recognised as the obligation is discharged or the contract ends |
| **College cancels before cohort start** | Full deferred balance released; refund per the MoU |
| **Cohort cancelled by us** | Full refund; no revenue recognised; the cost of delivery is an expense |
| **Certificate issued but cohort still running** | **No earlier recognition** — the certificate is part of the programme, not a separate obligation |
| **Free seats** | No revenue; the cost of delivery is an expense |

## §6 — Monthly reporting requirement

Every month, three figures, reported together:

| Figure | Meaning |
|---|---|
| **Cash collected** | The target in the Academy baseline |
| **Revenue recognised** | What the P&L shows |
| **Deferred revenue balance** | What is owed to customers in delivery |

**§6.1 A report that shows only one of the three is incomplete**, and the omission is how a company convinces itself it is bigger than it is.

## §7 — Records

Invoices, enrolment confirmations, cohort dates and refund records are retained for **eight years**, per the Companies Act requirement for books of account.

---

## Open items for the Founder

| # | Item | Recommendation |
|---|---|---|
| 1 | Confirm straight-line over cohort duration | Recommended |
| 2 | Confirm Studio recognition: over time above ₹1 L, on acceptance below | Recommended |
| 3 | Confirm refunds outside policy reduce revenue rather than sit as an expense | Recommended |
| 4 | Send this policy to the CA for review before the first month closes | **Do this first** |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2027-01-02 | Created. Five steps, recognition by product, what reduces revenue, what is not revenue, edge cases, three-figure monthly requirement. |
