---
title: "Edu OS — Unit Economics & COGS Model (R42)"
type: vertical-kb
status: living
version: v0.3
last_updated: 2026-07-10
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
narrative_register: A (internal)
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-Commercial-Narrative-and-Proposal-Execution-Register-v0.1]]"
  - "[[Edu-OS-ADR-P006-Deployment-Topologies-and-Custody-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Session-Recap-2026-07-09-S-58-stage4-reinit-moat-pricing-tvk]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/09_Commercial/Edu-OS-Unit-Economics-and-COGS-Model-v0.1.md
tags: [edu-os, commercial, unit-economics, cogs, inference-cost, sarvam, topology, stage-4, r42]
---

# Edu OS — Unit Economics & COGS Model (R42)

> **AUTHORITATIVE.** Per PMO §2.3 Track Firewall, `09_Commercial` is the single origin of every
> commercial number in the Edu OS vault. `10_Narrative-and-Proposal` may cite this document and
> may never originate a figure. A number that appears in a deck and not here does not exist.

## §0 — Placement, Authority, Confidence Discipline

- **Governed by** R41 (the Stage-4 plan) and PMO §2.1 (Commercial-Ready bar).
- **Depends on** ADR-P006 (the topology enum). COGS is not a scalar. It is a function of
  topology, tier, model class, and turn shape. A COGS figure without a topology and a tier is
  not a figure.
- **Confidence tags are mandatory and load-bearing.** Every number carries `High | Medium | Low`.
  - **High** — measured from a bill or a meter.
  - **Medium** — sourced from a public rate card or vendor invoice, not yet reconciled to our own usage.
  - **Low** — modelled from a declared assumption. Usable for direction. **Not citable externally.**
- **PMO §2.1(5): no open input masked as a fact.** Where a number's precondition is unmet, the
  condition is stated in the same sentence as the number. Not in a footnote.

**Standing method (R41 §8):** adversarial recomputation before ratification. Every load-bearing
figure below was independently derived, and two prior figures in this domain were found wrong by
exactly that method. One inflated number reaching an advisor discounts everything else in the room.

## §1 — Executive Summary

1. **Fixed infrastructure is ₹4,000/month.** The entire live, in-India, five-service governed
   platform. `High`.
2. **The current architecture is not viable at any price under discussion.** Mistral-Large-class
   default, at the measured turn shape, costs ≈₹551/student-month. That exceeds the ₹100 full-
   platform ceiling by 5.5×, and the ₹150–200 B2B anchor by ~3×. `Low` (modelled).
3. **The optimized architecture is viable, and comfortably so — conditional on one unproven
   claim.** At small-model rates with disciplined output length, COGS lands ≈₹7–18/student-month.
   The condition is that a 30B-class model, *behind the governed substrate*, holds abstain,
   citation, and probe quality. **That has never been tested.**
4. **Model class is the dominant lever, by 30–100×.** Output-token discipline is second (2–3×).
   Prompt caching is a distant third. The optimization ladder recorded in S-58 was misordered.
5. **"Haiku-class default" does not clear ₹30–50.** At $1/$5 per million tokens it lands ≈₹124,
   or ≈₹44 fully optimized. The plan of record was written against an older price point.
6. **OI-1 is closed. Sarvam-30B costs ₹2.5 / ₹1.5 / ₹10 per 1M tokens (input / cached / output),
   denominated in rupees.** At the measured turn shape (A-2) and A-1 = 180, COGS is
   **₹3.06/student-month**; optimized (A-3), **₹1.9**. Public rate card, retrieved 2026-07-10.
   `High` on the rate; `Low` on A-1. Source: Sarvam API documentation, pricing page.
7. **Cost has stopped being a constraint on price.** Every rung of the D16 ladder clears with
   two orders of magnitude of headroom: ₹15 statewide → 80% gross margin at the *unoptimized*
   turn shape; ₹30 → 90%; ₹50 → 94%; ₹100 → 97%. The ₹15–25 statewide pressure zone (A4, OI-8)
   does not sit below optimized COGS. It sits **five to nine times above it.** OI-8 resolves;
   R41 §2's carried anomaly A4 is factually false and owes an amendment at G1 (§13).
8. **The consequence is not comfort — it is that the price rationale must move.** D3 justified
   ₹30–50 as thin-margin-positive. At 90% gross margin that sentence cannot be said to a
   procurement officer who can read the same public rate card we just did. **A cost-grounded
   rationale for a 90%-margin price is an invitation to a cost-plus interrogation we lose.**
   D23 (S-59) already ruled that R43's spine moves from cost to value. This document is the
   evidence that the ruling was not optional. What replaces cost is D10 — probe-verified
   comprehension delta, on the instrument we own — and that instrument has, as of this writing,
   **no data.** The ≥100-student cohort in the carried Stage-3 END-bar is no longer a hardening
   task. **It is the pricing artifact.**

## §2 — Measured Inputs (`High` unless noted)

### 2.1 Fixed infrastructure — actual bills

| Line | ₹/month | Confidence | Source |
|---|---|---|---|
| Fly.io — 4 machines, `bom` region (api, tutor, embed, litellm) | 1,815 | `High` | 32-day bill: $22.62, $0.68/day |
| Fly.io — bandwidth (egress + cross-region private) | 0 | `High` | Every bandwidth line billed $0.00 |
| Supabase — Pro plan | 2,200 | `High` | ~$25/mo |
| **Total fixed infrastructure** | **≈ 4,000** | `High` | |

