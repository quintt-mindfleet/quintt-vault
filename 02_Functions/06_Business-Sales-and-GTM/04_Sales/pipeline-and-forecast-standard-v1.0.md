---
title: "Pipeline and Forecast Standard"
type: standard
status: living
version: v1.0
last_updated: 2026-12-24
review_cycle: 180d
review_owner: salespod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [stage-change]
owner: Anand Ganesan (Founder & MD)
function: 06_Business-Sales-and-GTM
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - salespod
  - masterpod
  - cfopod
related:
  - "[[business-sales-and-gtm-blueprint-v2.0]]"
  - "[[institutional-playbook-v1.0]]"
  - "[[crm-and-deal-desk-discipline-v1.0]]"
  - "[[pricing-and-packaging-register-v1.0]]"
cadence: "reviewed Monday 09:15 IST; hygiene Friday 20 minutes"
measure: "forecast accuracy against cash collected, by lane"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/04_Sales/pipeline-and-forecast-standard-v1.0.md"
tags: [sales, pipeline, forecast, salespod, operating-doc]
---

# Pipeline and Forecast Standard

**One rule governs this document.** A stage is a claim about evidence that exists, not a claim about how the conversation felt. Everything below is machinery for enforcing that sentence.

> **Operating Card.** **Owner:** salespod (agent), executed by the B.S.G incharge and their reportees. **Trigger:** any account entered, advanced, or lost. **Inputs:** the institutional playbook's stage model, the pricing register, dated artefacts. **Output:** an accurate pipeline register and a weekly forecast of three numbers. **Cadence:** updated as events occur; read Monday; hygiene Friday. **Measure:** forecast accuracy against cash collected.

---

## §1 — One ladder, adopted not invented

[[institutional-playbook-v1.0]] §2 defines eight stages, S0 to S8. That model is canonical. This standard does not replace it, extend it, or renumber it, because a second stage model in the same function is how pipeline truth dies.

| Stage | Name | The claim it makes |
|---|---|---|
| **S0** | Target | We know who they are. |
| **S1** | Conversation | They have spoken, in their own words, about their situation. |
| **S2** | Qualified | They meet the scorecard, and the score is written down. |
| **S3** | Meeting | We know cohort size, timeline, and who decides. |
| **S4** | Proposal | A document is in their hands and a decision date exists. |
| **S5** | Negotiation | Terms are under discussion, with a yes or a named blocker. |
| **S6** | Signed | An instrument exists with a Founder signature on it. |
| **S7** | Scheduled | The cohort is in the calendar with faculty assigned. |
| **S8** | Delivered → Reference | It ran, and outcome data exists. |

**The other lanes use the same spine, with two substitutions.**

*Individual (B2C)* — S0 Target, S1 Invited, S2 Waitlist-confirmed, S3 Offer sent, S4 Paid, S5 Onboarded, S6 Completed, S7 Referred. There is no negotiation stage because there is no negotiation: the price is public and the launch offer is capped at 500 paid bundles or 31 March 2027.

*Government* — S0 to S3 as written, then **S4 Demonstration**, **S5 Departmental review**, **S6 Sanction**, **S7 Deployment**, **S8 Reference**. Government carries no revenue in the six-month plan and is never counted in forecast (§4).

*Studio* — S0 to S4 as written, then **S5 Scoped**, **S6 Engagement letter**, **S7 Delivery**, **S8 Invoice settled**. Studio is a cash bridge, not a pipeline to be built.

---

## §2 — The gate: what artefact proves each stage

A stage advances when a named artefact exists. Not when someone sounds warm. This table is the whole of the discipline, and it is deliberately mechanical.

| Advance to | The artefact that must already exist | Disqualified by |
|---|---|---|
| S1 | A reply, a call note, or a meeting record with their words in it | "They liked the post" |
| S2 | Completed scorecard, ≥3 of 5, stored on the record | A score held in someone's head |
| S3 | Meeting note containing cohort size, start window, and decision path | "They'll revert" |
| S4 | Proposal PDF issued, plus a calendar entry for the decision conversation | A proposal sent with no date |
| S5 | Written response to the proposal: yes with conditions, or a named blocker | Silence, or "positive feedback" |
| S6 | Signed MoU or contract, countersigned by the Founder | A purchase order "in process" |
| S7 | Faculty assigned and a start date both parties have confirmed | A date in our calendar only |
| S8 | Outcome data captured in the proof library | An anecdote used as a case study |

Two clarifications that prevent most pipeline inflation.

**A pilot is not a customer.** The organisation pilot may be described as a pilot in every document, deck, and conversation. It converts to S6 only when a contract for a full cohort is signed. No exception exists for a pilot that is going well.

**A letter of intent is not S6.** An LoI moves an account to S5 with a named blocker attached: the instrument. Nothing else changes.

---

## §3 — What the register holds

Storage is owned by [[crm-and-deal-desk-discipline-v1.0]]; this is the field standard it must satisfy. Nineteen fields, and no account exists without the first eight.

| Group | Fields |
|---|---|
| **Identity** | Account name · city · lane (college / organisation / government / individual / studio) · source |
| **People** | Economic buyer (name and role) · champion · curriculum owner (college) or engineering owner (organisation) |
| **Commercial** | Seat count · list price applied · discount (₹ and %) · instrument type (MoU / PO / contract) |
| **Motion** | Stage · date entered stage · next action · date of next action · owner |
| **Truth** | Evidence link per stage advance · loss reason (if closed-lost) · re-entry date (if parked) |

**The economic-buyer rule.** An account with no named economic buyer cannot pass S2. This single rule removes most fantasy pipeline, because a story with no buyer in it is a story about our enthusiasm.

---

## §4 — Forecasting without a funnel

