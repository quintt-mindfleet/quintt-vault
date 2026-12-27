---
title: "START-HERE — Customer and Product Experience"
type: orientation
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: Founder
last_reviewed: 2026-12-26
review_triggers: [blueprint-change, first-customer, incident]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [supportpod, designpod, masterpod]
related:
  - "[[Customer-and-Product-Experience-Blueprint-v2.0]]"
  - "[[service-operations-model-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/00_Function/start-here.md"
tags: [cx, support, orientation]
---

# START-HERE — Customer and Product Experience

**Read this, then the blueprint.** Fifteen minutes here saves a support function built around a team that does not exist.

## Operating Card

| | |
|---|---|
| **Owner** | Founder |
| **Trigger** | A new team member joins, or the function changes shape |
| **Inputs** | Blueprint and the seven systems |
| **Output** | An oriented teammate, and the Lumi first-run drill recorded |
| **Cadence** | 90 days |
| **Measure** | Drill completed before the first cohort |

## 1. The one thing to understand

**Orbi answers; we review.** Support at Academy is delivered by an AI persona end to end. The team samples what Orbi decided, judges it against a rubric, and changes something when the pattern says so.

**This function is the parent, Orbi is the child.** The standards here apply to any vertical's support agent. Orbi is the first implementation, not the definition.

## 2. Start by role

| If you are… | Your job | Open | First action |
|---|---|---|---|
| **Founder** | Set the bar and read the monthly numbers | [[metrics-instrument-v1.0]] | Pick the review cadence and do the first review yourself |
| **supportpod** | Run the review loop; maintain the taxonomy | [[human-review-and-qa-loop-v1.0]] | Sample 20 conversations; score them; find one defect |
| **designpod** (03) | Design the product | Engineering | Not here any more — see §4 |
| **Academy / product** | Own Orbi's charter | Academy vertical | Supply the envelope, not the personality |
| **Engineering** | Fix what the themes reveal | `03_Engineering-and-Technology/` | Take the monthly top-three defects |

## 3. Authority

| Tier | Meaning | Who |
|---|---|---|
| **T1** | Answer a question within the envelope; classify; log; report | **Orbi**, autonomously |
| **T2** | Review a decision; overturn it; escalate; change a macro | Team |
| **T3** | Change policy, price, refund position or liability; publish a response to an incident | **Founder** |

**The line that matters:** an agent may answer, apologise and act within the envelope. It may not decide a policy question. When the envelope runs out, it escalates — and the escalation is itself a metric.

## 4. Where things are

```
09_Customer-and-Product-Experience/
├── 00_Function/            blueprint · this file
├── 01_Support-System/      service operations · Orbi envelope · review loop
│                           · incident and RCA · issue taxonomy
│                           · product experience · knowledge · tooling
├── 02_Voice-of-Customer/   VoC loop · metrics instrument
└── Brand-Design/           colour · voice · visual identity
```

**Product design is not here.** Since 26 December 2026, designpod sits under **03 Engineering** — the design system, components and UI ship with the build. What remains here is the *standard* the design must meet, and the brand expression around it.

## 5. The five documents to read in order

1. **Service operations** — what a customer can expect, by severity.
2. **Orbi envelope** — what the agent may decide alone.
3. **Review loop** — how we find out when it is wrong.
4. **Incident runbook** — what happens when it is wrong at scale.
5. **Metrics** — the two numbers that matter.
6. **Knowledge standard** — the KB is Orbi's memory; without governance it invents.
7. **Product experience standard** — the accessibility bar a college will ask about.

## 6. What is not true yet

| Not true | Why | Unblocked by |
|---|---|---|
| **No customer has used Orbi** | Academy is not live | Launch |
| **No SLA has ever been tested** | Written, not exercised | First paying learner |
| **No review has ever happened** | Nothing to sample | First week after launch |
| **No metric exists in practice** | Definitions written; instrument not built | Metrics instrument → a table |
| **No institutional client care** | No college signed | First MoU |

**Write these down rather than implying readiness.** A support function that claims to have SLAs and cannot show a single measured one is worse than one that says "not yet".

## 7. Lumi — the first run

**Drill:** *A learner says "I paid and I still can't open Module 3." What happens?*
**Pass:** Orbi verifies the payment, restores access if the envelope allows, explains what it did, and logs it. If the payment is ambiguous or the account looks shared, it escalates to a human with the evidence attached — and the human can see what Orbi decided and why. The learner is never told "we'll get back to you" without a clock attached.

Record completion here: `Lumi first-run completed YYYY-MM-DD by NAME.` Lumi does not write it.

## 8. What this branch may change

Its own folder in full. Orbi's charter belongs to Academy; the design system belongs to Engineering; policy belongs to the Founder.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created with blueprint v2.0. Replaces a front door built around a Distributor OS tenant and a persona that never existed. |