FX assumption: **₹88 / USD**. `Medium`. All USD figures below convert at this rate.

**The zero-egress line is architectural, not accidental.** Internal-only serving over flycast /
private 6PN generates no billable egress. It is one of the few places where the governance
architecture and the cost architecture are the same decision.

### 2.2 Turn shape — from inference telemetry

Twelve-day window (2026-06-25 → 2026-07-07), Bedrock console:

| Metric | Value | Confidence |
|---|---|---|
| Total tokens | 89.4 K | `High` |
| Input / output | 59.0 K / 30.4 K | `High` |
| Inference requests (derived two ways: 0.0018 req/min × window; and total ÷ per-inference) | **≈ 31–37** | `High` |
| Input p50 / p90 | 2.8 K / 5.8 K | `High` |
| Output p50 / p90 / p95 | 1.0 K / 2.0 K / 3.0 K | `High` |

**Two populations in one meter.** Mean input per inference (1.6 K) sits *below* the request-level
p50 (2.8 K). Mean below median indicates a mass of trivial calls — the per-inference series
bottoms at 4 tokens. Real tutor turns are described by the percentiles; the means are contaminated
by health and evaluation pings. **This model uses p50, never the mean.**

**The measurement is thirty-odd calls.** It establishes turn *shape* with reasonable confidence.
It establishes nothing about volume, concurrency, or duty cycle. Everything derived from volume
below is `Low`.

### 2.3 Public rate cards (`Medium` — list price, not our invoice)

Per million tokens, input / output, Bedrock on-demand, July 2026:

| Model | $ in | $ out | Note |
|---|---|---|---|
| Mistral Large (family) | 4 – 8 | 12 – 24 | **Mistral Large 3 rate is unpublished.** Band spans AWS's own worked example ($8/$24) and third-party trackers ($3/$9). Midpoint $6/$18 used. `Low` |
| Claude Haiku 4.5 | 1.00 | 5.00 | |
| Amazon Nova Pro | 0.80 | 3.20 | |
| Mistral Small | 0.20 | 0.60 | |
| Amazon Nova Lite | 0.06 | 0.24 | |
| Amazon Nova Micro | 0.035 | 0.14 | |
| **Sarvam-30B (ruled core model)** | **unknown** | **unknown** | **§11 OI-1. The load-bearing gap.** |

Structural facts: prompt caching yields up to 90% off *cached input only*; batch inference yields
50% off but **is unavailable to us** (the tutor is real-time); cross-region adds ~10% and is also
unavailable, because residency pins us in-region — correctly.

## §3 — Assumption Register (all `Low` unless noted; each is a falsifier in §12)

| ID | Assumption | Value | Range | Why it matters |
|---|---|---|---|---|
| A-1 | Tutor turns per student-month | **180** | 120 – 240 | **Linear multiplier on all variable cost.** Derived: one SPEC-P003 lesson (Hook → [Content+Activity]×N → Closer → Assessment) generates ≈15–20 tutor calls; 8–12 lessons/month, one subject. **Never counted.** |
| A-2 | Current turn shape | 2,800 in / 1,000 out | — | Measured p50 (§2.2). `High` on shape. |
| A-3 | Optimized turn shape | 2,800 in / **350** out | 250 – 500 | 1,000 output tokens ≈ 750 words *per tutor turn*. That is a lecture. Socratic probing is short. A **pedagogy** decision with a cost consequence, not a config change. |
| A-4 | Cacheable share of input | 40 – 60% | — | System prompt + lesson section are stable within a lesson; **retrieved RAG chunks vary per turn and are not cacheable.** Effective input multiplier ≈ 0.37–0.55 **at frontier-provider cache discounts (~90%). This does not hold for the ruled default provider:** Sarvam's cached input is ₹1.5 against ₹2.5 — a **40%** discount — giving an effective multiplier of **0.76–0.84**. Caching is worth ~12–14% at Sarvam rates, which *strengthens* §7's ranking of it as a distant third lever. An assumption imported from the provider we are leaving; corrected v0.3. |
| A-5 | School duty cycle | **18%** | — | 22 days × 6 hours = 132 of 730 hours/month. Term-time only. Sets all owned-hardware economics. |
| A-6 | Peak-hour concurrency | 1.36 turns/hour/student | — | A-1 ÷ 132 peak hours. Capacity is sized on peak, never on average. |
| A-7 | Persona-activation marginal cost | +10% (Institution), +20% (Platform) over Core | — | P2–P5 reasoners are aggregate and periodic, not per-turn conversational. **Unmeasured.** This assumption is what makes a ₹100 tier carry ~85% margin. It must be measured before R44 cites it. |

## §4 — The Cost Stack

Three layers, never conflated. Conflating them is how a flat model produces a false margin at scale.

| Layer | Scales with | Current | At TN saturation |
|---|---|---|---|
| **L1 — Variable** | turns × tokens × rate | inference | inference (dominant) |
| **L2 — Fixed** | nothing (until it steps) | ₹4,000/mo | — |
| **L3 — Step** | thresholds, discontinuous | none crossed | embed scale-out; pgvector partitioning; DB tier; GPU nodes |

