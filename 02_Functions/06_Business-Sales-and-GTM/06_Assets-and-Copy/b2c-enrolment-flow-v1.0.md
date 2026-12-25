---
title: "B2C Enrolment Flow"
type: operating-flow
status: living
version: v1.0
last_updated: 2026-12-24
review_cycle: 90d
review_owner: Founder
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [payment-provider, legal]
owner: Anand Ganesan (Founder & MD)
function: 06_Business-Sales-and-GTM
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - salespod
  - cfopod
  - legalpod
  - masterpod
related:
  - "[[pricing-and-packaging-register-v1.0]]"
  - "[[business-sales-and-gtm-blueprint-v2.0]]"
  - "[[college-outreach-copy-v1.0]]"
cadence: "per purchase; reconciled weekly"
measure: "paid to onboarded, in hours"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/06_Assets-and-Copy/b2c-enrolment-flow-v1.0.md"
tags: [copy, b2c, enrolment, stage-0, finance, legalpod]
---

# B2C Enrolment Flow

**This is the Stage 0 exit instrument.** The blueprint says Stage 0 ends when "a learner can pay and be invoiced end-to-end". Until this document is executable, there is no Stage 1, because there is no way for the waitlist to become cash.

> **Operating Card.** **Owner:** Founder for the money path, salespod for the learner path, cfopod for the invoice. **Trigger:** a waitlist member replies. **Inputs:** price register, payment instrument, enrolment terms. **Output:** a paid learner, an invoice with GST, and an onboarding date. **Cadence:** per purchase; reconciled weekly. **Measure:** hours from payment to onboarding.

---

## §1 — The eleven steps

A learner moves through eleven steps. The "who" column matters: the first fifty purchases are handled with a human in the loop at every step, and automation is earned by repetition, not assumed.

| # | Step | Who | What must be true to move on |
|---|---|---|---|
| 1 | Invitation sent | salespod drafts, human sends | Learner is on the waitlist; offer terms stated exactly |
| 2 | Reply received | human | Written interest, and the learner states which programme |
| 3 | Offer restated | human | Price, what is included, what is not (§3), and the validity of the launch offer |
| 4 | Payment link issued | Founder (T3 instruments) | Link ties to one programme and one price; no manual amount editing |
| 5 | Payment confirmed | system | Gateway confirmation, not a screenshot |
| 6 | Invoice issued | cfopod | GST invoice to the learner's legal name; sequential number; within 24 hours |
| 7 | Enrolment confirmed | salespod | Written confirmation of access date, schedule, and support channel |
| 8 | Onboarding completed | delivery | First module opened, learner has logins that work |
| 9 | Register updated | salespod | Deal at S5 Onboarded, cash recorded against the individual lane |
| 10 | Completion tracked | delivery | Certificate criteria known to the learner from day one |
| 11 | Referral asked | salespod | One ask, at completion, in writing |

**The 24-hour rule.** Steps 5 to 7 happen inside one working day. A learner who pays and hears nothing for three days has already begun to doubt the product, and the doubt is expensive at ₹17,500.

---

## §2 — The instruments the flow needs

Four instruments. Three do not exist yet, and this section says so rather than pretending.

| Instrument | Status | Owner | Note |
|---|---|---|---|
| Payment link or checkout | **T3 decision required** — provider not yet chosen | Founder | Requirements below; do not build a checkout before choosing |
| GST invoice | Exists as a process, not a template | cfopod | Sequential numbering, learner's legal name, 18% shown separately |
| Enrolment terms | **MISSING** | legalpod | The version archived on 13 November 2026 is **superseded and must not be reused** |
| Privacy notice | **MISSING** | legalpod | Must state what is collected, why, retention, and how to request deletion |

**Payment-provider requirements**, so that any choice can be tested rather than argued about: Indian entity · GST-compliant receipts · UPI and cards · instant settlement visibility · webhook or export that reaches the register without hand-keying · refund path that a human can execute · PCI obligations carried by the provider. Cost is a consideration, not the criterion; the criterion is that finance can reconcile without a spreadsheet built by hand.

---

## §3 — The offer, stated exactly

