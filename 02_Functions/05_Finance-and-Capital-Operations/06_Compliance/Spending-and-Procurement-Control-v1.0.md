---
title: "Spending and Procurement Control v1.0"
type: control-standard
status: draft
version: v1.0
last_updated: 2027-01-02
review_cycle: 180d
review_owner: cfopod
last_reviewed: 2027-01-02
review_triggers: [headcount-15, t1-activation, vendor-incident, audit]
owner: Anand Ganesan (Founder & MD)
function: 05_Finance-and-Capital-Operations
classification: Closed IP
access: founder-only
persona_routing: [cfopod, masterpod]
related:
  - "[[Authorisation-Matrix-v1.0]]"
  - "[[Resource-and-OPEX-Baseline-CY2027-v1.0]]"
cadence: "reviewed half-yearly"
measure: "no committed spend without a document that authorises it"
vault_path: "Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/06_Compliance/Spending-and-Procurement-Control-v1.0.md"
tags: [finance, procurement, controls, spending]
---

# Spending and Procurement Control v1.0

**The Authorisation Matrix says who may approve. This document says what has to be true before a purchase can happen at all.**

**They are different controls.** One is about authority; this one is about evidence. A payment approved by the Founder with no purchase order, no vendor verification and no quote is authorised and still unsupportable.

## Operating Card

| | |
|---|---|
| **Owner** | cfopod |
| **Trigger** | Any spend above ₹10,000; any new vendor; any recurring subscription |
| **Inputs** | Requirement, quotes, vendor KYC, budget line |
| **Output** | A purchase order, a verified vendor and a budgeted commitment |
| **Cadence** | Continuous; reviewed monthly |
| **Measure** | No committed spend without a document that authorises it |

---

## §1 — The bands

**T1 and T2 are not active** (per the Authorisation Matrix), so the Founder approves everything above ₹25,000. **The bands still apply — they govern how much evidence a purchase needs, not who signs it.**

| Value | Evidence required | Approval |
|---|---|---|
| **Under ₹10,000** | Receipt, recorded to a budget line | cfopod |
| **₹10,000–₹25,000** | One quote, PO number, budget line | Founder |
| **₹25,000–₹2,00,000** | **Two quotes** or a written single-source reason; PO; vendor verified | Founder |
| **Above ₹2,00,000** | **Three quotes**, written business case, contract reviewed | **Founder — permanently T3** |
| **Any amount, new vendor** | KYC pack, bank verification by call-back | Founder |

**§1.1 A single-source reason is acceptable.** "No alternative exists" is usually true for AWS, Razorpay and Zoho. **It must be written down, because the auditor asks why and the answer cannot be a memory.**

## §2 — Vendor onboarding

Before the first payment to any new vendor:

| Check | Why |
|---|---|
| **Legal name and GSTIN** | Invoice validity and input credit |
| **PAN** | TDS applicability and rate |
| **Bank details, verified by call-back** to a number already on file | **The single most common loss in small companies** |
| **Signed contract or accepted terms** | Terms you cannot prove are terms you do not have |
| **MSME status** | 45-day payment obligation; MSME-1 reporting |

**§2.1 The call-back rule is not optional, at any amount.** Vendor bank changes by email are the standard fraud, and the email always looks right.

**§2.2 No advance payment to a new vendor above ₹25,000** without the Founder's written approval. An advance to a vendor nobody has verified is the most expensive form of trust.

## §3 — Purchase orders

| Rule | Detail |
|---|---|
| Required above | **₹10,000** |
| Numbering | Sequential, never reused |
| Contents | What, how much, from whom, against which budget line, which vertical |
| Matching | **Three-way: PO, invoice, receipt** before payment |
| Cancellation | Recorded, never deleted |

**§3.1 Three-way matching is the whole control.** A payment without all three is an unexplained outflow, and there is no way to reconstruct it later.

## §4 — Recurring commitments

**Subscriptions are where a small company leaks.** Each one is trivial and the total is not.

| Rule | Detail |
|---|---|
| **Register** | Every subscription recorded: vendor, amount, renewal date, owner, purpose |
| **Owner** | Every subscription has a named person who needs it |
| **Review** | Quarterly — anything unused for a quarter is cancelled |
| **Annual renewals** | Renegotiated, not auto-renewed |
| **Trial conversions** | Approved before the first paid month |

**§4.1 An unowned subscription is cancelled by default.** If nobody can say why it exists, that is the answer.

## §5 — Cloud and AI spend

**The largest variable cost in the business, and the one that scales with usage rather than headcount.**

| Control | Standard |
|---|---|
| **Budget alerts** | Set at 80% and 100% of the monthly budget line |
| **Tagging** | Every resource tagged to a vertical and a function |
| **Monthly review** | Actual against the ₹45–100 L infrastructure envelope |
| **AI cost per learner** | Tracked monthly; **the Q3 gate is ≤ ₹250** |
| **Kill switch** | Token and concurrency limits per learner, with the threshold set in the product |
| **Model changes** | Any model or provider change re-runs the cost per learner before it ships |

**§5.1 The kill switch is a financial control, not a technical one.** At 500 exchanges a learner costs ₹567 and consumes the entire ₹600 platform allowance. **The limit is the margin.**

**§5.2 Tagging is what makes §5 possible.** Untagged cloud spend cannot be attributed to a vertical, and unattributable cost is unmanaged cost.

## §6 — Capital versus operating

| Rule | Detail |
|---|---|
| **Threshold** | Any item above **₹50,000** with a useful life beyond a year is capital expenditure |
| **Register** | A fixed asset register from the first laptop |
| **Depreciation** | Straight-line, per the CA's schedule |
| **Disposal** | Recorded, with the gain or loss |

**§6.1 Laptops are the company's first capital assets.** Without a register they become a personal expense nobody can trace.

## §7 — Freeze triggers

Spending is frozen, except payroll, statutory dues and contracted commitments, when any of these is true:

| Trigger | Action |
|---|---|
| Cash runway below **three months** | Freeze; Founder approves every payment above ₹25,000 |
| Collections below **60% of plan for two consecutive months** | Freeze; review the full opex line |
| **AI cost per learner above ₹300** | Immediate review of token limits |
| Unreconciled bank item above ₹1,00,000 | Freeze until the CA signs off |

**§7.1 A freeze that excludes payroll is a freeze people can live with.** One that stops salaries teaches the team to distrust the numbers.

---

## Open items

| # | Item | Urgency |
|---|---|---|
| 1 | Confirm whether any purchasing system is in use | Low — Zoho Books covers it initially |
| 2 | Build the subscription register — the first pass will find more than expected | High |
| 3 | Set AWS budget alerts before the first cohort | **High** |
| 4 | Confirm the asset capitalisation threshold with the CA | Medium |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2027-01-02 | Created. Value bands, vendor onboarding, purchase orders, subscriptions, cloud and AI controls, capex line, freeze triggers. |
