---
title: "Edu OS — Pricing Model & Packaging (R43)"
type: vertical-kb
status: living
version: v0.2
last_updated: 2026-07-11
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
narrative_register: A (internal)
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-Commercial-Narrative-and-Proposal-Execution-Register-v0.1]]"
  - "[[Edu-OS-Unit-Economics-and-COGS-Model-v0.1]]"
  - "[[Edu-OS-ADR-P006-Deployment-Topologies-and-Custody-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/09_Commercial/Edu-OS-Pricing-Model-and-Packaging-v0.1.md
tags: [edu-os, commercial, pricing, packaging, gem, sku, price-ladder, b2g, b2b, stage-4, r43]
---

# Edu OS — Pricing Model & Packaging (R43)

## §0 — Placement, Authority, Confidence Discipline

R43 is a Track-09 authoritative artifact. It consumes R42 (unit economics), ADR-P006 (custody
and deployment topologies), and the S-58 ratified inputs D2/D3/D16. It originates the price
structure; downstream artifacts (R44, R46, R53) cite it and do not re-decide it.

Confidence tags carry R42's discipline: `High` (measured/published), `Medium` (list price or
sourced external), `Low` (modelled). No `Low` figure is externally citable. Every price in this
document is a **decision**, not a measurement — the confidence tag applies to the *cost and
market inputs* under the price, never to the price itself, which is set by ruling (D16).

**Register A. Nothing here is citable outside the building, at any status.** The margin figures
below, if read by a procurement officer, are a cost-plus interrogation waiting to happen (R42
§14). External pricing claims originate nowhere and derive in R51/R53 under the R41 §2.3 firewall.

## §1 — Executive Summary

1. **Three published SKUs, one rate card, day one.** ₹30 Core · ₹50 Institution · ₹100 Platform.
   Not a range, not a pilot-to-scale ramp (D16). B2G prices do not ratchet: a price that enters
   an MOU is the reference price for that state for 3–5 years and for every state that follows.
2. **The ladder is the persona-activation architecture, priced.** Each SKU is a gate on capability
   already built and gated (D1) — not a discount tier. Core = P1. Institution = +P2/P3.
   Platform = +P4/P5 + the aggregate-intelligence state channel.
3. **The spine is value, not cost (D23).** At optimized COGS (₹1.9–3.06/student-month, R42 OI-1)
   every SKU carries 80–97% gross margin. The price is therefore justified on **outcome** — D10's
   probe-verified comprehension delta on the instrument we own — never on cost. A cost rationale
   for a 90%-margin price loses the room.
4. **₹100 is the anchor that defends ₹50; ₹30 is the moat SKU.** Publishing ₹100 makes the ₹50
   pitch a 50% concession rather than an unanchored number. ₹30 is the price at which we sit below
   an ungoverned competitor's cost of goods (R42 §13.3) — the price at which the category admits no
   ungoverned entrant.
5. **Two deployment-priced variants, one price ladder.** Managed (T0–T1) is priced as structured
   per-student OpEx, GeM-listable, clearing government recurring budget. Customer-hosted (T3) moves
   silicon to the state's CapEx line (ADR-P006 D6) — the platform price is unchanged; the hardware
   is the customer's, not ours.
6. **Two non-per-student lines complete the model.** B2B private at ₹150–200 (tuition-displacement
   value, D3) funds fixed cost and manufactures the anchor proof. The aggregate-intelligence state
   contract (₹5–15 Cr/state/yr, D5) is a separate channel free tools cannot offer.

## §2 — Ratified Inputs Consumed

| Input | What it fixes here |
|---|---|
| D16 | The three price levels (₹30/₹50/₹100) and the do-not-ratchet rule. Founder ruling; not re-opened. |
| D3 | B2B anchor ₹150–200 (value); B2G ₹30–50 thin-margin-positive ONLY under optimized cost. Anchor citable only after 2–3 transacted B2B schools. |
| D2 | All legacy financials void. Pricing is authored fresh here; the fundraise story derives from it, never the reverse. |
| D23 | R43's spine is value, not cost. Ratified S-59. |
| R42 | COGS ₹1.9–3.06/student-month; margins 80–97%; the price-below-COGS binary (§13.3). |
| ADR-P006 D6 | Customer hardware outside BOM → the T3 CapEx variant sits on the state's capital line. |

