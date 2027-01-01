---
title: "Chart of Accounts and Close Calendar v1.0"
type: accounting-standard
status: draft
version: v1.0
last_updated: 2027-01-02
review_cycle: 180d
review_owner: cfopod
last_reviewed: 2027-01-02
review_triggers: [new-vertical, new-product, ca-advice, audit]
owner: Anand Ganesan (Founder & MD)
function: 05_Finance-and-Capital-Operations
classification: Closed IP
access: full-read-all-team
persona_routing: [cfopod, masterpod]
related:
  - "[[Revenue-Recognition-Policy-v1.0]]"
  - "[[Banking-Gateway-and-Reconciliation-Standard-v1.0]]"
cadence: "reviewed half-yearly"
measure: "twelve closes in twelve months, each within ten working days"
vault_path: "Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/04_Stewardship/Chart-of-Accounts-and-Close-Calendar-v1.0.md"
tags: [finance, chart-of-accounts, close, month-end]
---

# Chart of Accounts and Close Calendar v1.0

**Two things make the books usable: an account structure that answers "which vertical, which function" without a spreadsheet, and a close that happens on the same days every month.**

**The target is twelve closes in twelve months.** A business that closes nine times a year does not know its own numbers, and cannot be audited.

## Operating Card

| | |
|---|---|
| **Owner** | cfopod |
| **Trigger** | Every transaction; month end |
| **Inputs** | Invoices, bank and gateway data, payroll, accruals |
| **Output** | A closed month with a P&L by vertical, a balance sheet and a cash statement |
| **Cadence** | Monthly, ten working days |
| **Measure** | Twelve closes in twelve months, each within ten working days |

---

## §1 — The structure: account × vertical × function

**Every entry carries three dimensions.** Without the third, nobody can answer "what does legal cost us" or "which vertical is losing money".

| Dimension | Values |
|---|---|
| **Account** | 4-digit code, §2 |
| **Vertical** | Academy · Campus · Distribution · Studio · MindFleet · Company |
| **Function** | 01 Strategy · 02 Research · 03 Engineering · 04 People · 05 Finance · 06 Sales and GTM · 07 Operations · 08 Legal · 09 Customer and Product Experience · Delivery |

**§1.1 Delivery is a function value, not a vertical.** Mentors and reviewers belong to Academy, but the *cost* is tagged Function 10 so the delivery ratio can be read without splitting verticals.

## §2 — The chart — minimum viable, about 45 accounts

### Assets
| Code | Account |
|---|---|
| 1000 | Bank — current account |
| 1010 | Razorpay settlement receivable |
| 1020 | Trade receivables |
| 1030 | Prepaid expenses |
| 1040 | Security deposits |
| 1050 | Computer equipment |
| 1060 | Accumulated depreciation |

### Liabilities
| Code | Account |
|---|---|
| 2000 | **Deferred revenue — Academy** |
| 2005 | **Deferred revenue — Campus** |
| 2010 | **Deferred revenue — Distribution** |
| 2015 | Deferred revenue — Studio |
| 2020 | **GST payable** |
| 2025 | **TDS payable** |
| 2030 | Trade payables |
| 2035 | Accrued expenses |
| 2040 | **Refund liability** |
| 2045 | Payroll payable |
| 2050 | Loans and borrowings |

### Equity
| Code | Account |
|---|---|
| 3000 | Share capital |
| 3010 | Securities premium |
| 3020 | Retained earnings |

### Revenue
| Code | Account |
|---|---|
| 4000 | **Academy — individual bundles** |
| 4005 | **Academy — college seats** |
| 4010 | Academy — organisation seats |
| 4015 | **Campus — subscriptions** |
| 4020 | **Distribution — subscriptions** |
| 4025 | Studio — engagements |
| 4030 | Faculty certification (FQP) |
| 4035 | Other income |

### Cost of delivery
| Code | Account |
|---|---|
| 5000 | Mentor and faculty cost |
| 5005 | Assessment and review cost |
| 5010 | **Cloud, TTS and LLM** |
| 5015 | Payment gateway fees |
| 5020 | Certification and materials |
| 5025 | Implementation and onboarding cost |

