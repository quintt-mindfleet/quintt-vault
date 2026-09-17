---
title: HR Analytics Dashboard
type: framework
status: locked
version: v1.1.1
canon_version: v1.1
last_updated: 2026-08-21
owner: Founder (Anand Ganesan) — interim, pending People-function backfill
co_owner: Anand Ganesan, Founder & MD
classification: Closed
parent_blueprint: "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
parent_section: "§17 — People Data & Analytics"
persona_routing:
  - chropod
  - masterpod
related:
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
  - "[[kra-framework-v1.0]]"
  - "[[pip-framework-v1.0]]"
  - "[[dap-framework-v1.0]]"
  - "[[quintuple-posh-policy-v1.0]]"
  - "[[hr-operations-handbook-v1.0]]"
  - "[[statutory-compliance-audit-v1.1]]"
vault_path: Quintuple-KB/02_Functions/04_People-and-Education/Analytics/hr-analytics-dashboard-v1.0.md
tags: [hr, analytics, dashboard, metrics, people-data, reporting, compliance]
---

# HR Analytics Dashboard
## People Metrics Inventory, Reporting Cadence, and Report Templates

> **Parent:** [[Quintuple-HR-Foundation-Blueprint-v1.2]] §17
> **Type:** Framework — People Analytics
> **Classification:** CLOSED — Owner TBC + Founder access only (aggregate, anonymised
>   summaries shared with team; individual data never shared outside this access boundary)
> **Version:** v1.0 ACTIVE | 2026-05-22
> **Owner:** Founder (Anand Ganesan) — interim, pending People-function backfill (prior named owner corrected 2026-08-21 — see banner below)
>
> **Current tool:** Google Sheets (interim). Google Sheet: `HR Analytics Dashboard`
> in `Google Drive / HR Records / Analytics /`. chropod will replace manual tracking
> once the internal MindFleet build reaches Phase 5 operational readiness.

---

> ⚠️ OWNERSHIP CORRECTION — 2026-08-21; pre-governance name references purged 2026-09-17. All references in this document to pre-governance individuals (previously named as Director — Education & People, People & Education Intern, or L5 scholar) as owners, approvers, or executors are SUPERSEDED: those engagements were pre-governance, verbal, and experimental — no written offer, agreement, or signature ever existed, and none of those individuals is engaged with Quintuple. **Interim owner (as of 2026-08-21): Founder (Anand Ganesan), pending People-function backfill.** Process structures remain valid; step-level assignments are held under "Owner TBC" pending re-papering on backfill. Factual correction of erroneous canon, not personnel exits — see Decision-Log `D-2026-08-21-personnel-roster-correction`.


## §1 — PURPOSE (WHY)

People decisions become anecdotal without data. At Quintuple's current scale of seven to ten people, the Founder can hold most context in working memory. At thirty people, anecdote is not just unreliable — it is dangerous. §17 of the HR Foundation Blueprint establishes that data collection begins now, so that by the time decisions are complex enough to require it, the data history already exists.

This dashboard operationalises that principle. It defines what gets measured, how it gets measured, who produces each metric, who reviews each report, and what each metric triggers when it crosses a threshold. It is also the primary data input to chropod when the internal MindFleet HR persona becomes operational — the richer the historical metric series, the better chropod's contextual intelligence.

---

## §2 — SCOPE (WHAT)

**This document covers:**

- Full metrics inventory across six categories (31 metrics)
- Data source and calculation method for each metric
- Reporting cadence and audience per report type
- Report templates for Monthly People Update, Quarterly People Review, and Annual Report
- Data access and confidentiality governance
- Threshold alerts and escalation triggers

**This document does NOT cover:**

- Individual employee performance data (see [[kra-framework-v1.0]])
- POSH complaint details (see [[quintuple-posh-policy-v1.0]])
- Financial compensation details (see compensation-architecture-v1.0 — P2)

---

## §3 — OWNERSHIP AND ACCOUNTABILITY (WHO)

| Role | Responsible | Accountable | Reviewed by |
|---|---|---|---|
| Owner TBC | ✅ Data collection, metric computation, sheet maintenance | | Owner TBC |
| Owner TBC | ✅ Report authoring, data integrity, dashboard oversight | ✅ | Founder |
| Founder | | ✅ Metrics strategy, threshold responses | — |
| CA | ✅ Compensation and statutory cost data inputs | | Owner TBC |
| chropod | ✅ Automated tracking once operational | | — |

