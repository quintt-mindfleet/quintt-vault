---
title: "Distributor-OS — Definition and Boundary v1.0"
type: vertical-definition
status: approved
version: v1.0
last_updated: 2026-12-29
review_cycle: 90d
review_owner: Founder
last_reviewed: 2026-12-29
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-29
review_triggers: [first-paying-customer, case-study, price-change]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [masterpod, salespod, ctopod]
related:
  - "[[Distributor-OS-Commercial-Model-v1.0]]"
  - "[[Distribution-Baseline-CY2027-28-v1.0]]"
cadence: "reviewed quarterly"
measure: "one paying distributor running live with a referenceable outcome"
vault_path: "Quintuple-KB/03_Verticals/01_Distributor-OS/01_Definition/Distributor-OS-Definition-and-Boundary-v1.0.md"
tags: [distributor-os, vertical, definition, distribution, proof]
---

# Distributor-OS — Definition and Boundary v1.0

**In one line: governed dispatch and operations for a multi-shop B2B distributor — not billing software, not an ERP.**

The folder holds **265 documents**, almost all architecture: 24 ADRs, component specifications, data models, runbooks. **The engineering is largely done. What did not exist was the sentence that says who buys it, for how much, and what happens at renewal.** This document and its two companions supply that.

## Operating Card

| | |
|---|---|
| **Owner** | Founder |
| **Trigger** | First paying customer; case study published; price change |
| **Inputs** | Pilot outcomes, pilot-to-paid conversion, usage intensity |
| **Output** | A defined product with a price, a segment and a proof obligation |
| **Cadence** | Quarterly |
| **Measure** | One paying distributor running live, with a referenceable outcome |

---

## §1 — What it is

| It is | It is not |
|---|---|
| A **governance-first operating system** for dispatch, inventory and staff execution | Billing software |
| A **multi-tenant system** with strict tenant isolation | An ERP replacement |
| A system where **AI reasons and explains, the core executes deterministically** | An AI product that improvises |
| Built for daily operational reality — routes, allocation, credit visibility, audit | A dashboard over someone else's data |

**§1.1 The distinction that sells it:** distributors do not have a digitisation problem. They have an **operational intelligence gap** — and an owner who cannot be in four places at once.

## §2 — The segment

| Dimension | Target |
|---|---|
| Annual revenue | **₹50 lakh – ₹5 crore** |
| Active shops served | **200–500** |
| Vehicles | 3–6 |
| Operating pattern | Daily dispatch |
| Geography | Chennai first, then South India, then Tamil Nadu |
| Vertical | **Dairy first** — it forces daily dispatch, route density and credit discipline |

**§2.1 The segment is the constraint on price, not the product.** A distributor turning over ₹50 lakh cannot pay more than a small fraction of turnover. **Any pricing above ~5% of a customer's revenue is a price that will not renew.** That single rule kills the ₹1–3 lakh/month premium tier from the 2026 pitch for everyone but the top of the segment.

## §3 — Boundary

| Vertical | Relationship |
|---|---|
| **MindFleet** | The destination. Distributor-OS is the **proof that the governance model works in revenue-generating, high-transaction, multi-tenant work** |
| **Campus** | The same governance model applied to institutions. Shares components, not customers |
| **Studio** | Custom builds; Distributor-OS is packaged |
| **Academy** | Learning; no overlap in buyer or channel |

**§3.1 Why it matters beyond its own revenue.** MindFleet's claim rests on a governed system having run in real commercial work. **Distribution is that evidence.** Its revenue is small; its evidentiary value is not.

## §4 — Status, stated exactly

| Fact | State |
|---|---|
| Engineering | Largely built — 265 documents of architecture |
| Live customer today | **None** |
| MYLK Factory | Ran for approximately 30 days in 2026; generated ₹3.5–4L recurring plus ₹5L service billing; **disengaged** |
| Aavin | Pilot **unconfirmed** |
| Paying distributors | **Zero** |
| Case study | **None that can be shown** |

**§4.1 The truthful sentence:** *"Built, deployed once for thirty days, and not currently in production with a paying customer."* That is a defensible position for a pre-launch product. It is not a position that survives being described as "live".

## §5 — Published claims: what must be corrected

**The 2026 pitch (`MindFleet — The Pitch V2`) is written in the present tense and is now false.** It states *"Live Deployment: MYLK Factory. Deployed and active"* with current usage figures.

| Claim | Status | Required form |
|---|---|---|
| "Deployed and active" | **False now** | "Deployed for ~30 days in 2026; disengaged" |
| "₹3.5–4L recurring revenue" | True as a historical fact | "Generated ₹3.5–4L recurring plus ₹5L service billing" |
| "Referred 10 similar distributors" | **Unverified — no names** | Remove until a referrer is named |
| "Increased SKUs 2→8, 30+ new shops/day" | True of the pilot period | Past tense, with the period stated |
| Projection ₹100 Cr by Y3 | **Not supported** — see §6 | State as the product's ceiling, not a forecast |

**§5.1 The website's "has run the governance model in revenue-generating work" is defensible** — it is past tense and MYLK did pay. **The pitch is not.** One is evidence; the other is a claim that a diligence call would puncture in a single question.

## §6 — The projection, corrected

The 2026 pitch projected 600 tenants and ₹100 Cr+ in year three. At this segment's ability to pay:

| Tenants | At ₹5L blended | Verdict |
|---|---|---|
| 100 | ₹4 Cr | **Year-one credible** |
| 250 | ₹13.75 Cr | Needs premium-heavy mix |
| 600 | **₹30 Cr** | **Not ₹100 Cr** |

**To reach ₹100 Cr on this product needs ~2,000 tenants, or a second revenue line** — transaction fees, credit facilitation, or marketplace take-rate. Neither is built, and neither is planned here.

**§6.1 This is not a downgrade of the product. It is a correction of the arithmetic** so that a projection in a deck cannot become a target that the company is later judged against.

## §7 — What remains

| Item | When |
|---|---|
| Reauthor the 265 architecture documents under this definition | Later pass — engineering's own |
| Rename references from MindFleet Distributor-OS to Distributor-OS | With that pass |
| First paying customer | **Q1–Q2 2027** |
| Case study, referenceable | **Q3 2027** |

---

## Approval record

| Date | Approver | What was approved |
|---|---|---|
| 2026-12-29 | Anand Ganesan (Founder & MD) | Definition · segment pricing · pitch to past tense · 2027 is proof, not volume |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-29 | Created. Definition, segment, boundary, honest status, published-claims correction, projection corrected from ₹100 Cr to ₹30 Cr at 600 tenants. |