## §3 — The Three-SKU Ladder

Per D16, published in full from day one. Each row names the personas it activates (D1), the price,
the modelled COGS at optimized rates (R42), and the resulting gross margin.

| SKU | Personas live | Price (₹/student/mo) | COGS (₹, opt.) | Gross margin |
|---|---|---|---|---|
| **Core** | P1 governed tutor + full governance rendering | **30** | 1.9 – 3.06 | **90 – 94%** |
| **Institution** | + P2 faculty ops, P3 compliance | **50** | 2.1 – 3.4 (A-7 +10%, `Low`) | **93 – 96%** |
| **Platform** | + P4 management intelligence, P5 lifecycle, + aggregate state channel | **100** | 2.3 – 3.7 (A-7 +20%, `Low`) | **96 – 97%** |

**The A-7 caveat is load-bearing and stated in the same breath as the margin.** Institution and
Platform COGS apply R42's A-7 persona-activation multiplier (+10%/+20%), which is **unmeasured**
(`Low`). The margins above are therefore modelled, not measured, for the two upper SKUs. R44 must
not cite the ₹100 margin as fact until A-7 is measured (OI-4). Core's margin rests only on
measured/published inputs and is the one margin quotable internally without qualification.

**Why three, not two or a range.** A two-SKU model (₹30/₹100) leaves ₹50 — the actual pitch —
unanchored. A range invites "why not the bottom of it?" Three fixed points make ₹50 a defined
50% concession from a published anchor, and make ₹30 legible as a deliberate public-interest floor
rather than a negotiating position. The ladder maps one-to-one onto persona gates already built,
so every SKU is demonstrable today (D1), not roadmap-dependent.

## §4 — The Value Spine (why the price holds without citing cost)

D3's original rationale — "₹30–50 is thin-margin-positive" — is dead at optimized COGS (D23,
R42 §13.1). It is replaced, not softened.

**The price buys probe-verified comprehension on an instrument we own (D10).** Because the
syllabus overhaul invalidates every incumbent baseline (A3), no competitor holds a comprehension
measurement. We do — the immutable ledger's probe pass-rates. The pricing claim is therefore:
*you are paying for measured learning, verified on an instrument no competitor possesses, inside a
custody guarantee that leaves a proof (ADR-P006).* Not tokens. Not compute. Outcome.

**This is why the margin is not the story and must never become it.** The margin is a consequence
of the architecture (small governed models, ₹4,000/mo fixed cost). Leading with it, or defending
price with it, converts a value sale into a cost-plus negotiation the buyer wins (R42 §14). The
margin is an *internal* fact that funds speed (R44); it is never a *pricing argument*.

## §5 — Deployment-Priced Variants

The price ladder (§3) is invariant across topology. What changes by topology is *who owns the
hardware and where the custody guarantee sits* (ADR-P006), and therefore which budget line the
customer draws from.

| Topology | Who hosts | Custody | Budget line | Price treatment |
|---|---|---|---|---|
| T0 / T1 (managed) | Quintuple, in-India | Prevention ("the database makes it impossible") | Government recurring **OpEx** | Per-student SKU as published; GeM-listable SaaS line |
| T2 (customer cloud) | Customer VPC | Prevention | Customer OpEx | Per-student SKU; customer's cloud bill separate |
| T3 (customer on-prem) | Customer data centre | **Detection** ("...without leaving a proof") | Customer **CapEx** (silicon) + platform OpEx | Per-student SKU **unchanged**; hardware on the state's capital line, outside our BOM (D6) |

