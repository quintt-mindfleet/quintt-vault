---
title: "Research and Intelligence Blueprint v2.0"
type: function-blueprint
status: draft
version: v2.0
canon_version: v2.0
last_updated: 2026-12-26
review_cycle: 180d
review_owner: Founder
last_reviewed: 2026-12-26
review_triggers: [vertical-activation, dpdp-rules, hire, standing-index-stale]
owner: Anand Ganesan (Founder & MD)
function: 02_Research-and-Intelligence
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - researchpod
  - masterpod
  - legalpod
related:
  - "[[Research-Cadence-and-Outputs-v1.0]]"
  - "[[Standing-Index-Registry-v1.0]]"
  - "[[Function-and-Persona-Map-v1.0]]"
cadence: "reviewed half-yearly, and on any vertical activation"
measure: "intelligence consumed, not produced — commissions answered inside their tier"
vault_path: "Quintuple-KB/02_Functions/02_Research-and-Intelligence/Research-and-Intelligence-Blueprint-v2.0.md"
tags: [research, intelligence, blueprint, function]
---

# Research and Intelligence Blueprint v2.0

**Research is the only function judged by what other functions do with it.** A briefing nobody reads is a cost; a scan that changes one pricing decision is the product.

The version this replaces was locked in May 2026. It described two live customer acquisition tracks, a live Distributor OS tenant, an incoming researcher hire and a Series A narrative. None of those are current. The architecture — seven domains, three output types, standing indexes as the compounding mechanism — survives intact. The premises around it do not.

> **Supersedes** `Research-and-Intelligence-Blueprint-v1.0` (locked, May 2026), retained with a supersession banner.

---

## §1 — Mandate

**02 exists so that every decision inside this company is made in a context window somebody actually filled.** Research does not decide; it removes the excuse of deciding blind.

**The measure:** commissions answered inside their tier, and intelligence a consumer cites in a decision they made. **Not** briefings produced — a weekly briefing nobody opens is a function failing quietly.

**The state today:** nil cash, no hires, one vertical about to go live, and a founder who is also the researcher. That last fact is the constraint the whole blueprint is built around: **the function must work at a capacity of one person's attention, or it will not run at all.**

## §2 — Operating reality

| Fact | Consequence |
|---|---|
| **Academy is the only live vertical** | Vertical Intelligence covers one vertical. Distribution, Pharma, Logistics and Collections are dormant and trigger on activation |
| **DPDP enforceable 13 May 2027** | Regulatory monitoring has one date that matters more than any other, and one instrument set (08) it must feed |
| **No hire** | The May blueprint's "incoming Edu OS Researcher" does not exist. Capacity is the Founder's, declared weekly |
| **No Series A** | Quarterly "capital-context intelligence" is out. Research serves the next institutional conversation, not an investor narrative |
| **QUINT and IaaGS are the estate** | Competitive intelligence tracks category position for QUINT and IaaGS, not only for Academy |
| **The claim ceiling** | Any claim the company publishes needs an artefact behind it — research supplies those artefacts, and says when one does not exist |

## §3 — The seven domains

Preserved from v1.0, redefined for one live vertical. Each domain has a folder under `06_Research/` and a standing index that accumulates rather than resets.

| # | Domain | Folder | What it answers | Primary consumer |
|---|---|---|---|---|
| **1** | **Market Intelligence** | `01_Market-Intelligence/` | What is happening in AI governance education and governance-first infrastructure | masterpod, cmopod, salespod |
| **2** | **Regulatory Monitoring** | `02_Regulatory-Monitoring/` | What the law now requires — DPDP first, then sectoral | **legalpod** (primary), masterpod |
| **3** | **Vertical Intelligence** | `03_Vertical-Intelligence/` | What the institution buying Academy actually needs | salespod, masterpod |
| **4** | **Customer Intelligence** | `04_Customer-Intelligence/` | What prospects and learners say, ask and object to | salespod, 09 Customer |
| **5** | **Edu-OS Reconnaissance** | `05_Edu-OS-Reconnaissance/` | What platforms, competitors and institutions are building in education AI | ctopod (dormant), masterpod |
| **6** | **Technical Research** | `06_Technical-Research/` | What the technology can and cannot do | ctopod (dormant), masterpod |
| **7** | **Organisational Learning** | `07_Organisational-Learning/` | What this company learned the hard way, written down once | pmopod, all |