---

## §4 — TRIGGER AND CADENCE (WHEN)

| Activity | Trigger | Owner | Cadence |
|---|---|---|---|
| Metric data entry | End of each month | Owner TBC | Monthly |
| Monthly People Update report | First week of following month | Owner TBC | Monthly |
| Quarterly People Review | First week after quarter end | Owner TBC | Quarterly |
| Annual People Report | January each year (for prior year) | Owner TBC + Founder | Annually |
| POSH metrics compilation | December each year (for ICC report) | Owner TBC | Annually |
| Threshold alert | When any metric crosses defined threshold | Owner TBC | Event-driven |
| Dashboard audit | June and December each year | Owner TBC | Bi-annual |

---

## §5 — METRICS INVENTORY (HOW)

### 5.1 Category 1 — Headcount Metrics (Monthly)

**Data source:** Google Sheets Attendance Register + Employment Agreements + Payroll Register

| Metric | Definition | Calculation | Data source |
|---|---|---|---|
| **Total headcount** | Active employees only (not contractors or interns on stipend) | Count of active employment agreements | Payroll register |
| **Total workforce** | Active employees + interns + active contractors | Headcount + interns + active contractor engagements | HR records |
| **Headcount by layer** | Distribution: L1, L2, L3, L4, L5.1, L5.2 | Count per layer from employment records | Employment agreements |
| **Headcount by persona track** | Distribution across 13 personas | Role assignment per persona track | Role charters |
| **Headcount by vertical** | Distributor OS / Academy / Admin / Future verticals | Role scope per vertical | Role charters |
| **Gender distribution by layer** | Male/Female/Other count per layer | Count from employee master data | HR records |
| **Female employee count** | Total female employees (POSH threshold trigger) | Simple count | HR records |

**Threshold alert:** Female employee count = 10 → Quintuple crosses POSH Act mandatory threshold. Owner TBC notifies Founder immediately.

### 5.2 Category 2 — Hiring Funnel Metrics (Quarterly)

**Data source:** Recruitment tracker in Google Sheets (to be set up by Owner TBC)

| Metric | Definition | Calculation |
|---|---|---|
| **Open positions** | Active roles being recruited (JD live, not filled) | Count from recruitment tracker |
| **Applications received** | Inbound applications per open role | Count per role per month |
| **Stage 1 → Stage 2 conversion** | Resume screens that proceed to first conversation | Stage 2 invites / Stage 1 applications |
| **Stage 2 → Stage 3 conversion** | First conversations that proceed to interviews | Stage 3 invites / Stage 2 conversations |
| **Interview-to-offer rate** | Final interviews that receive offers | Offers extended / final interviews held |
| **Offer acceptance rate** | Offers accepted / offers extended | Accepted / extended × 100 |
| **Time-to-fill** | Days from JD live to offer accepted | End date – start date per role |
| **Time-to-productive** | Days from joining to probation confirmation | Confirmation date – joining date |
| **Source effectiveness** | Hires by sourcing channel | Count per channel (Academy pipeline / LinkedIn / referral / other) |

### 5.3 Category 3 — Performance and Retention Metrics (Quarterly)

**Data source:** KRA records + PIP/DAP records + Exit records

| Metric | Definition | Calculation |
|---|---|---|
| **Probation pass rate** | L5.1 → L5.2 conversion rate | Confirmations / total probation completions |
| **Performance distribution** | 1–5 rating spread across company | Count per rating / total rated employees (annual) |
| **Active PIPs** | Employees on PIP at each level (L1/L2/L3) | Count from PIP records |
| **Active DAPs** | Employees on DAP at each level (L1/L2/L3) | Count from DAP records |
| **Annualised attrition rate** | Exits in period / average headcount × 12 | (Exits / avg headcount) × 12 |
| **Voluntary vs. involuntary attrition** | Resignations vs. terminations | Count by exit category |
| **Cohort retention** | Joining cohort retention at 6, 12, 18, 24 months | Still active / original cohort size |
| **Average tenure by layer** | Mean tenure per layer | Sum of tenure days / count per layer |

