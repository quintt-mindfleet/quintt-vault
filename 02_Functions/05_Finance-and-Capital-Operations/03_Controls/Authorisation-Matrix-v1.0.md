---
title: "Authorisation Matrix v1.0"
type: control-standard
status: approved
version: v1.0
last_updated: 2026-12-31
review_cycle: 90d
review_owner: Founder
last_reviewed: 2026-12-31
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-31
review_triggers: [headcount-15, investor-money, audit, new-signatory]
owner: Anand Ganesan (Founder & MD)
function: 05_Finance-and-Capital-Operations
classification: Closed IP
access: full-read-all-team
persona_routing: [cfopod, masterpod, chropod]
related:
  - "[[Resource-and-OPEX-Baseline-CY2027-v1.0]]"
  - "[[Numbers-Register-v1.0]]"
cadence: "reviewed quarterly, and at every trigger"
measure: "every payment traceable to an approval, and every month reconciled"
vault_path: "Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/03_Controls/Authorisation-Matrix-v1.0.md"
tags: [finance, controls, authorisation, approval, governance]
---

# Authorisation Matrix v1.0

**Today one person approves and one person pays. That is not a control failure at eight people — it is the only possible control. This document makes it defensible and names the exact moment it must change.**

## Operating Card

| | |
|---|---|
| **Owner** | Founder |
| **Trigger** | Every payment; headcount 15; first institutional money; first audit |
| **Inputs** | The payment request, the budget line, the approval log |
| **Output** | A payment authorised by the right person, and a month reconciled by someone who did not make it |
| **Cadence** | Continuous; reviewed quarterly |
| **Measure** | Every payment traceable to an approval; every month reconciled |

---

## §1 — The four rights

Approval is not one act. Loss happens when these are not distinguished.

| Right | Meaning | Holder today |
|---|---|---|
| **Initiate** | Decides the company needs to pay | Founder, or a lead raising a request |
| **Approve** | Authorises the payment | **Founder only** |
| **Execute** | Moves the money | **Founder only** |
| **Reconcile** | Independently checks what moved, against the record | **External CA — not the Founder** |

**§1.1 The only separation that exists today is reconciliation, and it is the one that catches error.** The Founder initiates, approves and executes; **the CA verifies.** That is a compensating control, not a delegation, and it is recorded as such.

## §2 — Delegation: targets with activation conditions

Tiers exist in the vault. This is where they acquire rupee values — **and an activation state that is honest.**

| Tier | Band | Who, once activated | Status |
|---|---|---|---|
| **T1** | Up to **₹25,000** per decision | Function leads — tools, travel, small purchases within budget | **Not active** |
| **T2** | ₹25,000 – **₹2,00,000** | CBO or a function lead, within an approved budget line, reported monthly | **Not active** |
| **T3** | Above ₹2,00,000 · payroll · capital · contracts · refunds outside policy · related parties | **Founder only, permanently** | **Active** |

**§2.1 Activation is triggered, not granted.** T1 activates at headcount 15; T2 at monthly transaction volume above 100. **Until then every payment is T3**, and pretending otherwise would be the fiction this redesign exists to remove.

## §3 — Never delegated, at any size

1. **Payroll and any salary change** — including the founder's nil salary.
2. **Related-party payments** — Anu, family, or any entity in which the Founder or a shareholder has an interest.
3. **Refunds outside published policy.**
4. **Opening or closing a bank account; changing signatories or the mandate.**
5. **Capital instruments** — anything creating equity or debt.
6. **Settlements, penalties, or anything admitting liability.**
7. **Charitable or political payments.** None are made.

## §4 — The bank mandate

| Rule | Detail |
|---|---|
| **Single signatory** | Below **₹1,00,000** — Founder |
| **Dual authorisation** | **₹1,00,000 and above** — Founder plus the second signatory |
| **Second signatory** | **A. Vimal Christopher (CBO)** — named as **preferred backup**, not as a routine co-signatory |
| **Founder unreachable for 72 hours** | The CBO may authorise **payroll and statutory dues only**, capped at the prior month's run-rate, and records it in the approval log the same day |
| **No other signatories** | No employee, contractor or family member is added without a written Founder decision recorded here |

**§4.1 Why name a second signatory who rarely signs.** Three reasons, and none of them is control today: **contingency** if the Founder is unreachable, **the investor will require it** at closing, and **a mandate change takes weeks** when it becomes urgent.

## §5 — Reconciliation

