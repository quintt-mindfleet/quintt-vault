---
title: Burn Model v1.0
type: financial-model
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-06-08
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: founder-only
persona_routing:
  - cfopod
  - masterpod
related:
  - "[[Finance-and-Capital-Operations-Blueprint-v1.0]]"
  - "[[CA-Appointment-Brief-v1.0]]"
  - "[[Statutory-Compliance-Audit-v1.0]]"
  - "[[cfopod-Scope-v1.0]]"
  - "[[Strategy-Blueprint-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
vault_path: Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/Burn-Discipline/Burn-Model-v1.0.md
tags: [financial-model, burn, runway, cash-management, finance, p0, cfopod, closed-ip, founder-only]
---
# Burn Model v1.0
> **The canonical burn discipline and runway model for Quintuple Technology Private
> Limited.** Authored as a P0 child of
> [[Finance-and-Capital-Operations-Blueprint-v1.0]] §6.1 (Sub-domain 1 — Burn Discipline
> & Cash Management). This document defines the burn category architecture, the
> three-scenario runway model, the operating rhythm for cash tracking, and the capital
> deployment gate. Actual figures are populated by cfopod + CA once the CA engagement
> is active. The framework is authored now so the structure is correct from day one.
---
## §1 — FOUNDATIONAL PREMISE
### 1.1 Purpose of the Burn Model
The burn model serves one function: to give the Founder an accurate, real-time picture
of how long Quintuple can operate under each revenue scenario. It is not a budgeting
tool. It is not a forecast. It is a discipline instrument — the mechanism that ensures
no capital deployment decision is made without a current runway-impact assessment.
Two rules govern this model absolutely:
**Rule 1 — Actuals vs. projections are never mixed unlabelled.** Every figure in this
model is tagged as either: `ACTUAL` (CA-sourced, month-end confirmed) or
`PROJECTION` (model-sourced, assumptions stated). A single-figure runway number
without this distinction is an incomplete output.
**Rule 2 — No capital commitment is made without a current runway recalculation.**
Any commitment above ₹25,000 (single transaction) or ₹50,000 (cumulative monthly
category) requires cfopod to run a runway recalculation before the Founder authorises.
This threshold is reviewed at CA appointment and set definitively at that point.
### 1.2 Scope Boundary
This model covers: cash outflows (burn) and cash position (runway). It does not cover:
- Revenue projection modelling — owned by Sub-domain 4 Master Financial Model
- Per-vertical P&L — owned by [[Per-Vertical-PL-Framework-v1.0]] (P1)
- Unit economics — owned by [[Distributor-OS-Unit-Economics-Model-v1.0]] (P1)
- Series A financial model — owned by [[Financial-Model-Series-A-v1.0]] (P1)
The burn model is the operational layer. The P1 models are the strategic layer. They
feed each other but do not duplicate each other.
---
## §2 — BURN CATEGORY ARCHITECTURE
### 2.1 Seven Burn Categories
All expenditure at Quintuple is classified into exactly seven categories. No expenditure
is unclassified. The CA maintains this classification in the accounting system.
**Category 1 — People**
Salaries (gross, before deductions), statutory employer contributions (PF when threshold
crossed, Professional Tax employer portion), contractor payments, freelancer fees.
Payroll inputs from Founder / chropod by the 25th of each month.
**Category 2 — Engineering**
Hardware capex (M5/M4 MBP, Mac Mini Pro, future server infrastructure — classified as
capex, not opex; depreciation schedule maintained separately). Cloud infrastructure
(compute, storage, networking). Tooling subscriptions (development tools, AI API costs
during build phase, monitoring infrastructure). Domain and hosting.
*Capex note:* Hardware acquisitions are not expensed in the month of purchase. They are
capitalised and depreciated over the asset's useful life per the Companies Act 2013
Schedule II. The CA maintains the depreciation schedule. The monthly burn figure for
Engineering reflects the depreciation charge, not the cash outflow in the purchase month.
Cash flow tracking separately records the full cash outflow in the purchase month.
**Category 3 — Operations**
Office rent and utilities. Travel (client meetings, conferences). Communications
(mobile, internet). Administrative costs. Insurance.
**Category 4 — Commercial**
Sales and marketing expenditure. CRM and outreach tooling. Content creation costs.
Event and conference costs with a commercial purpose. Paid digital marketing.
**Category 5 — Education Vertical**
Trainer costs for MindFleet Academy (directly tied to Academy revenue — tracked as a
percentage of Academy revenue for margin monitoring). Academy platform infrastructure
costs (separate from Category 2 Engineering to enable Academy P&L isolation).
**Category 6 — Professional Services**
CA retainer (monthly). CS fees (when appointed). Legal retainer (when engaged). Audit
fees (when statutory audit is required). Any other professional advisory fees.
**Category 7 — Miscellaneous**
Any expenditure that does not fit Categories 1–6. This category is reviewed monthly —
any item appearing here more than two consecutive months is reclassified into a defined
category or a new category is proposed to the Founder.
### 2.2 Category Tracking Format
Monthly burn is presented in this format:
| Category | Prior Month Actual | Current Month Actual | MoM Change | YTD Total |
|---|---|---|---|---|
| People | ₹ | ₹ | ₹ (%) | ₹ |
| Engineering (opex) | ₹ | ₹ | ₹ (%) | ₹ |
| Engineering (capex cash) | ₹ | ₹ | ₹ (%) | ₹ |
| Operations | ₹ | ₹ | ₹ (%) | ₹ |
| Commercial | ₹ | ₹ | ₹ (%) | ₹ |
| Education Vertical | ₹ | ₹ | ₹ (%) | ₹ |
| Professional Services | ₹ | ₹ | ₹ (%) | ₹ |
| Miscellaneous | ₹ | ₹ | ₹ (%) | ₹ |
| **Total Monthly Burn** | **₹** | **₹** | **₹ (%)** | **₹** |
*All figures: ACTUAL (CA-confirmed) unless labelled PROJECTION.*
---
## §3 — CASH POSITION TRACKING
### 3.1 Weekly Cash Position
cfopod maintains the weekly cash position in the following format:
| Week ending | Opening cash | Inflows (revenue received) | Outflows (payments made) | Closing cash |
|---|---|---|---|---|
| [Date] | ₹ | ₹ | ₹ | ₹ |
Source: bank statements. Updated every Monday for the prior week.
Any week-on-week cash decrease exceeding 15% of closing cash is flagged to the Founder
within 24 hours.
### 3.2 90-Day Rolling Cash Flow Forecast
The 90-day forecast projects cash position forward under the three-scenario model
(§4). Updated monthly after actuals are confirmed. Format:
| Month | Opening cash | Projected inflows | Projected outflows | Projected closing cash |
|---|---|---|---|---|
| Month +1 | ₹ | ₹ | ₹ | ₹ |
| Month +2 | ₹ | ₹ | ₹ | ₹ |
| Month +3 | ₹ | ₹ | ₹ | ₹ |
*All figures: PROJECTION unless labelled ACTUAL. Assumptions stated in §4.*
---
## §4 — THREE-SCENARIO RUNWAY MODEL
### 4.1 Scenario Architecture
Per [[Finance-and-Capital-Operations-Blueprint-v1.0]] §3A Sub-domain 1, runway is
always presented under three scenarios simultaneously. A single runway figure without
scenario range is an incomplete cfopod output.
**Scenario A — Zero New Revenue**
Assumption: no new revenue is received from the current date. All existing burn
categories continue at the current monthly run rate. This is the conservative floor.
It answers: how long can Quintuple operate if all commercial activity stops today?
**Scenario B — Best-Case Revenue**
Assumption: revenue from active acquisition tracks materialises on the most optimistic
plausible timeline. Distributor OS: first paying customer at Foundation Base plan
(₹19,999/month + 18% GST) within 30 days. Academy: Cohort 1 at ₹10,000 per student
× confirmed enrolments within 60 days. This is the ceiling — not a guarantee.
It answers: how long can Quintuple operate if commercial traction proceeds as planned?
**Scenario C — External Round Close**
Assumption: a defined external capital injection (amount: 🟡 TBC — set by Founder in
the fundraising strategy) closes within the next 90 days. This scenario models what
the round changes about runway and burn capacity. It answers: what does external capital
buy us in operational time, and what burn rate can we sustain post-raise?
### 4.2 Runway Calculation Format
| Scenario | Current cash | Monthly burn (run rate) | Monthly revenue | Net monthly burn | Runway (months) |
|---|---|---|---|---|---|
| A — Zero revenue | ₹ [ACTUAL] | ₹ [ACTUAL] | ₹0 | ₹ [ACTUAL] | [N] months |
| B — Best-case revenue | ₹ [ACTUAL] | ₹ [ACTUAL] | ₹ [PROJECTION] | ₹ [PROJECTION] | [N] months |
| C — Round close | ₹ [ACTUAL + round proceeds] | ₹ [PROJECTION] | ₹ [PROJECTION] | ₹ [PROJECTION] | [N] months |
*Figures populated by cfopod + CA monthly. All projections labelled.*
### 4.3 Runway Alert Thresholds
| Threshold | Action |
|---|---|
| Scenario A runway < 6 months | 🔴 Immediate Founder alert — fundraising posture review triggered |
| Scenario A runway < 9 months | 🟠 Founder briefing within 48 hours — burn reduction options reviewed |
| Scenario A runway < 12 months | 🟡 Flag in weekly masterpod briefing — no immediate action required |
| Scenario A runway > 12 months | ✅ Normal state |
---
## §5 — CAPITAL DEPLOYMENT GATE
### 5.1 Deployment Gate Protocol
No capital commitment above ₹25,000 (single transaction) is made without cfopod running
a runway-impact recalculation showing the post-commitment Scenario A runway.
The recalculation is committed to `07_Operations/Decision-Log/` as a one-line entry:
`[Date] — Capital commitment: [description] · Amount: ₹[X] · Post-commitment Scenario A runway: [N] months · Founder approved: yes`
### 5.2 Capex vs. Opex Gate
Any expenditure above ₹50,000 on a single asset is reviewed for capex classification
before purchase. The CA advises on classification. The Founder approves the
classification before the purchase is made. Misclassification (capex booked as opex)
distorts the burn figure and the runway calculation — both are compromised.
### 5.3 Remediation Cost Integration
The total remediation cost from [[Statutory-Compliance-Audit-v1.0]] §4.3 is integrated
into this model as a one-time outflow in the Professional Services category in the month
remediation payments are made. It is labelled `REMEDIATION — non-recurring` to
distinguish it from the ongoing burn rate.
---
## §6 — OPERATING RHYTHM
### 6.1 Weekly (cfopod)
- Update cash position from bank statements (§3.1)
- Flag any anomaly to Founder within 24 hours
- Check: any capital commitment above threshold made this week without runway recalculation?
### 6.2 Monthly (cfopod + CA)
- CA provides month-end P&L and balance sheet by last working day of month
- cfopod updates the burn category table (§2.2) with confirmed actuals
- cfopod refreshes the 90-day rolling forecast (§3.2)
- cfopod runs the three-scenario runway calculation (§4.2)
- cfopod produces the monthly burn summary for masterpod's weekly Synthesis Mode briefing
  per [[Strategy-Blueprint-v1.0]] §3B.2