The playbook's funnel maths is an expectation for a cohort of 240 accounts over eight weeks. It is not a conversion probability, and it must not be turned into one.

**Three forecast classes. That is all.**

| Class | Definition | How it is reported |
|---|---|---|
| **Committed** | Cash received, or instrument signed | A rupee figure. Exact, because it is in the bank or on paper. |
| **Expected** | S4 or S5, with a dated decision conversation agreed by the buyer | A **count**, a **seat range**, and a **cash range**. Never a single figure. |
| **Watch** | S2 or S3, or any stalled record | A count. Never a figure, never in a total. |

**The rule that keeps this honest.** No coefficient is applied to any stage until **twenty closed decisions** exist in that lane — twenty signed or lost, not twenty hoped for. India's institutional sales cycle is long enough that any percentage invented in month two will be revised three times by month six, and each revision trains everyone to ignore the forecast.

When twenty closed decisions exist, the observed conversion rate for each stage is computed, published with its sample size, and applied only to the lane it came from. A college conversion rate never prices an organisation deal.

**Forecast accuracy is the measure, not forecast size.** Each Monday the register is compared with what actually arrived. The gap is reported as a number with no commentary attached on the day, and discussed at the Monday revenue review.

---

## §5 — The stall clock

Policy, ratifiable by the Founder, and deliberately blunt. All three clocks run on the **date of the next action**, not the date of the last contact.

| Condition | What happens |
|---|---|
| No dated next action for **21 days** | Record moves to **Watch** and appears on the Monday list with the days elapsed |
| At S4 or S5, **45 days** with no buyer response | Prospect moves to **Parked**, with a re-entry date 90 days out and a reason recorded |
| **Three** postponed meetings | Record drops to **S2** and is re-qualified, or parked |
| Signed but not scheduled beyond **30 days** | Escalates to the Founder — this is a delivery risk wearing a sales costume |

Parking is not losing. A parked account keeps its history and its re-entry date, receives content, and is re-opened when the date arrives or when the trigger it named occurs. What parking removes is the pretence of movement.

---

## §6 — Closing lost, and why it is compulsory

Every record that reaches S3 or beyond ends in exactly one of three states: **signed**, **lost with a reason**, or **parked with a re-entry date**. "Still open" is not a state after 90 days.

Five loss reasons, and no others. They exist because the distribution across them tells us what to fix.

1. **No buyer** — the champion could not reach a decision-maker.
2. **Timing** — decided to wait for a financial year, a policy, or a leadership change.
3. **Price** — the number was refused, at floor or above.
4. **Fit** — our product does not do what they need, including any request for a school curriculum platform, for placement guarantees, or for curriculum ingestion we have not built.
5. **Us** — we were slow, unclear, or unprepared.

Reason 5 must be recorded honestly when it is true. It is the only one that produces a process change instead of a market observation.

---

## §7 — What the Monday revenue review reads

The 60-minute review in the operating clock opens on this document's output, in this order, and reads nothing else first.

1. **Cash collected last week**, by lane, against the stage the function is meant to be in.
2. **Committed**, as one figure.
3. **Expected**, as count plus range, with the two largest deals described in one sentence each.
4. **Watch list**, with the stall clock applied and one decision per record: advance, re-qualify, park, or lose.
5. **Forecast accuracy** for the previous month.
6. **One thing the register says we are avoiding.**

Item 6 exists because pipeline registers reliably reveal an uncomfortable fact — usually that outreach has stopped, or that every deal is the same size, or that one lane has no records at all. Naming it out loud is cheaper than discovering it in month five.

---

## §8 — Measures

**Primary:** cash collected, by lane. This document contributes to it and never substitutes for it.

**Supporting, all computable from the register:** stage conversion rate · median days per stage · seats per signed MoU · expected-versus-actual variance · proportion of records with a dated next action (target: above 90%) · loss-reason distribution.

**Anti-measures, explicitly suppressed:** number of accounts added, proposals issued, meetings held. Each is an input. A team that optimises proposals issued will issue proposals, which is how the playbook's third anti-pattern — sending a proposal to an unqualified account — becomes a habit.

---

## §9 — Agent specification

**Authority tier:** T2 for stage changes, T1 for everything read or drafted.

| Element | Definition |
|---|---|
| **Trigger** | A logged activity, an inbound reply, a Monday review, or a Friday hygiene cycle |
| **Inputs** | Activity records, stage evidence, pricing register, scorecard |
| **Output** | Updated stage with evidence link, drafted next action, weekly forecast in three classes, stall report |
| **Refusal conditions** | Will not advance a stage without the §2 artefact · will not assign a probability · will not count a pilot as a customer · will not forecast a parked record · will not edit a seat count or price without a source document |
| **Escalation** | Any record above ₹5,00,000 · any request for a discount beyond the register's floor · any account that asks for a school curriculum platform, which is a different product with a different buyer · any loss reason of "us" involving the Founder's own delay |

**T1 autonomous:** reading, summarising, drafting next actions, computing stall days, producing the Monday pack.
**T2 with review:** changing a stage, marking lost, parking a record, editing commercial fields.
**T3 Founder only:** changing a forecast class definition, deleting a record with history, ratifying the stall clock, accepting any discount outside the register.

---

## §10 — What this standard does not do

It does not set prices. It does not qualify accounts — the playbook's scorecard does. It does not store anything — the CRM discipline does. It does not forecast government revenue, because that number has never been real. And it does not reward a full pipeline; it rewards a pipeline that survives contact with an auditor, which in this function means a buyer, a date, and an artefact.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created. Adopts S0–S8 from the institutional playbook, adds lane variants, stage-gate artefact table, three-class forecast with a twenty-decision rule, stall clock, compulsory loss reasons, Monday read order, agent specification. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