| Element | Standard |
|---|---|
| **Who** | External CA — **independent of the person who initiates, approves and pays** |
| **What** | Bank statement against ledger; Razorpay settlement against invoices; GST collected against GST paid |
| **When** | Monthly, within ten working days of month end |
| **Output** | A signed reconciliation note, filed, stating what did not match |
| **Escalation** | Any unreconciled item above ₹10,000 is reported to the Founder in writing and resolved before the next close |

**§5.1 The reconciliation is the company's only independent check on cash.** If the CA engagement lapses — the appointment brief targeted September 2026 and its status is unconfirmed — **the company has no independent control at all.** That is the single most urgent item in this document.

## §6 — Payee changes and the call-back rule

**The most common loss in small companies is a vendor's bank details changing by email.**

| Rule | Detail |
|---|---|
| **Any change to payee details** | Verified by a **call-back to a number already on file** — never to a number in the email |
| **Who verifies** | The Founder, personally, regardless of amount |
| **Recorded** | Date, who was spoken to, and what confirmed it |
| **New vendors** | Bank details taken from a signed agreement or an invoice on letterhead, never from an email alone |
| **Card and credential changes** | Same rule |

## §7 — Standing authority schedule

Routine, budgeted, non-discretionary items are paid on schedule without a fresh approval. **Anything outside the schedule escalates.**

| Pre-authorised | Bound | Escalates |
|---|---|---|
| Cloud, TTS and LLM | Within the ₹45–100 L annual budget and the per-learner cap | Any spend above the metered cap |
| Payroll | Approved roster, unchanged month on month | Any new hire or salary change |
| GST, TDS and statutory dues | As computed by the CA | Any notice, penalty or demand |
| Rent, utilities, insurance | Within the approved annual budget | Any new contract |
| Razorpay settlement fees | As per the gateway agreement | Any change to the agreement |

**§7.1 Why this is a control, not a shortcut.** A single approver who personally clears the AWS bill every month is processing, not controlling. **An exception process is the only kind a single person can run at ₹100 crore.**

## §8 — Payment methods

| Allowed | Never |
|---|---|
| **Razorpay**, settling **only to the company current account** | Any settlement or payout to a personal account |
| **Bank transfer** from the current account | Cash payments of any amount |
| **Corporate card** for subscriptions within budget | Any card not in the company's name |

**§8.1 One account.** All receipts and payments move through the company's current account. A second account requires a written decision recorded here.

## §9 — The approval log

One log, every payment, no exception:

| Field | Why |
|---|---|
| Date, payee, amount, purpose | The record |
| Budget line | Which allocation it consumes |
| Approver | Who authorised it |
| Payment reference | The bank or gateway identifier |
| Evidence link | Invoice or approval message |
| Exception flag | Whether it sat outside the standing schedule |

**§9.1 A verbal approval is not an approval.** An approval exists when it is written somewhere the log can point at.

## §10 — Control matrix — what the diligence conversation asks for

| Assertion | Control | Evidence |
|---|---|---|
| **Existence** | Every payment has an invoice and an approver | The log |
| **Completeness** | Every bank line appears in the ledger | Monthly reconciliation |
| **Accuracy** | Amounts agree to invoice | Reconciliation note |
| **Cut-off** | Receipts and costs land in the right month | Close calendar |
| **Occurrence of revenue** | Collections tie to enrolment | Razorpay to register |
| **Classification** | Revenue against deferred revenue | Revenue recognition policy |

**§10.1 This table is the artefact that shortens a diligence meeting.** Not a bigger finance team — **a written statement of which control covers which risk, and evidence it ran.**

## §11 — Triggers that change this document

| Trigger | What opens |
|---|---|
| **Headcount above 15** | T1 activates |
| **Monthly transactions above 100** | T2 activates; payroll onto a system |
| **First institutional money** | Dual signatory made active, not contingent; bank mandate amended |
| **First audit or diligence** | The control matrix in §10 is tested rather than asserted |

## §12 — Refusals

1. **No payment without an approval in the log.**
2. **No payee change without a call-back.**
3. **No cash.**
4. **No personal account, ever, for any reason.**
5. **No approval by the person who reconciles** — the CA does not authorise.
6. **No delegation recorded here that has not been activated by its trigger.**

---

## Approval record

| Date | Approver | What was approved |
|---|---|---|
| 2026-12-31 | Anand Ganesan (Founder & MD) | CBO as preferred backup · CA reconciles · standing authority schedule · ₹25k / ₹2 L bands · headcount 15 as the T1 trigger |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-31 | Created. Four rights, three tiers with activation conditions, seven non-delegables, bank mandate with a ₹1 lakh dual threshold, CA reconciliation, call-back rule, standing schedule, control matrix. |
