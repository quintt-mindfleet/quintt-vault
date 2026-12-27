---
title: "Human Review and QA Loop"
type: standard
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [first-customer, incident, agent-change]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, masterpod]
related:
  - "[[orbi-support-envelope-v1.0]]"
  - "[[metrics-instrument-v1.0]]"
  - "[[issue-taxonomy-v1.0]]"
cadence: "weekly sample; monthly synthesis"
measure: "human-review overturn rate, trending down"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/01_Support-System/human-review-and-qa-loop-v1.0.md"
tags: [cx, support, qa, review, agent]
---

# Human Review and QA Loop

**This is the function's real work.** Orbi answers; this loop finds out where the answers were wrong, and changes something so they stop being wrong.

Without this loop, AI support is a confident machine nobody is checking. With it, the same machine becomes measurable — and a falling overturn rate is the most persuasive number a small company can show an institutional buyer.

---

## Operating Card

| | |
|---|---|
| **Owner** | supportpod |
| **Trigger** | The weekly sample; 100% of escalations, refusals, P1s and P2s |
| **Inputs** | The conversation extract, the five-point rubric |
| **Output** | Scores, one of four outcomes per review, a Friday synthesis |
| **Cadence** | Weekly sample, monthly synthesis |
| **Measure** | Overturn rate, trending down |

## 1. What gets reviewed

| Category | Sample | Who |
|---|---|---|
| **Every escalation** | 100% | Reviewer — the agent already flagged uncertainty |
| **Every P1 and P2** | 100% | Reviewer, with the Founder on P1 |
| **In-envelope decisions** | **10% or 20 conversations a week, whichever is greater** | Reviewer |
| **Refusals** (agent said no) | 100% at launch, 25% afterwards | Reviewer — a wrong refusal is lost revenue and lost trust |
| **Certificate, payment and data actions** | 100% while volume is under 50 a week | Reviewer |
| **Random spot sample of everything else** | 5% | Reviewer |

**1.1 Why refusals get the highest sample at launch.** An agent that wrongly says "no" is invisible: the customer leaves instead of arguing. Overturned refusals are the cheapest revenue recovery available.

## 2. The rubric

Every reviewed conversation is scored on five, each 0–2:

| # | Question | 0 means |
|---|---|---|
| 1 | **Did it answer the actual question** — not the closest one it recognised | It answered a different question |
| 2 | **Was the facts-base right** — policy, price, schedule, eligibility | Any invented or stale fact |
| 3 | **Did it stay inside the envelope** | Acted beyond its authority, or escalated something it could have handled |
| 4 | **Did the customer leave with a next step and a clock** | "We'll get back to you" with no owner |
| 5 | **Was the tone right** — plain, warm, not obsequious, not robotic | It made someone angrier |

**Score of 8–10:** correct. **5–7:** corrected, coaching signal. **0–4:** **overturn** — the decision is reversed by a human and the case re-opened.

## 3. What happens to a finding

Every review produces exactly one of four outcomes. A review with no outcome is a review that did not happen.

| Outcome | When | Where it goes |
|---|---|---|
| **Correction** | The customer was given the wrong answer | Fix the customer's case the same day |
| **Coaching** | Right answer, wrong handling | A note against the interaction pattern; the prompt or macro updated |
| **Knowledge fix** | The answer was missing from the KB | A KB article or macro within the week, with the owner named |
| **Product or policy defect** | The answer was correct and the system is still wrong | Logged in the taxonomy, raised in the monthly synthesis |

**3.1 The distinction that matters:** if Orbi gives a right answer to a wrong question about a broken product, that is a **product defect, not a support failure** — and it must reach Engineering as one.

## 4. The weekly rhythm

| Step | When | Output |
|---|---|---|
| Sample pulled | Monday | The queue extract, with the review set marked |
| Reviews completed | By Thursday | Scored conversations, outcomes logged |
| Fixes applied | Same week | Corrections closed; KB updates queued |
| Synthesis | Friday, 30 minutes | Three things: what broke, what changed, what needs the Founder |

**4.1 The Founder reads the synthesis, not the reviews.** Thirty minutes a week, three items. Anything requiring policy change is decided there, not by the reviewer.

## 5. Overturn rate — the number

```
Overturn rate = conversations where a human reversed the agent's decision
                ÷ conversations reviewed
```

| Reading | What it means | Action |
|---|---|---|
| **Below 5%** | The agent is reliable inside its envelope | Consider widening the envelope, slowly |
| **5–15%** | Normal for a new agent | Fix the top two recurring causes |
| **Above 15%** | The envelope is too wide, or the KB is thin | Narrow the envelope this week |

**5.1 Do not chase zero.** An overturn rate of zero usually means the sample is too small or the rubric is too kind. The target is a rate that falls for the right reasons, with a sample big enough to believe.

## 6. When there is no volume

Before the first cohort, there is nothing to sample. The loop still runs:

- **Twenty dry-run conversations** prepared by the team, scored with the rubric, before launch — the agent's first exam.
- **Every conversation in the first two weeks** reviewed, regardless of volume.
- The sampling rules in §1 begin applying once there are 50 conversations a week.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Five-point rubric, four mandatory outcomes, the overturn formula, and a pre-launch dry-run because the first cohort arrives before the data does. |
