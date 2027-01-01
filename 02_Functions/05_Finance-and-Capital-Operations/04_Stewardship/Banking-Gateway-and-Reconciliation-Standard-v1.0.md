---
title: "Banking, Gateway and Reconciliation Standard v1.0"
type: control-standard
status: draft
version: v1.0
last_updated: 2027-01-02
review_cycle: 180d
review_owner: cfopod
last_reviewed: 2027-01-02
review_triggers: [gateway-change, chargeback, signatory-change, ca-advice]
owner: Anand Ganesan (Founder & MD)
function: 05_Finance-and-Capital-Operations
classification: Closed IP
access: full-read-all-team
persona_routing: [cfopod, masterpod]
related:
  - "[[Revenue-Recognition-Policy-v1.0]]"
  - "[[Authorisation-Matrix-v1.0]]"
cadence: "reviewed half-yearly"
measure: "gateway settlement reconciled to the rupee, every month"
vault_path: "Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/04_Stewardship/Banking-Gateway-and-Reconciliation-Standard-v1.0.md"
tags: [finance, banking, razorpay, reconciliation, controls]
---

# Banking, Gateway and Reconciliation Standard v1.0

**Where the money enters, and how we prove it did.**

With Razorpay collecting ₹118.27 crore including GST in CY2027, **the gateway is the company's front door.** Almost every rupee arrives through it, every rupee carries a fee, and every settlement arrives two days later — net, with a deduction, and in a batch that matches a report nobody has read.

## Operating Card

| | |
|---|---|
| **Owner** | cfopod |
| **Trigger** | Every settlement; every refund; every chargeback; month end |
| **Inputs** | Razorpay settlement report, bank statement, invoice register |
| **Output** | Every settlement matched to the invoices it represents, and the fee accounted for |
| **Cadence** | Daily check; weekly refund review; monthly reconciliation by the CA |
| **Measure** | Zero unreconciled settlements at month end |

---

## §1 — The accounts

| Account | Purpose | Rule |
|---|---|---|
| **Current account** | The only operating account | All receipts and payments |
| **Razorpay merchant account** | Collections only | Settles **only** to the current account |
| **No second bank account** | — | Opening one requires a written Founder decision recorded in the Authorisation Matrix |

**§1.1 No cash. No personal account. Ever.** Not for a refund, not for a vendor, not for a convenience.

**§1.2 Access is not authority.** The CA has **view-only** access to the bank and the gateway. View access supports reconciliation; it confers no power to pay.

## §2 — Settlement mechanics

| Element | Standard |
|---|---|
| Settlement cycle | T+2 by default; confirm the contracted cycle in writing |
| Settlement basis | **Net** — gross collections less gateway fee and applicable GST on the fee |
| Destination | Current account only |
| Settlement ID | Recorded against every invoice it discharges |
| Failed settlements | Reported to the Founder the same day; investigated within one working day |

**§2.1 The trap that catches small companies:** the bank shows a *net* settlement; the ledger records *gross* revenue and a *fee expense*. If the difference is never reconciled, the fee account drifts and nobody notices until an auditor asks. **Every settlement is matched gross, with the fee split out.**

## §3 — Refunds

| Rule | Detail |
|---|---|
| Window | **15 days cooling-off**, per published policy |
| Authority | Founder, per the Authorisation Matrix |
| Recording | Reduces the transaction price; releases the deferred balance |
| Timing | Initiated within 2 working days of approval; tracked until the gateway confirms |
| Reserve | 3% refund liability until the first cohorts establish the real rate |
| Out-of-policy refunds | Founder decision, recorded with the reason |

**§3.1 A refund is not a favour.** It is a contractual outcome with a clock. **A refund stuck in a queue is a review on a public site.**

## §4 — Chargebacks and disputes

| Step | Standard |
|---|---|
| Notification | Reviewed within 24 hours |
| Evidence pack | Enrolment confirmation, access logs, communication, policy acceptance |
| Response | Within the gateway's deadline, always |
| Recording | A chargeback is a cost in the month it is raised, never netted silently |

**§4.1 The evidence pack is built at enrolment, not at dispute.** If it does not exist when the chargeback arrives, the case is lost by default.

## §5 — The monthly reconciliation

Performed by the **external CA**, signed, and filed.

| Check | What it proves |
|---|---|
| **Bank statement to ledger** | Completeness — every rupee in the bank is in the books |
| **Razorpay settlement to invoices** | Existence — every settlement represents a real sale |
| **Gateway fee to expense** | Accuracy — the fee is recorded, not absorbed |
| **GST collected to GST payable** | Classification — 18% is a liability, not revenue |
| **Deferred revenue movement** | Cut-off — the right revenue in the right month |
| **Refunds to refund liability** | Completeness of the refund trail |

**§5.1 Any unreconciled item above ₹10,000 is reported to the Founder in writing and resolved before the next close.**

## §6 — Retention and access

| Item | Standard |
|---|---|
| Records | Invoices, settlement reports, refund records — **eight years** |
| Format | Exportable. Never locked inside a vendor's system |
| Access | Founder and CA; read-only for anyone else who needs it |
| Backups | Monthly export of the ledger, stored outside the accounting system |

**§6.1 Exportability is a control.** A gateway that will not give you your own transaction history is a gateway you cannot leave.

## §7 — Daily and weekly rhythm

| Cadence | Check | Owner |
|---|---|---|
| **Daily** | Settlements received as expected; failures flagged | cfopod |
| **Weekly** | Refund queue cleared; chargebacks reviewed; failed payments retried | cfopod |
| **Monthly** | Full reconciliation, signed by the CA | CA |
| **Quarterly** | Gateway fee renegotiated or confirmed; settlement cycle reviewed | Founder |

---

## Open items for the Founder

| # | Item | Recommendation |
|---|---|---|
| 1 | Confirm the settlement cycle in writing with Razorpay | **Do this before launch** |
| 2 | Confirm the 15-day refund window and its authority | As published |
| 3 | Confirm CA view-only access to bank and gateway | Recommended |
| 4 | Confirm the 3% refund reserve until first-cohort data exists | As per the Academy baseline |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2027-01-02 | Created. Account rules, settlement mechanics, refunds, chargebacks, six-check reconciliation, retention, daily rhythm. |