**The T3 CapEx variant is a procurement weapon, not a discount.** In Indian government
procurement, capital expenditure against a school-infrastructure line often clears faster than
recurring OpEx. T3 lets a state buy the sovereignty story — data never leaves the building,
physical auditability, the credential-handover demo made tangible — and put the GPU on its own
CapEx line, while our platform revenue stays per-student and our capital intensity stays zero.
The honest custody restatement (detection, not prevention) travels with it, always (ADR-P006 D3.4).

## §6 — GeM Listability & Procurement Fit

The per-student SKU is structured to list on GeM (Government e-Marketplace) as a SaaS/per-user
subscription line — the mechanism a state education department uses to procure without a bespoke
tender. Key structural choices:

- **Unit of sale = one student, one month.** Maps to how budgets are appropriated (per-student
  allocations) and how pilots scale (district → multi-district on a headcount line).
- **No setup fee at Core.** Onboarding and teacher training are bundled (R48 authors the model).
  A setup fee reads as a barrier in a pilot MOU; it is folded into the per-student rate at scale.
- **Annual and multi-year terms.** B2G contracts are multi-year by nature; the do-not-ratchet rule
  (D16) means the entered price holds for the term. Multi-year is a continuity signal, not a discount.
- **Tender-writable spec.** Where a tender is required rather than GeM, the governance requirements
  ADR-P006 makes provable become tender clauses only we meet (D8 — the category is born at the first
  tender containing governance requirements only we satisfy).

## §7 — The B2B Anchor (₹150–200)

Private schools are priced on **tuition displacement**, not cost (D3): a governed tutor that
demonstrably improves comprehension is worth a fraction of a tuition or coaching fee, and priced
against that value. Two functions, both structural:

1. **Funds fixed cost.** At ₹4,000/mo fixed (R42), a handful of B2B schools cover the entire
   company's fixed base — break-even is ~26 students (D22). B2B is not the volume play; it is the
   cash floor under the B2G volume play.
2. **Manufactures the anchor proof.** D3 makes the ₹150–200 anchor citable only after 2–3
   transacted B2B schools. Those transactions are what convert "we could charge ₹150" from a claim
   into a reference. Until then the anchor is `Low` and non-citable.

B2B is where PMF rungs 2–3 (D9) are proven fastest: private schools sign in weeks, not the
12–24-month B2G cycle. The B2B motion is the proof engine; the B2G motion is the scale engine.

## §8 — The State Channel (₹5–15 Cr/state/yr)

The third revenue leg (D5): an aggregate-intelligence contract with the state education department,
priced as an annual platform contract, not per-student. It sells the P4/P5 aggregate reasoners —
system-wide comprehension analytics, dropout-risk signal, curriculum-efficacy measurement — over
the state's own data, on the k-floored aggregate channel already built.

- **It is a line free tools cannot offer.** DIKSHA gives a state content; it does not give the
  state a governed, provable, real-time measurement of comprehension across its whole system.
- **It is a concentration hedge.** Year-1–2 rupees that do not depend on per-student volume ramping.
- **It is priced on the value of the decision it informs**, not on COGS (the aggregate reasoners
  are periodic, not per-turn; their marginal cost is near-zero, R42 A-7).

Pricing band ₹5–15 Cr/state/yr is `Low` (modelled) pending the first state conversation; it scales
with system size and the number of P4/P5 reasoners activated.

## §9 — Pilot-to-Scale Price Path (without ratcheting)

D16 forbids "pitch low, grow the price." The scale path is therefore expressed as **scope
expansion at a fixed rate**, never a rate increase:

- **Pilot** (single district, MOU): Core or Institution SKU at the published rate, fixed term.
  The pilot proves PMF rung 4 (procurement fit, D9) at the real price — not a discounted one that
  sets a low reference.
- **Scale** (district → state): same per-student rate; revenue grows with headcount, not price.
  A state that wants more capability moves *up the SKU ladder* (Core→Institution→Platform), which
  is a scope upgrade at a published price, not a renegotiation.
- **The only price that ever "increases" is the customer choosing a higher SKU** — and that price
  was published on day one. There is no path on which the buyer discovers we raised the number.

## §10 — What This Fixes and What It Leaves Open