Copy for step 3, used verbatim. Getting this wrong produces refund requests and arguments about what was included.

> **AI Governance — ₹10,000.** Eight modules, twenty-five lessons, about sixty hours of guided work over six months. Certificate on completion.
>
> **The bundle — AI Governance and Forward Deployed Engineering — ₹25,000, currently ₹17,500 under the launch offer.** Twelve months. FDE is five modules, thirty-six lessons, about 120 hours.
>
> **What the launch price is not:** it is not a discount that can be extended, stacked, or repeated. It runs for the first 500 paid bundles, or until 31 March 2027, whichever arrives first.
>
> **What is not included:** placement, a job, a salary outcome, or a guarantee of either. The certificate is evidence of completion, not of employability.

**Two hard rules.** FDE is **never** sold on its own — the flow must not offer an FDE-only option, at any price, in any wording. And the launch price applies to the bundle only; AG stays at ₹10,000.

---

## §4 — The launch counter

The offer is capped at **500 paid bundles or 31 March 2027**. A cap is only honest if the count is knowable, so three rules apply.

1. **One counter.** Paid bundles, counted from settled payments, maintained in one place. Not "roughly 120", not an estimate from sign-ups.
2. **The count is reviewed weekly**, in the same review as cash. When it is within 50 of the cap, publishing the remaining number is a decision for the Founder, not a content choice.
3. **On the day it closes, the offer page changes the same day** and the next buyer is quoted ₹25,000. An offer that quietly continues after its cap is a false statement about a price, and it is the kind of false statement that gets screenshotted.

**Open item, flagged rather than guessed:** the live site's wording for "first 500" has not been settled. That is a website-copy decision for the Founder, and until it is settled, outbound copy must state the cap in the words of §3 rather than paraphrasing the site.

---

## §5 — The human rule for the first fifty

Automation is a reward for repetition, not a starting position. For the first fifty purchases, a named person performs steps 2, 3, 7, and 11 manually, even where a link could do it. Two reasons, both practical.

The first fifty buyers tell you what the copy failed to explain, and a form does not report a confusion — a person hears it. And the first fifty are the ones who will be asked for referrals, which happens in a conversation, not in an automated email sequence.

**When automation is earned:** after fifty purchases with no unresolved payment or invoicing exception in the last twenty. The trigger is recorded here so that the decision is made on evidence rather than on enthusiasm for building things.

---

## §6 — Failure modes

| Failure | Detection | Response |
|---|---|---|
| Paid, no onboarding | Daily check of settled payments against register | Onboard within 24 hours; the delay is ours, and it is acknowledged as such |
| Paid during the offer at the post-offer price | Weekly reconciliation | Honour the price shown at checkout; never argue about a checkout total |
| Invoice name wrong | Learner raises it | Reissue with a credit note; never edit an issued invoice |
| FDE-only request | Any inbound | Refused, with the reason given plainly: FDE is designed as the second half of a bundle |
| Refund request | Any inbound | **Founder decision.** No refund position has been ratified, so none may be promised in copy, and none refused in writing without the Founder |
| Learner under eighteen | Self-declared at steps 2–3 | Escalate to legalpod and Founder before payment; do not improvise a consent path |

---

## §7 — Agent specification

**Authority tier:** T1 drafting, T2 register write, T3 never for money.

| Element | Definition |
|---|---|
| **Trigger** | Waitlist reply · payment settled · weekly reconciliation |
| **Inputs** | Price register, offer text §3, payment confirmations, register |
| **Output** | Offer restatement, confirmation copy, register update, daily paid-not-onboarded exception list |
| **Refusal conditions** | Will not modify a price or a payment amount · will not issue or void an invoice · will not promise a refund · will not offer FDE alone · will not extend the launch offer · will not paraphrase the cap |
| **Escalation** | Any refund · any price dispute · any under-eighteen learner · any exception unresolved beyond 48 hours · any request to honour a price not in the register |

---

## §8 — Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created. Eleven-step flow, four instruments with three missing, verbatim offer copy, launch-counter rules, human-in-the-loop rule for the first fifty, six failure modes, agent specification. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