**Boundary rule.** Research does not interpret law — that is 08's institutional memory, and a firm's opinion when engaged. Research answers *what changed*; 08 answers *what we do about it*.

## §4 — Three output types

**1 — Cadence briefings.** Weekly signal scan; monthly cross-domain synthesis; quarterly strategic review. The cadence is the commitment: a missed briefing is a function defect, not a scheduling accident.

**2 — Standing indexes.** One per domain, updated on a committed floor, each treated as the canonical reference for its domain. **This is the compounding mechanism** — the reason research gets cheaper over time instead of restarting every session.

**3 — Commissioned research.** A specific question, from a specific consumer, answered to a stated tier. The commissioning protocol is in [[Research-Cadence-and-Outputs-v1.0]].

**Every output carries:** source and date for each claim · fact separated from inference · a confidence level · and, where a decision is implied, the decision stated plainly.

## §5 — Capacity, honestly

At a capacity of one, the function cannot do all seven domains weekly. So the floors differ by domain, and the floors are the commitment:

| Domain | Floor | Why this floor |
|---|---|---|
| Regulatory | **Monthly** | One date (13 May 2027) and one instrument set depend on it |
| Market | Monthly | Category position moves slowly; monthly catches it |
| Vertical (Academy) | Monthly during launch | The buyer's requirements change fastest here |
| Customer | Continuous, from real conversations | This is sales debrief, not desk research |
| Edu-OS | Quarterly | Competitor building cycles are slow |
| Technical | On commission | Only when a product decision needs it |
| Organisational Learning | On event | When something is learned the hard way |

**What this means in practice:** four domains get a monthly floor, three run on trigger. That is a research function one person can actually operate, which is worth more than seven domains nobody maintains.

## §6 — Refusals

1. **Does not produce a briefing without a consumer.** If nobody asked and nobody will read it, it is a hobby.
2. **Does not state a fact without source and date.**
3. **Does not interpret law.** Reports the change; 08 decides the response.
4. **Does not fill a standing index with a bare link.** A link is not intelligence; the entry says what it means for us.
5. **Does not run a commission outside capacity.** It declines and says when.
6. **Does not suppress a finding because it is inconvenient.** A competitor doing something better is the most valuable output the function has.
7. **Does not publish a claim the company cannot evidence.** The claim ceiling applies to research first.

## §7 — Document set

| Document | Purpose | State |
|---|---|---|
| [[Research-Cadence-and-Outputs-v1.0]] | Commissioning protocol, cadence calendar, event triggers | Reauthoring |
| [[Standing-Index-Registry-v1.0]] | The seven indexes, schema, maintenance floors | Reauthoring |
| This blueprint | Mandate, domains, floors, refusals | v2.0 — awaiting approval |
| `06_Research/*/` | Domain folders and the indexes themselves | Partly exists |

## §8 — Relationship to the other functions

| Function | What research gives | What it needs back |
|---|---|---|
| **08 Legal** | Regulatory changes with dates and sources | The interpretation and the instrument |
| **06 Sales** | Objection handling, vertical requirements, buyer language | What actually came up in conversations |
| **09 Customer** | What learners say after the sale | Themes worth investigating |
| **01 Strategy** | Category movement, competitor posture | The direction the company is committing to |
| **03 Engineering** | Technical feasibility and competitor capability | The decisions that need evidence |

## Change log

| Version | Date | Change |
|---|---|---|
| v2.0 | 2026-12-26 | Reauthored for one live vertical, nil cash and no hires. Seven domains preserved; per-domain floors introduced because seven weekly domains is not a plan one person can run. Series A and the Distributor OS tracks removed. Refusals added. |
| v1.0 | 2026-05-27 | Original: seven domains, three output types, locked with two live acquisition tracks and an incoming researcher. |