### 6.3 Event-Triggered
- Any capital commitment above ₹25,000 → runway recalculation before authorisation
- Any unexpected revenue event (new customer signed) → Scenario B updated
- Any unexpected outflow event (statutory penalty, emergency expenditure) → Scenario A
  recalculated immediately
---
## §7 — AMENDMENT TRIGGERS
1. CA appointment confirmed — populate §2.2 and §4.2 with first actuals
2. First commercial revenue received — activate Scenario B with actuals
3. Capital deployment gate threshold revised after CA consultation — update §5.1
4. External round closes — activate Scenario C with actual round proceeds; this document
   version bumps to v2.0 (Major amendment per blueprint §7.3)
5. New burn category required — Founder approves; §2.1 updated
Amendment authority: Founder. cfopod co-authors §2, §3, §4 updates with CA actuals.
No amendment to §1 (foundational rules) without explicit Founder direction.
---
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-08 | Initial Burn Model authored as P0 child of [[Finance-and-Capital-Operations-Blueprint-v1.0]] §6.1. Defines the seven burn categories (People, Engineering, Operations, Commercial, Education Vertical, Professional Services, Miscellaneous), the capex vs. opex classification protocol for Engineering hardware, the three-scenario runway model (Zero Revenue / Best-Case Revenue / External Round Close), the 90-day rolling cash flow forecast format, the capital deployment gate (₹25K single transaction threshold — provisional pending CA confirmation), and the weekly/monthly/event-triggered operating rhythm. Actual figures are 🟡 TBC — populated by cfopod + CA once engagement is active. Document locks when first full month of actuals is confirmed. | Anand Ganesan (Founder & MD) — authored with AI Chief Architect function |