**Fixed here:** the SKU structure, the value spine, the deployment-priced variants, GeM fit, the
B2B anchor logic, the state-channel pricing basis, and the non-ratcheting scale path.

**Left open (declared, not masked):**

| ID | Open input | Blocks | Owner |
|---|---|---|---|
| OI-4 (from R42) | A-7 persona-activation marginal cost — gates Institution/Platform margin claims | R44 ₹100-tier margin | Brain |
| OP-1 | B2B anchor citability — needs 2–3 transacted schools (D3) | External use of ₹150–200 | Founder (sales) |
| OP-2 | State-channel band ₹5–15 Cr — modelled, pending first state conversation | State term sheet | Brain/Founder |
| OP-3 | GeM listing mechanics — exact category, T&C, whether direct or via reseller | R46 procurement pathway | R46 |

## §11 — Falsifiers

| ID | If false → |
|---|---|
| PF-1 | If a procurement officer will not accept a published ₹100 anchor as legitimate (reads it as padding) → the anchor defense of ₹50 fails; ladder collapses to a ₹30 negotiation. |
| PF-2 | If A-7 exceeds ~+30% (persona reasoners cost more than modelled) → Platform margin claim weakens; ₹100 still holds on value, not cost. |
| PF-3 | If B2B schools will not pay ₹150–200 (tuition-displacement logic fails) → the fixed-cost floor and anchor proof both weaken; B2G must stand alone. |
| PF-4 | If GeM will not list a per-student SaaS education line → procurement routes through bespoke tender only; slower, R46's problem. |
| PF-5 | If a state will not buy aggregate intelligence as a separate line → the three-leg model becomes two-leg; concentration hedge lost. |

## §12 — Commercial-Ready Status (PMO §2.1)

| Criterion | Status |
|---|---|
| (1) Stated model | ✅ §3–§9 |
| (2) Quantified, assumptions declared + confidence-tagged | ✅ §3 (A-7 `Low` flagged), §8 (`Low` flagged) |
| (3) Procurement-pathway fit | ◑ §6 states GeM fit; the pathway itself is R46 |
| (4) Linked falsifiable proof rung (D9) | ✅ §7 → rungs 2–4 |
| (5) No open input masked as fact | ✅ §10, §11 |

**R43 is `living` as of the G1 gate (S-61).** Its open inputs are dispositioned: OI-4 is informational for R43's purpose; OP-1/OP-2 are declared, not blocking the structure. It promotes to `lock` only when OP-1 (B2B anchor citability) closes. It is not externally citable at any status (Register A).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-07-11 | Promoted `draft`→`living` at the G1 gate (S-61). Open inputs dispositioned (OI-4 informational; OP-1/OP-2 declared non-blocking); §12 promotion sentence corrected forward. No pricing verdict changed. Register A; not externally citable. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-07-11 | Initial draft (S-60). First pricing artifact. Publishes the three-SKU ladder (₹30 Core / ₹50 Institution / ₹100 Platform) per D16 as the persona-activation architecture priced, with the do-not-ratchet rule. Sets the value spine (D23/D10) explicitly over cost, and states why the 80–97% margin must never become the pricing argument (R42 §14). Introduces the deployment-priced variants — managed OpEx vs T3 customer-CapEx with the honest detection restatement (ADR-P006 D3.4/D6) — the price ladder invariant across topology. Structures GeM listability (per-student unit, no Core setup fee, tender-writable governance clauses). Authors the B2B anchor (₹150–200 tuition-displacement, citable only after 2–3 transacted schools, D3) as fixed-cost floor + anchor-proof engine, and the state channel (₹5–15 Cr/state/yr aggregate intelligence, D5) as the third leg. Expresses the pilot-to-scale path as scope expansion at a fixed rate — the only price that "rises" is the customer choosing a higher published SKU. Four open inputs (OI-4 carried, OP-1/2/3), five falsifiers. Register A; not externally citable. Depends on R42 + ADR-P006 (both `living`) + D2/D3/D16. | Founder (AG) — with Chief Product Architect |