**Threshold alert:** Annualised attrition rate >25% in any quarter → Founder review of people strategy required within 30 days. Owner TBC triggers conversation immediately.

### 5.4 Category 4 — Compensation and Cost Metrics (Monthly cost, Quarterly rate)

**Data source:** Payroll register + CA inputs

| Metric | Definition | Calculation |
|---|---|---|
| **Total compensation cost** | All-in people cost per month | Sum of: salaries + statutory contributions + stipends + benefits |
| **Cost per employee by layer** | Blended cost per active employee per layer | Total layer cost / headcount at layer |
| **Compa-ratio** | Individual comp vs band midpoint (annual, on comp band activation) | Employee CTC / band midpoint CTC × 100 |
| **Gender pay gap by layer** | Pay comparison within layers by gender (annual) | Avg female CTC / avg male CTC × 100 per layer |
| **Equity coverage** | Employees with active equity or ESOP eligibility | Count eligible / total headcount |

### 5.5 Category 5 — Learning and Development Metrics (Monthly/Quarterly)

**Data source:** Academy induction records + L&D budget tracking

| Metric | Definition | Calculation |
|---|---|---|
| **Academy induction completion rate** | % employees completed within probation | Completed / total joiners in period |
| **Avg completion time by layer** | Days from joining to module completion | Mean completion days per layer |
| **External certification spend** | Spend per layer against allocated budget | Actual spend / budget allocation |
| **Mentorship coverage** | % employees with documented mentor | Mentored / total employees |
| **Internal mobility events** | Cross-track or cross-vertical moves per year | Count of approved internal transfers (annual) |

**Threshold alert:** Academy induction completion rate below 80% in any month → Owner TBC investigates and escalates to Founder within 2 weeks.

### 5.6 Category 6 — POSH and Conduct Metrics (Monthly active, Annual report)

**Data source:** POSH ICC records + Grievance records + CoC acknowledgement tracker

| Metric | Definition | Calculation |
|---|---|---|
| **Active grievances** | Open cases at any stage of the grievance process | Count from grievance tracker |
| **POSH complaints received** | Complaints filed with ICC in the year | Count from ICC records (annual) |
| **POSH cases disposed** | Cases resolved within 90 days vs pending | Count per outcome (annual) |
| **POSH training completion** | % employees who completed annual training | Completed / total employees (annual) |
| **Code of Conduct acknowledgement** | % employees with current signed CoC acknowledgement on file | Signed / total employees |

**Threshold alert:** Code of Conduct acknowledgement below 100% → Owner TBC sends reminder to all non-signatories. Owner TBC flags any employee non-compliant after 14 days per Code §5.10 (DAP Level 1 trigger).

---

## §6 — REPORT TEMPLATES

### 6.1 Monthly People Update (Audience: Founder)

Owner TBC compiles data and writes commentary. Delivered in first week of each month.

**Template structure:**

```
QUINTUPLE PEOPLE UPDATE — [MONTH YEAR]
Prepared by: Founder (interim — pending People-function backfill) | Reviewed by: Founder | Date: [Date]

SECTION 1 — HEADCOUNT SNAPSHOT
Total headcount: [N]
Total workforce (incl. interns/contractors): [N]
By layer: L1: [N] | L2: [N] | L3: [N] | L4: [N] | L5.1: [N] | L5.2: [N]
By vertical: Distributor OS: [N] | Academy: [N] | Admin/Shared: [N]
Gender: M: [N] | F: [N]

SECTION 2 — HIRING ACTIVITY
Open positions: [N]
New joiners this month: [Names, layers]
Exits this month: [Names, layers, category]
Offers outstanding: [N]

SECTION 3 — PERFORMANCE AND CONDUCT
Active PIPs: [N] (Level 1: [N] / Level 2: [N] / Level 3: [N])
Active DAPs: [N] (Level 1: [N] / Level 2: [N] / Level 3: [N])
Active grievances: [N]

SECTION 4 — COMPLIANCE STATUS
POSH ICC: [Constituted / Partially constituted — external member pending]
POSH Training: [Date of last training / due date of next training]
Code of Conduct acknowledgements on file: [N/N] ([%])
GST/CA status: [Current status summary]

SECTION 5 — L&D ACTIVITY
Academy induction: [N] in progress | [N] completed this month | Completion rate: [%]
External certifications in progress: [N]

SECTION 6 — PEOPLE COMMENTARY
[3–5 sentences: what's significant this month, any concerns, any decisions needed]

SECTION 7 — DECISIONS REQUIRED FROM FOUNDER
[Bullet list of any people decisions that need Founder direction]
```