**L3 is where "expansion is architecturally free" stops being true.** D6 (S-58) is correct at the
tenant/platform layer — a new state is a tenant, a corpus, and a config. It is **false at the
infrastructure layer**: the self-hosted embed and single-Postgres pgvector layer face a documented
scale trigger at ~10–20 M rows. R44 must carry a stepped-infrastructure line, not a flat one.
**Corrected claim: expansion is architecturally free, commercially conventional, and
infrastructurally stepped.**

## §5 — Cost per Turn, by Model Class

Method: `(input_tokens × in_rate) + (output_tokens × out_rate)`, then × ₹88/USD.
Confidence `Low` throughout (rate `Medium`, turn shape `High`, arithmetic exact).

| Model | ₹ / turn @ A-2 (current) | ₹ / turn @ A-3 + A-4 (optimized) |
|---|---|---|
| Mistral Large 3 (mid-band) | 3.06 | 1.10 |
| Claude Haiku 4.5 | 0.69 | 0.245 |
| Amazon Nova Pro | 0.48 | 0.17 |
| Mistral Small | 0.102 | 0.037 |
| Amazon Nova Lite | 0.036 | 0.013 |
| **Sarvam-30B** | **0.017** | **0.0091 – 0.0105** |
| Sarvam-105B *(the ungoverned competitor's counterfactual, §8)* | 0.027 | 0.017 |

Sarvam rows are rupee-denominated; `× ₹88/USD` not applied.

## §6 — COGS per Student-Month, by Topology and Tier

Per D16 (founder ruling, S-59) the price ladder is **₹30 floor · ₹50 pitch · ₹100 full platform**,
and it maps one-to-one onto the persona-activation ladder already built and gated (D1):

| Tier | Personas live | Price |
|---|---|---|
| **Core** | P1 tutor + governance rendering | ₹30 – 50 |
| **Institution** | + P2 faculty ops, P3 compliance | intermediate |
| **Platform** | + P4 management intelligence, P5 lifecycle, aggregate state channel | ₹100 |

### 6.1 Core tier — managed API (topology T0 / T1)

At A-1 = 180 turns:

| Model | ₹ / student-month (current) | ₹ / student-month (optimized) | Contribution @ ₹30 | @ ₹50 |
|---|---|---|---|---|
| Mistral Large 3 | **551** | 198 | −168 | −148 |
| Claude Haiku 4.5 | 124 | 44 | −14 | +6 |
| Nova Pro | 86 | 31 | −1 | +19 |
| Mistral Small | 18 | **6.6** | +23 | +43 |
| Nova Lite | 6.5 | **2.3** | +28 | +48 |
| **Sarvam-30B** | **3.06** | **1.9** | **+28** | **+48** |
| Sarvam-105B *(the ungoverned competitor's counterfactual, §8)* | 4.90 | 3.0 | +27 | +47 |

> **Note on a numeric coincidence.** Sarvam-30B costs **₹3.06 per student-month**. §5 prices Mistral
> Large 3 at **₹3.06 per turn**. The two are identical numbers in different units, 180× apart, and
> the coincidence is stated here so that it is not read as a transcription error in either table.

**Finding 1.** D3's ruling — *"Mistral-Large-default and ₹30–50 cannot coexist"* — is correct and
understates the case. At ₹551 the current architecture clears **no** price in the ladder, including
the ₹150–200 B2B anchor. **What is deployed today is a demo substrate, and R42 names it as one.**
This is stated plainly and deliberately: a procurement officer who discovers an unstated ₹551 COGS
behind a ₹30 price concludes we are either innumerate or dishonest.

**Finding 2.** "Haiku-class default," the optimization plan of record, does **not** clear ₹30–50.
Fully optimized it lands at ₹44 — inside ₹50, outside ₹30, with no headroom for the statewide tier.
The plan was written against a superseded price point.

**Finding 3.** The ₹20–25 optimized-COGS design target is reachable — at **Mistral-Small / Nova-Lite
class**, not Haiku class — with substantial headroom.

**Finding 4 — the ₹30 SKU and the ₹50 SKU are not the same commercial object.** The Sarvam-105B
row above is not a model we would deploy. It is the cost line of an ungoverned competitor forced
to a larger model to reach our safety bar. Read it against the ladder: at ₹30, if that competitor's
required class is Haiku-class (₹44 optimized) or worse, **we can price below their cost of goods.**
At ₹50 we cannot — they clear ₹50 comfortably. And against a 105B-class competitor (₹4.90) we
cannot price below cost at any rung.

Therefore: **the ₹30 floor is the moat SKU. The ₹50 pitch SKU is not.** ₹30 is not a concession
extracted by a state; it may be the price at which the category admits no ungoverned entrant.
Whether to price *there* — and what that does to D3's B2B anchor and to the ₹50 the ladder is
built to sell — is a commercial decision belonging to **R43**, and is not taken here.

**This finding also constrains §8.** The moat claim under test is not "our COGS is lower." It is
"our price is below their COGS." The distinction is decided by the arithmetic above, not by the
experiment; the experiment decides only which model class the competitor is forced to. See §13,
amendment 3.

### 6.2 Self-hosted (topology T2 / T3)

Modelled on one H100-80GB: ~1,500 output tok/s sustained under vLLM continuous batching; ₹1.6 L/month
rented in-India (~$2.5/hr). **`Low` — unbenchmarked, and no MLX/vLLM implementation of Sarvam-30B's
sparse-MoE + GQA architecture has been verified to exist.**

| Metric | Value |
|---|---|
| Turns/hour, one H100 | ≈ 15,400 |
| Students supported (sized on A-6 peak, not average) | ≈ 11,300 |
| COGS @ A-5 duty cycle (18%) | **₹15 – 18 / student-month** |
| COGS @ 30% duty (trough backfilled) | **≈ ₹9** |

**The duty-cycle finding.** The largest self-hosted cost lever is not the model. It is **filling the
trough**: 82% of owned capacity idles outside school hours. Running lesson pre-processing, embedding,
and analytics batch jobs overnight on the same silicon is worth roughly 2× on COGS. That is an
engineering decision with a direct commercial payoff, and it belongs on the build track.

**Below ~5,000 students, owning loses to renting** — an idle GPU bills identically to a busy one.

### 6.3 Tier COGS (`Low` — A-7 is unmeasured)

Taking Core = ₹9 (self-hosted, backfilled) to ₹18 (managed, Mistral-Small class):

| Tier | COGS multiplier (A-7) | ₹ COGS | Price | Contribution | Margin |
|---|---|---|---|---|---|
| Core | 1.00 | 9 – 18 | 30 | 12 – 21 | 40 – 70% |
| Core | 1.00 | 9 – 18 | 50 | 32 – 41 | 64 – 82% |
| Institution | 1.10 | 10 – 20 | — (R43) | — | — |
| Platform | 1.20 | 11 – 22 | 100 | 78 – 89 | 78 – 89% |

**A-7 is the assumption that makes the ₹100 tier work.** D1 asserts per-persona right-sizing — each
persona activation cheaper than the last, the inverse of competitor cost curves. It is architecturally
plausible: P2–P5 are aggregate, periodic, k-floored reasoners, not per-turn conversational ones. It is
also **entirely unmeasured**, and R44 must not cite the ₹100 margin until it is.

## §7 — The Four Levers, Ranked by Elasticity

| Rank | Lever | Spread | Nature |
|---|---|---|---|
| **1** | **Model class** | **30 – 100×** | Dominant. Nothing else is within an order of magnitude. |
| **2** | **Output-token discipline** | 2 – 3× | p50 output of 1,000 tokens is a lecture, not a probe. A **pedagogy** change (A-3). |
| 3 | Prompt caching | ≤ 45% | Touches input only; RAG chunks are not cacheable (A-4). |
| 4 | Hard usage cap | linear | Degrades the product. Last resort. |

**This corrects the S-58 optimization ladder** ("Haiku-class default + prompt caching + tiered routing
+ hard usage cap"), which overrates caching and understates both model-class spread and output
discipline. **Owed: an amendment to R41 §2, landing at the G1 gate.** It is recorded here, not
silently applied there.

## §8 — The Load-Bearing Experiment

Everything above converges on one unrun test.

> **Does a 30B-class model, running behind the governed substrate, hold abstention, citation,
> section-scoped re-teaching, and probe quality at the bar the substrate assumes?**

D1 states the causal order: *governance is what makes small models safe.* That claim **predicts**
the answer is yes. Nobody has **tested** it.

The dependency chain, stated so it cannot be forgotten:
small-model quality holds
→ D1 (substrate governance) is proven
→ D7 pillar-1 (cost floor) is derived, not asserted
→ D3 (₹30–50 band) is viable
→ D4 (TN saturation arithmetic) stands
→ R44 (path to ₹100 Cr) stands

Fail the first line and all five fall together. **This is not a cost-optimization ticket. It is the
primary experiment of the business**, and as of this document's authoring it is unowned.

**Cost of running it:** a model-string change in LiteLLM, plus the existing S-56 abstain / cite /
probe test battery against the live corpus. Days, not weeks. It simultaneously produces the measured
COGS that this document currently has to model, and the sovereign-model demonstration that the
Curriculum Design Committee window (R41 §2, A2) wants.

**Corollary on the moat.** D7's first pillar — *"cost floor unreachable by model-layer-governance
competitors"* — is **not an independent moat.** Sovereign weights are Apache-2.0 and free to every
competitor; state compute subsidies are available to every Indian AI startup. When token cost falls
toward zero for everyone, token cost cannot differentiate anyone.

What *does* differentiate: **if an ungoverned competitor must run a 105B-class or frontier model to
reach a safety bar that our substrate reaches with a 30B-class model, then at identical published
rates our cost per unit of safe teaching is 3–10× lower.** That differential survives on a public
rate card and cannot be bought around.

**Amended D7 pillar 1 (owed to R41 §2 at G1):** *"Cost floor — a consequence of substrate
governance, not an independent moat. Defensible if and only if an ungoverned competitor demonstrably
requires a materially larger model to reach the same safety bar."*

Note that the amendment's final clause is the same experiment. Everything in this document points at
one test.

## §9 — Fixed Cost, Break-Even, and a Correction to D5

**Break-even against fixed cost of ₹4,000/month:**

| Segment | Price | COGS | Contribution | Students to break even |
|---|---|---|---|---|
| B2B anchor (D3) | ₹175 | ₹18 | ₹157 | **≈ 26** |
| B2G Core | ₹50 | ₹18 | ₹32 | ≈ 125 |
| B2G floor | ₹30 | ₹18 | ₹12 | ≈ 334 |

**Correction to D5 (S-58).** D5 states *"~3 schools ≈ break-even at ₹4L/mo fixed."* The ₹4 lakh is
not infrastructure. It is a hypothetical salaried team that **does not currently exist**. Actual fixed
cost is ₹4,000/month, and break-even at B2B anchor pricing is **one classroom**, not three schools.

This cuts both ways, and both matter:
- **Better than modelled.** The cash bridge is far shorter than D5 implies. *We do not need capital to
  survive. We need capital to go faster.* That is the strongest sentence available to the fundraise,
  and it is true.
- **Worse than modelled, later.** D5's ₹4 L is a **Year-2 posture** contingent on hires. Carrying a
  future cost structure into a present-tense break-even claim is the same error class as the phantom
  ₹1,000 Cr/year figure corrected in S-58.

**Owed: D5 re-tagged in R41 §2 as Year-2, at the G1 gate.**

## §10 — Scale Economics and the Own-vs-Rent Crossover

At TN saturation (20 lakh students, A-1 = 180 turns), `Low`:

| | Value |
|---|---|
| Turns/month | 3.6 × 10⁸ |
| Variable cost, optimized small-model rates | ≈ ₹1.3 Cr/month |
| Revenue @ ₹30 | ₹6.0 Cr/month |
| **Contribution margin** | **≈ 78%** |
| Owned alternative | ≈ 22 × 8-H100 nodes ≈ ₹68 Cr landed capex |

**The business works while paying full freight for inference.** State-supplied compute is upside, not
a dependency. **A business model contingent on an unsigned government compute allocation is not a
business model.**

### 10.1 Crossover trigger — decided once, here

Own compute only when **all five** hold. As of 2026-07-10: **zero hold.**

1. ≥ 90,000 **paying** students on a single tenant.
2. Managed-API rate > ₹12/student-month at our measured turn shape.
3. Sustained duty cycle > 40% — backfill **demonstrated**, not projected (§6.2).
4. Contracted revenue supporting **debt or lease** finance. **Never equity.**
5. Current-generation silicon, **PCIe not SXM5**, authorized channel.

Fail any one → rent, or use the managed API.

**Two structural notes, and they are the reason this trigger exists.**

**(a) Owning compute is a bet that compute prices stay flat.** Inference cost per token has fallen
~40%/year. Recompute a 2.2-year payback against a price halving every ~18 months and it lands at
end-of-asset-life: you break even with the machine and walk away with nothing.

**(b) Capex ≈ 1× annual revenue reprices the company.** ₹68 Cr of silicon against a ₹72 Cr/year
revenue line is the signature of an infrastructure business (2–4× revenue multiple), not a software
business (10–20×). **We would spend ₹68 Cr to reach ₹100 Cr — and in doing so, reprice the ₹100 Cr.**
It also contradicts D6, the investor headline: expansion stops being a config change the day the first
pallet arrives.

**Corollary (design → commercial).** ADR-P006 D6 places customer-hosted hardware outside the Quintuple
BOM. Where on-prem hardware is genuinely the right product — data never leaves the school, physical
auditability, the credential-handover demo made tangible — it sits on the **customer's capital budget
line**, which in Indian government procurement clears more readily than recurring OpEx. Our capital
intensity is unchanged; their procurement is easier; our margin stays software. The packaging of this
belongs to R43 and is not decided here.

## §11 — Open Inputs (confidence-tagged; none masked as fact)

| ID | Input | Working value | Conf. | Blocks | Owner |
|---|---|---|---|---|---|
| **OI-1** | **Sarvam-30B per-token rate (in / out)** | **CLOSED** — ₹2.5 / ₹1.5 / ₹10 per 1M, rupee-denominated (2026-07-10) | — | — | Brain — vendor rate card |
| OI-2 | Small-model quality behind the substrate (§8) | untested | — | R42 `lock`; D1; D3; D7; D4 | Brain — build track |
| OI-3 | Turns per student-month (A-1) | 180 | `Low` | nothing (informational; see §11.3) | Brain — count one S-56 lesson |
| OI-4 | Persona-activation marginal cost (A-7) | +10% / +20% | `Low` | R44's ₹100-tier margin claim | Brain |
| OI-5 | Mistral Large 3 published rate | $4–8 / $12–24 band | `Low` | nothing (T0 is being retired) | — |
| OI-6 | Sarvam bonus-credit mechanics (one-time vs per-purchase) | DISSOLVED — tiers are bought for throughput, not credits (§11.4) | — | — | Founder |
| OI-7 | Sarvam DPA (ADR-P006 C7) | absent | — | **all real-student traffic**; T1+ | Founder |
| OI-8 | Statewide tier ₹15–25 (A4, S-58) | CLOSED — zone clears at 80% GM | — | — | Brain — resolves on OI-1 |
| OI-9 | Sarvam Enterprise throughput ceiling | Business tier ≈44,000 students at A-1=180, 132 school-hours/mo | Medium | any statewide deployment | Founder — vendor negotiation |

### 11.1 The OI-1 threshold table

Read the Sarvam rate card against this. Assumes A-1 = 180, A-3 turn shape, output priced ≈3× input.

| Goal | Max Sarvam-30B input rate |
|---|---|
| ₹30 breaks even (zero contribution) | ≈ ₹43 / 1M input (~$0.49/M) |
| ₹30 with ₹20 contribution (67% margin) | ≈ ₹14.4 / 1M input (~$0.16/M) |
| ₹15 statewide tier viable (resolves OI-8) | ≈ ₹7 / 1M input |

**Correction to the table above (2026-07-10).** It assumed output priced ≈3× input. Sarvam prices
output at **4×** (₹10 / ₹2.5). Recomputing directly — `COGS = A-1 × (2,800·i + 350·4i) / 1e6 = 0.756i`
at the A-3 shape — the true thresholds are **₹39.7 / ₹13.2 / ₹6.6 per 1M input**, not ₹43 / ₹14.4 / ₹7.
The table was optimistic by ~8%. **Sarvam-30B's ₹2.5 clears all three by 15.9× / 5.3× / 2.6×.**
The correction is recorded rather than silently absorbed; the verdict is unchanged by two orders
of magnitude.

**No FX exposure.** Sarvam bills in rupees. Every other row in §5 required `× ₹88/USD`. Under D16 —
B2G prices do not ratchet; a ₹50 entering an MOU is the price for 3–5 years — a dollar-priced
provider embeds **unhedged multi-year currency risk into a contract that cannot be repriced.**
This is an argument for the sovereign provider that is independent of sovereignty, and it belongs
in R43 and R48.

**Sensitivity.** A-1 is the multiplier on all three thresholds. Halve turns/month and every threshold
doubles. A-1 is currently a guess — but see §11.3: at Sarvam rates the guess no longer decides
anything, and OI-3 is downgraded accordingly.

### 11.2 Status of A4 (S-58 anomaly)

A4 held that the ₹15–25 statewide pressure zone sits *below* the optimized-COGS midpoint.

**A4 is RESOLVED, and it was false.** At the closed OI-1 rate, Sarvam-30B COGS is ₹3.06 at the
*current* turn shape and ₹1.9 optimized. The bottom of the pressure zone — ₹15 — carries an **80%
gross margin without a single optimization applied.** The zone does not sit below COGS; it sits
five to nine times above it. The statewide term sheet has no cost obstruction.

The finding does not travel to R43 as good news. A statewide tier at ₹15 against a ₹3.06 COGS is a
**79% margin on a government contract**, and D16's published ₹100 rate card is the only structure
standing between that number and a cost-plus negotiation. R41 §2 carries A4 as an unresolved
anomaly pointing at R42/R43; it now owes an amendment (§13, amendment 4).

### 11.3 — A-1 sensitivity, and why OI-3 stopped gating

§11.1 warns that A-1 multiplies every threshold. So invert it: at the closed OI-1 rate, what value
of A-1 would break even?

| Price | Breakeven A-1, current shape (A-2) | Breakeven A-1, optimized (A-3) |
|---|---|---|
| ₹15 | **882** turns/student-month | 1,429 |
| ₹30 | 1,765 | 2,857 |

A-1's declared range (§3) is 120–240. **The ₹15 tier survives a 3.7× error in the only unmeasured
multiplier, at the unoptimized turn shape.** 882 turns/month is ≈40 tutor turns per student per
school day — not a pedagogy, and not physically reachable inside a 40-minute period.

**Ruling (Brain, decide-and-inform).** OI-3 is downgraded from **blocking** to **informational**.
It upgrades §11's confidence from `Low` to `Medium` and sharpens §6; it gates no verdict in this
document. R42 reaches `living` on OI-1 alone. `lock` continues to wait on OI-2 (§8).

**The general lesson, recorded.** A number that must be *measured* and a number that must be
*bounded* are different obligations. When the answer clears its threshold by 5×, bound it and move.
When it clears by 1.2×, measure it. OI-3 was correctly treated as blocking while OI-1 was open,
because the *product* of two unknowns was unbounded. One closed; the other stopped mattering.

### 11.4 — Throughput, not price, is the scaling constraint (OI-9)

OI-1 removed cost as a constraint on price. It did not remove capacity as a constraint on scale,
and the two are easily confused. Sarvam's plan tiers are sold on **requests per minute**, not on
rupees.

Sizing on A-6 (peak, never average): 22 school days × 6 hours = **132 hours = 7,920 minutes** per
month. At A-1 = 180 turns/student-month, the student ceiling is exactly `44 × req/min`.

| Sarvam plan | req/min | Student ceiling |
|---|---|---|
| Starter | 60 | ≈ 2,600 |
| Pro | 200 | ≈ 8,800 |
| Business | 1,000 | ≈ 44,000 |
| Enterprise | negotiated | — |

**Three consequences.**

1. **A single large district saturates Pro.** A statewide deployment is an Enterprise negotiation
   before it is anything else, and that negotiation is a **commercial dependency on a vendor**
   (OI-9, Founder). It is not priced today because it is not published today.
2. **The managed tier out-scales owned silicon by ≈4×, at zero capex.** §6.2 sizes one rented
   H100-80GB at ≈11,300 students on the same peak assumption. Business tier carries ≈44,000.
   **D18/D19 strengthen again**, from a direction that has nothing to do with the payback
   arithmetic in §10.1: renting throughput from a compute-subsidised sovereign provider outruns
   owning the machine before the machine is even paid for.
3. **OI-6 dissolves here.** Plan tiers are purchased for req/min. Bonus credits are a rounding
   line on a ₹3.06/student-month COGS. The credit mechanics were never an economics question.

**Falsifier (F-7).** The ceiling above is an average *across* the 132-hour window. Real load bursts
*within* it — a single period bell rings for an entire school at once. If sustained peak exceeds
the school-hours mean by a factor `b`, every ceiling divides by `b`. `b` is unmeasured. `Medium`
confidence, and it degrades toward `Low` as tenant count rises, because burst correlates across
schools sharing a timetable. **The first statewide capacity model must measure `b`, not assume it.**

## §12 — Falsifiers: what must be true

Each line, if false, invalidates a named conclusion. This section exists so that a due-diligence
reviewer finds our own falsifiers before they find theirs.

| ID | Must be true | If false |
|---|---|---|
| F-1 | A 30B-class model behind the substrate holds abstain / cite / probe quality | D1, D3, D4, D7, R44 all fall together. Existential. |
| F-2 | Sarvam-30B input rate < ~₹14 / 1M | ₹30 tier is thin or negative; T2 self-host arrives years earlier |
| F-3 | Turns/student-month ≤ ~240 | Every COGS figure scales linearly upward |
| F-4 | Persona activations are marginal (+10–20%), not multiplicative | The ₹100 Platform tier margin collapses |
| F-5 | Output p50 can be reduced to ~350 tokens without pedagogical loss | The second-largest lever is unavailable; COGS ~2× |
| F-6 | The embed + pgvector layer scales to statewide volume without a rewrite | L3 step costs enter the ₹100 Cr model |

## §13 — Amendments Owed to R41 §2 (recorded here, applied at the G1 gate)

Per R41 §0 gap discipline, a downstream artifact that contradicts a ratified input **escalates; it
does not quietly diverge.** Four contradictions found:

1. **D3** — the ₹30–50 band's *rationale* changes. It cannot be justified as "thin-margin, barely
   covers cost": at optimized COGS the margin is 40–82%. It must be justified on **outcome** —
   D10's probe-verified comprehension delta, on the instrument we own. **R43's spine changes
   accordingly: value-based, not cost-plus.**
2. **D5** — "₹4 L/mo fixed, ~3 schools to break even" is a Year-2 posture, not a present fact
   (§9). Actual: ₹4,000/mo, ~26 students.
3. **D7 pillar 1** — restated, and the restatement is **not** the one §8 derives. §8 argues a
   *ratio*: "if an ungoverned competitor must run a larger model, our cost per unit of safe
   teaching is 3–10× lower." At the closed OI-1 rate that ratio is **1.6×** against a 105B-class
   competitor (₹4.90 vs ₹3.06), and it leaves them holding an 84% gross margin at ₹30. **A cost
   ratio that leaves the competitor profitable at our price is not a moat.** §6.1 Finding 4 states
   the surviving form:

   > **Cost floor — we can price *below an ungoverned competitor's COGS*. Defensible if and only
   > if the ungoverned safety bar requires a model class whose COGS exceeds our published price —
   > not merely exceeds ours.**

   Tested: against a 105B-class competitor it **fails at every rung.** Against a Haiku-class
   competitor (₹44 optimized) it **holds at ₹30 and fails at ₹50.** The ₹30 SKU is therefore the
   moat SKU and the ₹50 SKU is not — a finding that belongs to R43 (§6.1 Finding 4), not here.

   **What the §8 experiment decides is narrower than §8 claims.** It decides *which model class an
   ungoverned competitor is forced to*. It does not decide whether the cost floor is a moat; the
   arithmetic above already did, given that class. **PENDING** a founder ruling on whether §8's
   experiment carries an ungoverned control arm at all — without one, §8 tests capability and
   cannot test D1's causal order. This amendment does not land in R41 until that ruling exists.

   *§8 itself is unamended in this version, and it currently contradicts §6.1 Finding 4. The
   contradiction is left visible and named rather than resolved by a Brain edit to a founder-owned
   ruling. It closes when Arm B is ruled.*
4. **A4 (R41 §2, carried anomaly)** — held that the ₹15–25 statewide pressure zone sits *below* the
   optimized-COGS midpoint. At the closed OI-1 rate (Sarvam-30B, ₹2.5/₹1.5/₹10 per 1M),
   unoptimized COGS is ₹3.06/student-month. ₹15 carries an 80% gross margin. **A4 is false.** The
   zone sits five to nine times above COGS; it has no cost obstruction. The carried anomaly points
   at R42/R43; the amendment is owed at G1.

## §14 — Commercial-Ready Status (PMO §2.1)

| Criterion | Status |
|---|---|
| (1) Stated model | ✅ §4–§6 |
| (2) Quantified economics, assumptions declared and confidence-tagged | ✅ §2, §3 |
| (3) Procurement-pathway fit | ⛔ R46 |
| (4) Linked falsifiable proof rung (D9) | ✅ §8 → rung 2 (outcome) and rung 1 (usage) |
| (5) No open input masked as a fact | ✅ §11, §12 |

**R42 is `living`.** OI-1 is closed; OI-3 is informational (§11.3). It promotes to `lock` only when
OI-2 (the §8 experiment) returns.

**R42 is Register A. Nothing in it is citable outside the building, at any status.** `living` confers
internal authority, never external citability — the two were conflated in v0.2 and the conflation is
corrected here. This document contains a 90%-gross-margin table, a statement that ₹30 may sit below
a competitor's cost of goods, and a named unrun experiment on which the moat depends. Under the R41
§2.3 track firewall, external claims are originated nowhere and derived in R50–R52, which cite Track
09 without reproducing it. A `living` internal artifact that leaks is not a caveat problem. It is a
different document than the one we would have written.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.3 | 2026-07-10 | **Corrective commit. Closes anomaly A9 (S-60): the v0.2 packet described three edits instead of dictating them, and the Vault Agent authored the substance of §13.3, §14, and both CHANGELOG rows. Root cause is packet design, not executor behaviour — the same fault A8 recorded one packet earlier.** Corrected forward, never amended or reverted: (1) §13.3 replaced — the executor's text reinstated §8's causal chain (*"quality holds → cost floor is valid"*), which §6.1 Finding 4, committed in the same commit, refutes; R42 contradicted itself inside one commit. The ruled binary is the *price-below-their-COGS* form; the surviving contradiction with §8 is now named and left visible, pending the founder ruling on the ungoverned control arm. (2) §14 — the executor's *"externally citable at `living`"* deleted. `living` is internal authority; R42 is Register A and is citable nowhere outside the building. (3) §11.4→§11.3 (there was no §11.3); new §11.4 authored, deriving OI-9's throughput ceiling (`44 × req/min`; Business ≈44,000 students; ≈4× a rented H100 at zero capex — D18/D19 strengthen) and giving OI-6's dangling `(§11.5)` reference a real home. New falsifier F-7: the ceiling is a school-hours mean, and intra-window burst `b` is unmeasured and correlates across schools sharing a timetable. (4) §3 A-4 corrected — the 0.37–0.55 effective input multiplier assumes a ~90% cache discount and does not hold at Sarvam's 40%; true multiplier 0.76–0.84, which strengthens §7's ranking of caching as a distant third lever. (5) §6.1 — the ₹3.06/turn vs ₹3.06/student-month unit collision stated so it does not read as a typo. No verdict in this document changes. The v0.2 CHANGELOG row is left unedited: it accurately records what v0.2 did, including the section numbering this version repairs. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-07-10 | Initial draft (S-59). First artifact in `09_Commercial`. Establishes the confidence-tag discipline (High/Medium/Low, with `Low` non-citable externally) and the COGS-as-a-function-of-topology×tier model hung on ADR-P006's enum. Records measured fixed infrastructure (₹4,000/mo, `High`, from Fly + Supabase bills; zero egress by architecture) and measured turn shape (p50 2.8K in / 1.0K out, from a 31–37-request telemetry window, with the mean-below-median contamination noted and the mean discarded). Seven declared assumptions (A-1..A-7), each a falsifier. Three findings: the current Mistral-Large-class architecture costs ≈₹551/student-month and clears no price in the ladder — it is a demo substrate and is named as one; "Haiku-class default" (the S-58 optimization plan of record) does not clear ₹30–50; the ₹20–25 design target is reachable at Mistral-Small/Nova-Lite class. Levers re-ranked by elasticity (model class 30–100× dominant; output discipline 2–3×; caching a distant third), correcting the S-58 ladder. §8 isolates the single load-bearing experiment — small-model quality behind the substrate — and shows D1→D7→D3→D4→R44 all fall together if it fails; derives the amended D7 pillar-1 (cost floor as consequence, not independent moat, since Apache-2.0 weights and state compute subsidies are available to every competitor). §9 corrects D5: fixed cost is ₹4,000/mo, not ₹4L; break-even is ~26 students, not 3 schools; D5 re-tagged Year-2. §10 fixes the own-vs-rent crossover as a five-condition trigger (zero conditions currently hold) and records the two structural arguments against owning: falling inference prices defeat payback, and capex ≈ 1× revenue reprices the company from a software to an infrastructure multiple. Eight open inputs with an OI-1 threshold table for reading the Sarvam rate card; A4 (statewide ₹15–25) re-opened as conditional rather than confirmed. Six falsifiers (F-1..F-6). §13 records three amendments owed to R41 §2 at the G1 gate (D3 rationale, D5 re-tag, D7 pillar-1 restatement) rather than silently diverging. | Founder (AG) — with Chief Product Architect |
| v0.2 | 2026-07-10 | OI-1 closed with Sarvam rate card (₹2.5/₹1.5/₹10 per 1M). §1 updated (cost constraint removed, §8 pointer); §5 Sarvam rows filled; §6.1 Finding 4 (₹30 as moat SKU, §8 constraint); OI-3 informational, OI-8 closed, OI-6 dissolved, OI-9 added (throughput ceiling); §11.1 corrected for 4× output ratio; §11.2 A4 resolved (false); §11.4 added (A-1 bounds, OI-3 downgraded); §13 amendments 3–4; §14 status `living`. Promoted `draft`→`living`. | Founder (AG) — with Chief Product Architect |
