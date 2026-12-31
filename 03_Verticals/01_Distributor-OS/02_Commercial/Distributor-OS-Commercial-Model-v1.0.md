---
title: "Distributor-OS — Commercial Model v1.0"
type: commercial-model
status: approved
version: v1.0
last_updated: 2026-12-29
review_cycle: 90d
review_owner: Founder
last_reviewed: 2026-12-29
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-29
review_triggers: [first-paying-customer, price-change, churn]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [salespod, cfopod, masterpod]
related:
  - "[[Distributor-OS-Definition-and-Boundary-v1.0]]"
  - "[[Distribution-Baseline-CY2027-28-v1.0]]"
cadence: "reviewed quarterly"
measure: "blended price per distributor, and renewal rate"
vault_path: "Quintuple-KB/03_Verticals/01-Distributor-OS/02_Commercial/Distributor-OS-Commercial-Model-v1.0.md"
tags: [distributor-os, pricing, commercial, tiers]
---

# Distributor-OS — Commercial Model v1.0

**Three tiers, priced by the size of the operation the software runs.** All prices exclude GST at 18%.

**The governing rule: no price above ~5% of the customer's annual revenue.** Above that line, the customer does not renew — they resent.

## Operating Card

| | |
|---|---|
| **Owner** | Founder |
| **Trigger** | First paying customer; any price change; any churn |
| **Inputs** | Shops served, vehicles, revenue band, usage intensity |
| **Output** | A quoted price and a signed annual term |
| **Cadence** | Quarterly review |
| **Measure** | Blended price per distributor; renewal rate |

---

## §1 — The tiers

| Tier | Fit | Shops | Vehicles | Price/month | Price/year |
|---|---|---|---|---|---|
| **Base** | ₹50L–1.5Cr revenue | 200–300 | 3–4 | **₹20,000** | **₹2.4 L** |
| **Standard** | ₹1.5–3Cr revenue | 300–500 | 4–5 | **₹40,000** | **₹4.8 L** |
| **Premium** | ₹3Cr+ revenue | 500+ | 5+ | **₹75,000–1,00,000** | **₹9–12 L** |

**§1.1 Premium is restricted to the top of the segment.** A ₹50 lakh distributor paying ₹1 lakh a month is paying 24% of turnover for software and will leave within a year. **Tier is assigned by the customer's revenue and shop count, not by what they can be talked into.**

**§1.2 The 2026 pitch's ₹1–3 lakh/month premium band is withdrawn** for this segment. It is replaced by §1. Any premium above ₹1 lakh/month belongs to a different, larger customer that this product is not yet sold to.

## §2 — What is included

| Included | Not included |
|---|---|
| Onboarding and data setup | Custom integrations to a specific ERP |
| Staff training for dispatch and delivery roles | Hardware — phones, printers, GPS units |
| The deterministic dispatch engine, inventory ledger, decision journal | Bespoke reporting beyond the standard set |
| Standard support during business hours | On-site support outside Chennai |
| Product updates | Custom feature development (that is Studio) |

**§2.1 Type of contract:** annual, paid in advance or quarterly. **Annual prepayment earns 5% off** — working position, Founder to confirm.

## §3 — The trial

**A 30-day structured trial, not an open demo.**

| Element | Standard |
|---|---|
| Duration | 30 days |
| Scope | Daily dispatch for one depot or one set of routes |
| Success test | Dispatch runs per day, delivery completion, shops served — measured, not felt |
| Conversion target | **60% of trials convert to paid** |
| Who runs it | Founder or a named person, not an automated signup |

**§3.1 The trial is the sales process.** In a founder-led motion, the trial *is* the pitch: the distributor sees their own routes planned in the first week. No trial, no sale.

## §4 — Proof-linked price ladder

The list price rises as evidence accumulates. **It never falls.**

| Step | Condition | Base tier/month |
|---|---|---|
| Now | Pre-launch | ₹20,000 |
| **Step 1** | **10 paying distributors, one referenceable case study** | **₹25,000** |
| **Step 2** | 25 paying distributors, 90% six-month retention | **₹30,000** |
| Step 3 | 50 paying distributors, two verticals proven | ₹35,000 |

**§4.1 Existing customers are not repriced mid-term.** The ladder applies to new contracts. A customer who joined at ₹20,000 keeps it for their current term, then moves to the prevailing list at renewal.

## §5 — Unit economics at each tier

| | Base | Standard | Premium |
|---|---|---|---|
| Annual price | ₹2.4 L | ₹4.8 L | ₹9–12 L |
| Cost to serve per year | ₹0.72 L | ₹1.1 L | ₹2.0 L |
| **Gross margin** | **70%** | **77%** | **80%** |
| Onboarding, one-off | ₹40–60 k | ₹60–90 k | ₹1.0–1.5 L |
| Acquisition cost | ₹40–60 k | ₹60–80 k | ₹1.0 L |
| **Payback** | **~4 months** | **~3 months** | **~2 months** |

**§5.1 Cost to serve rests on the architecture, not on optimism:** OSRM routing instead of a paid API, minimal budgeted LLM usage, one shared multi-tenant platform. **Infrastructure is under ₹25,000 a month for the whole platform**, so the per-tenant cost is dominated by human onboarding and support.

**§5.2 The margin risk is onboarding labour, not hosting.** Every tenant that needs hand-held setup makes the base tier loss-making. **Onboarding automation is therefore a revenue lever, not an efficiency project.**

## §6 — What the commercial model requires from the product

| Requirement | Why |
|---|---|
| **Onboarding in under 5 working days** | Base tier only works if setup is templated |
| **Self-serve catalogue and shop import** | Removes the largest labour cost |
| **In-product usage reporting** | The case study needs numbers, not anecdotes |
| **Cancellation without data hostage-taking** | An institutional buyer will ask; refusing kills the reference |

## §7 — Open positions needing the Founder

| # | Position | Recommendation |
|---|---|---|
| 1 | Annual prepay discount | 5% |
| 2 | Trial length | 30 days, one depot |
| 3 | Onboarding fee | Waived at base tier, charged above Standard |
| 4 | Multi-year discount | None until 25 customers |
| 5 | Refund window | 30 days pro-rata — mirrors the cooling-off logic used in Academy |

---

## Approval record

| Date | Approver | What was approved |
|---|---|---|
| 2026-12-29 | Anand Ganesan (Founder & MD) | Three-tier segment pricing · premium restricted to ₹3Cr+ · proof-linked ladder · 30-day trial |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-29 | Created. Three tiers, 5%-of-revenue ceiling, proof-linked ladder, unit economics per tier, five open positions. Withdraws the 2026 pitch's ₹1–3L/month premium band for this segment. |