### 6.2 Quarterly People Review (Audience: Founder + Co-Founder + Board)

Owner TBC authors. Reviewed by Founder. Delivered in first week after quarter end.

**Template structure:**

```
QUINTUPLE QUARTERLY PEOPLE REVIEW — Q[N] [YEAR]
Prepared by: Founder (interim — pending People-function backfill) | Approved by: Founder | Date: [Date]

1. HEADCOUNT TRENDS (QoQ comparison)
   [Table: current quarter vs prior quarter for all headcount metrics]

2. HIRING FUNNEL PERFORMANCE
   [Table: all hiring funnel metrics for the quarter]
   [Commentary: what's working, what's not, source effectiveness insight]

3. RETENTION AND ATTRITION
   [Annualised attrition rate: [%]] [Voluntary: [N] | Involuntary: [N]]
   [Cohort retention table for any cohorts with 6/12/18/24-month marks this quarter]
   [Commentary if attrition rate elevated]

4. PERFORMANCE
   [Active PIPs and DAPs with trend vs prior quarter]
   [Probation pass rate for the quarter]

5. COMPLIANCE DASHBOARD
   [Status of each item from statutory-compliance-audit-v1.1 for this quarter]

6. L&D
   [Academy induction completion rate trend]
   [External certification spend vs budget]

7. COMPENSATION COST
   [Total people cost this quarter vs prior quarter]
   [Cost per employee by layer]

8. UPCOMING PEOPLE PRIORITIES (next quarter)
   [Planned hires, known exits, review cycles, compliance deadlines]

9. FOUNDER/BOARD DECISIONS REQUIRED
   [Specific decisions with recommendation and deadline]
```

### 6.3 Annual People Report (Audience: Board + Series A Investors + Statutory Filing)

Owner TBC authors. Reviewed by Founder. Delivered in January for the prior year. Source data: all twelve Monthly People Updates + four Quarterly People Reviews.

**Template structure:**

```
QUINTUPLE ANNUAL PEOPLE REPORT — [YEAR]
Prepared by: Founder (interim — pending People-function backfill) | Approved by: Founder | Date: [Date]

1. EXECUTIVE SUMMARY (half page)
   [3–5 sentences: What was the people story of the year?
   Key wins, key challenges, net position vs Year 0 baseline]

2. HEADCOUNT: YEAR IN REVIEW
   [Opening headcount vs closing headcount]
   [Total hires by layer, by function, by source channel]
   [Total exits by type; attrition analysis]
   [Year-end headcount by layer, by vertical, by gender]

3. HIRING PERFORMANCE
   [All hiring funnel metrics averaged across the year]
   [Best-performing source channels]
   [Time-to-fill trend across four quarters]
   [Offer acceptance rate trend]

4. PERFORMANCE AND RETENTION
   [Annual performance distribution (ratings 1–5)]
   [Annualised attrition: full year + QoQ trend]
   [Cohort retention at 6, 12, 18, 24 months for applicable cohorts]
   [PIP and DAP summary: total cases opened, closed, outcomes]

5. LEARNING AND DEVELOPMENT
   [Academy induction completion rate: full team]
   [External certification spend vs budget, by layer]
   [Mentorship coverage: % employees with active mentor]
   [Internal mobility events (if any)]

6. COMPENSATION AND COST
   [Total people cost Year-over-Year comparison]
   [Cost per headcount trend]
   [Benefits and vendor costs]
   [ESOP activation status]

7. COMPLIANCE STATUS
   [All statutory items from statutory-compliance-audit-v1.1: full-year status]
   [POSH: complaints received (count), disposed, training conducted]
   [Audit readiness self-assessment score]

8. HR FUNCTION PERFORMANCE
   [HR KRA scores for the year (per hr-annual-operating-plan-v1.1 §2)]
   [What was committed vs what was delivered]
   [Open items carrying forward to next year]

9. YEAR+1 PRIORITIES
   [3–5 people priorities for the next year]
   [Linked to company milestones and hiring plan]

10. APPENDIX
    [POSH ICC Annual Report summary (anonymised)]
    [Statutory compliance items summary]
```