### Operating expense
| Code | Account |
|---|---|
| 6000 | Salaries and wages |
| 6005 | Contractor and consultant |
| 6010 | Recruitment |
| 6015 | **Marketing — paid acquisition** |
| 6020 | Marketing — content and brand |
| 6025 | Software and tools |
| 6030 | Rent and utilities |
| 6035 | Professional fees — CA, legal |
| 6040 | Insurance |
| 6045 | Travel |
| 6050 | Statutory fees and penalties |
| 6055 | Depreciation |
| 6060 | Bank and gateway charges |

**§2.1 Why these and not more.** Fifty accounts produce four that carry 90% of entries and forty-six that get guessed. **This chart is about 45 and every one of them will be used.**

## §3 — Naming rules

1. **Revenue accounts split by lane, never by customer.** Customer detail lives in the sub-ledger.
2. **Deferred revenue carries one account per vertical.** It is the liability an investor will read first.
3. **Cost of delivery versus operating expense is a hard line.** Mentor cost is COGS; the delivery lead's salary is opex.
4. **No "miscellaneous".** If an entry needs a misc account, the chart is missing an account — add it deliberately.
5. **Marketing splits paid from organic.** The Academy baseline rests on a ₹4.64 Cr paid number; it must be readable.

## §4 — The close calendar

| Day | What | Owner |
|---|---|---|
| **1** | Bank statements downloaded; Razorpay settlement report pulled | cfopod |
| **2** | All receipts recorded and matched to invoices or enrolments | cfopod |
| **3** | Revenue and deferred revenue computed from cohort dates | cfopod |
| **4** | Vendor invoices and expenses recorded | cfopod |
| **5** | Payroll posted; accruals raised; prepayments amortised | cfopod |
| **6** | GST and TDS computed; refund liability reviewed | cfopod |
| **7** | **Reconciliation signed by the external CA** — bank to ledger, gateway to invoices | **CA** |
| **8** | Draft P&L by vertical, balance sheet, cash statement | cfopod |
| **9** | Founder review — variances against plan explained | Founder |
| **10** | **Month closed. Management pack issued.** | cfopod |

**§4.1 The close does not wait for a missing invoice.** An accrual is raised, the month closes, and the invoice is corrected in the following month. **A close that waits is a close that does not happen.**

## §5 — The monthly pack

One page per item, issued on day 10:

| # | Contents |
|---|---|
| 1 | **P&L by vertical** — revenue, cost of delivery, contribution |
| 2 | **Collections vs recognised revenue vs deferred balance** — the three-figure rule |
| 3 | **Cash position and runway** in months |
| 4 | **Opex against the ₹11.44 Cr plan**, by function |
| 5 | **Headcount against the hiring ladder** |
| 6 | **Marketing spend and cost per acquisition**, by lane |
| 7 | **Anything that did not reconcile**, with the resolution |

**§5.1 Item 7 is the one that matters.** A pack that reports only clean numbers is a pack that suppresses the only information a reader needs.

## §6 — Systems

| Requirement | Choice |
|---|---|
| Ledger | **Zoho Books** — GST-ready, auditable, exportable |
| Payments | Razorpay, settling to the current account |
| Payroll | External processor until headcount 15 |
| Spreadsheet | Only for analysis, never as the book of record |

**§6.1 A spreadsheet is not a ledger.** It cannot be relied on by an auditor and it cannot be reconstructed if corrupted.

---

## Open items for the Founder

| # | Item | Recommendation |
|---|---|---|
| 1 | Approve the chart of accounts as the standard | Recommended |
| 2 | Approve Zoho Books as the ledger | Recommended |
| 3 | Confirm day 10 as the permanent close date | Recommended |
| 4 | The CA must sign the reconciliation on day 7 — **engagement to be confirmed** | **Blocking** |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2027-01-02 | Created. Three-dimension structure, 45-account chart, naming rules, ten-day close, seven-item monthly pack. |