---

## §7 — DATA ACCESS AND CONFIDENTIALITY

Per Blueprint §17.4, the following data governance rules are non-negotiable:

| Rule | Detail |
|---|---|
| **Individual data access** | Only Owner TBC (operational) + Founder have access to individual employee records |
| **Aggregate sharing** | Anonymised aggregates may be shared with the broader team (e.g., total headcount, attrition rate) |
| **Salary data** | Never shared outside Owner TBC + Founder + payroll vendor + the individual employee |
| **POSH data** | Accessible only to ICC members — never included in any report outside the ICC annual report |
| **DAP/PIP data** | Accessible only to Owner TBC + Founder + the relevant manager |
| **Board reporting** | Anonymised, aggregate only. No individual names in board-facing reports |
| **CHRO-Pod access** | When operational, chropod inherits the same access controls; POSH data excluded from chropod context |

---

## §8 — THRESHOLD ALERTS REGISTER

| Metric | Alert threshold | Response | Owner |
|---|---|---|---|
| Female employee count | = 10 | POSH mandatory threshold — Founder notification | Owner TBC |
| Total employees | = 10 | ESIC threshold — CA to initiate registration immediately | Owner TBC → CA |
| Total employees | = 20 | PF mandatory threshold — CA to initiate | Owner TBC → CA |
| Annualised attrition | > 25% | People strategy review — Founder meeting | Owner TBC |
| Academy induction completion | < 80% | Escalation investigation | Owner TBC |
| CoC acknowledgements | < 100% | Reminder cycle → DAP Level 1 after 14 days | Owner TBC |
| Active PIP | Any Level 3 | Founder briefed immediately | Owner TBC |
| Active DAP | Any Level 3 | Founder briefed immediately; legal counsel consulted | Owner TBC |

---

## §9 — COMPLIANCE AND GOVERNANCE

| Field | Detail |
|---|---|
| **Governing authority** | [[Quintuple-HR-Foundation-Blueprint-v1.2]] §17 |
| **Data classification** | CLOSED (individual data); aggregates may be shared |
| **Retention** | 7 years minimum for all people data |
| **Tool** | Google Sheets (interim); chropod (future) |
| **Amendment authority** | Owner TBC (metrics and templates); Founder (metrics strategy) |
| **Review cadence** | Annual — May each year; immediate on any new statutory threshold trigger |

---

## §10 — CROSS-REFERENCES

**Parent:** [[Quintuple-HR-Foundation-Blueprint-v1.2]] §17

**Feeds from:** [[kra-framework-v1.0]] | [[pip-framework-v1.0]] | [[dap-framework-v1.0]] | [[quintuple-posh-policy-v1.0]] | [[leave-policy-v1.0]] | [[statutory-compliance-audit-v1.1]]

**Reports to:** Founder (Monthly + Quarterly) | Board (Quarterly + Annual)

**Governing persona:** [[chropod-Scope-v1.0]] | [[masterpod-Scope-v1.0]]

---

## §11 — VERSION CONTROL

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-05-22 | §6 amended: Annual People Report template (§6.3) added. Flagged in Batch 7 (2026-05-22) as missing from original. Applied in Batch 9. | Cowork per Founder direction |
| v1.0 | 2026-05-22 | Initial HR Analytics Dashboard authored per HR Foundation Blueprint v1.2 §17. Six metric categories (31 metrics), reporting cadence, three report templates, threshold alert register, data governance rules. | Cowork per Founder direction, Session 5 |

## Correction Log

| Date | Change |
|---|---|
| 2026-09-17 | Sharmila/William/Subasri references removed (non-org, D-2026-08-28); see this row for detail. |
| 2026-08-21 | Ownership correction — pre-governance verbal engagements removed from canon; interim owner Founder. Banner added; substantive process content unchanged. See Decision-Log `D-2026-08-21-personnel-roster-correction`. |
| 2026-08-21 | Governance Invariance closure — version/timestamp correction for the 2026-08-21 ownership/banner edits (25569ef): version v1.1 → v1.1.1 (Authoring Protocol §8 locked-doc patch-bump); last_updated set. No content change in this pass. |
