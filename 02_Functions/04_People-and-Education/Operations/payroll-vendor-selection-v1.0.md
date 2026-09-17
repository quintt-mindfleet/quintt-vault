---
title: Payroll Vendor Selection and Onboarding
type: sop
status: locked
version: v1.0.1
canon_version: v1.0
last_updated: 2026-08-21
owner: Founder (Anand Ganesan) — interim, pending People-function backfill
co_owner: Anand Ganesan, Founder & MD
classification: Hybrid
parent_blueprint: "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
parent_section: "§16.4 — Payroll Process | §16.7 — Vendor Management"
persona_routing:
  - chropod
  - cfopod
related:
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
  - "[[hr-operations-handbook-v1.0]]"
  - "[[statutory-compliance-audit-v1.1]]"
  - "[[leave-policy-v1.0]]"
vault_path: Quintuple-KB/02_Functions/04_People-and-Education/Operations/payroll-vendor-selection-v1.0.md
tags: [hr, payroll, vendor, sop, compliance, p0, operations]
---

# Payroll Vendor Selection and Onboarding
## Quintuple Technology — Payroll-as-a-Service Vendor Evaluation

> **Parent:** [[Quintuple-HR-Foundation-Blueprint-v1.2]] §16.4
> **Type:** SOP — Vendor Selection and Onboarding
> **Version:** v1.0 ACTIVE | 2026-05-22
> **Owner:** Founder (Anand Ganesan) — interim, pending People-function backfill (prior named owner corrected 2026-08-21 — see banner below)
> **Priority:** P0 — Selection deadline 60 days from Blueprint lock = 16 July 2026
>
> **Decision locked (HR Blueprint v1.2):** Payroll is outsourced to a payroll-as-a-service
> vendor at current scale. This document governs the selection, evaluation, and
> onboarding of that vendor.

---

> ⚠️ OWNERSHIP CORRECTION — 2026-08-21; pre-governance name references purged 2026-09-17. All references in this document to pre-governance individuals (previously named as Director — Education & People, People & Education Intern, or L5 scholar) as owners, approvers, or executors are SUPERSEDED: those engagements were pre-governance, verbal, and experimental — no written offer, agreement, or signature ever existed, and none of those individuals is engaged with Quintuple. **Interim owner (as of 2026-08-21): Founder (Anand Ganesan), pending People-function backfill.** Process structures remain valid; step-level assignments are held under "Owner TBC" pending re-papering on backfill. Factual correction of erroneous canon, not personnel exits — see Decision-Log `D-2026-08-21-personnel-roster-correction`.


## §1 — PURPOSE (WHY)

Quintuple currently processes payroll manually (Owner TBC in Google Sheets). This interim approach has three critical failure modes: computation errors due to manual work, no automated statutory deduction and remittance, and no audit-ready payroll records. With the statutory compliance audit confirming multiple P0 compliance gaps (TDS deduction, professional tax, wage slips), the payroll vendor is the single external dependency that resolves the largest cluster of operational compliance gaps in one engagement.

The selection must prioritise: statutory compliance automation (TDS, PT, PF/ESIC), payslip generation, audit-ready records, and future integration with chropod when the internal MindFleet HR persona is operational.

---

## §2 — SCOPE (WHAT)

**This document covers:**

- Vendor requirements (must-have and nice-to-have)
- Evaluation criteria and scoring
- Shortlisted vendors with capability mapping
- Selection process and decision authority
- Onboarding steps and activation timeline
- Ongoing management protocol

**This document does NOT cover:**

- The payroll cycle SOP itself (see [[hr-operations-handbook-v1.0]] §5.1)
- BGV vendor selection (separate SOP)
- Health insurance vendor selection (separate SOP, gate: 10 employees)

---

## §3 — OWNERSHIP AND ACCOUNTABILITY (WHO)

| Role | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Owner TBC | ✅ Shortlist, evaluate, recommend | ✅ | | |
| Founder | | ✅ Final selection decision | ✅ | ✅ |
| CA (once appointed) | | | ✅ Statutory compliance validation | |
| Owner TBC | ✅ Operational liaison with vendor post-selection | | | |

---

## §4 — TRIGGER AND CADENCE (WHEN)

| Field | Detail |
|---|---|
| **Selection deadline** | By 16 July 2026 (60 days from Blueprint v1.2 lock) |
| **Onboarding completion** | Within 14 days of vendor selection = by 30 July 2026 |
| **First payroll processed by vendor** | August 2026 payroll cycle |
| **Vendor review** | Annual — every December |
| **Vendor change gate** | Founder approval required; minimum 60 days notice to vendor |

---

## §5 — VENDOR REQUIREMENTS

### 5.1 Must-have capabilities (knockout criteria)

| Requirement | Why critical |
|---|---|
| TDS computation on salary (Section 192) | Active compliance gap; cannot defer |
| Professional Tax computation and remittance (Tamil Nadu) | Active compliance gap |
| Monthly payslip generation (digital, employee-accessible) | Wage slip obligation under Payment of Wages Act |
| Direct bank transfer (NEFT / IMPS) to employee accounts | Core payroll disbursement |
| Gross-to-net salary computation with all applicable deductions | Accuracy requirement |
| Audit-ready payroll register (monthly, downloadable) | Series A audit readiness |
| TDS return support (Form 24Q preparation) | Statutory filing support |
| Annual Form 16 generation per employee | Employee tax compliance |
| PF/ESIC integration (ready for when threshold crossed) | Forward-looking compliance |
| Cloud-based access (Owner TBC + CA access) | Multi-user operational requirement |
| India-based support with Tamil Nadu-specific compliance knowledge | Jurisdiction accuracy |

### 5.2 Nice-to-have capabilities

| Requirement | Why desirable |
|---|---|
| Employee self-service portal | Employees access own payslips, tax documents |
| Leave management integration | Reduces manual leave-to-payroll reconciliation |
| Google Workspace integration | Aligned with Quintuple's current tooling |
| API / webhook availability | Future chropod integration requirement |
| Reimbursement claim management | Reduces manual reimbursement tracking |
| Labour Welfare Fund support (Tamil Nadu) | Forward compliance |
| Mobile app for employees | Accessibility for L5 employees |

---

## §6 — SHORTLISTED VENDORS

Three vendors pre-selected from Blueprint §16.4 guidance plus market assessment. Owner TBC evaluates all three against the criteria in §5 during the selection process.

### Vendor 1 — Razorpay Payroll (RazorpayX Payroll)

| Dimension | Assessment |
|---|---|
| **Statutory compliance** | Strong — TDS, PT, PF/ESIC automation; Tamil Nadu supported |
| **Payslip generation** | ✅ Digital payslips; employee portal |
| **Direct bank transfer** | ✅ Integrated with RazorpayX banking |
| **Pricing (indicative)** | ₹100–₹200 per employee per month at small scale |
| **Strengths** | Built for Indian startups; seamless banking integration; strong compliance automation |
| **Limitations** | Less HRMS depth; may require separate HR tool for attendance |
| **Google Workspace integration** | Limited native integration |
| **API availability** | ✅ Strong API for future chropod integration |
| **Recommended for** | Companies prioritising payroll compliance and banking integration |

### Vendor 2 — Keka HR

| Dimension | Assessment |
|---|---|
| **Statutory compliance** | Strong — full TDS, PT, PF/ESIC; all Indian states supported |
| **Payslip generation** | ✅ Employee self-service portal; mobile app |
| **Direct bank transfer** | ✅ Bank integration |
| **Pricing (indicative)** | ₹6,999–₹9,999/month base for small teams; per-employee pricing above base |
| **Strengths** | Full HR + payroll suite; attendance, leave, performance management included |
| **Limitations** | Higher cost; may be over-featured for current scale |
| **Google Workspace integration** | ✅ Good integration |
| **API availability** | ✅ Available |
| **Recommended for** | Companies wanting combined HRMS + payroll; willing to pay premium |

### Vendor 3 — Greythr

| Dimension | Assessment |
|---|---|
| **Statutory compliance** | ✅ Strong — long-standing compliance automation; all Indian states |
| **Payslip generation** | ✅ Self-service portal; mobile app |
| **Direct bank transfer** | ✅ Bank transfer integration |
| **Pricing (indicative)** | ₹3,495–₹7,495/month at small scale |
| **Strengths** | Deep compliance expertise; good for audit-heavy companies; strong reporting |
| **Limitations** | UI less modern than Razorpay/Keka; onboarding can be slower |
| **Google Workspace integration** | Moderate |
| **API availability** | ✅ Available |
| **Recommended for** | Companies prioritising compliance depth and audit readiness |

---

## §7 — EVALUATION AND SELECTION PROCESS

### 7.1 Evaluation scorecard

Owner TBC evaluates each shortlisted vendor against the following weighted criteria:

| Criterion | Weight | Vendor 1 (Razorpay) | Vendor 2 (Keka) | Vendor 3 (Greythr) |
|---|---|---|---|---|
| Must-have capabilities (all 11 met?) | 40% | [Owner TBC to score 0–10] | [Owner TBC to score 0–10] | [Owner TBC to score 0–10] |
| Tamil Nadu compliance accuracy | 20% | [Score] | [Score] | [Score] |
| Pricing fit (budget ≤₹3,000/month total) | 15% | [Score] | [Score] | [Score] |
| API availability for future chropod integration | 10% | [Score] | [Score] | [Score] |
| Ease of use for Owner TBC (operational admin) | 10% | [Score] | [Score] | [Score] |
| Support quality (India-based, responsive) | 5% | [Score] | [Score] | [Score] |
| **Weighted total** | 100% | | | |

**Budget guideline:** Total payroll vendor cost ≤₹3,000/month for current headcount (7–10 employees). Founder approval required if any vendor exceeds this budget.

### 7.2 Selection process

| Step | Action | Owner | Deadline |
|---|---|---|---|
| 1 | Demo request sent to all 3 vendors | Owner TBC | By 25 June 2026 |
| 2 | Product demo attended (45 min per vendor) | Owner TBC | By 5 July 2026 |
| 3 | Evaluation scorecard completed | Owner TBC | By 7 July 2026 |
| 4 | CA consulted on compliance capability of top 2 | Owner TBC + CA | By 10 July 2026 |
| 5 | Recommendation presented to Founder | Owner TBC | By 12 July 2026 |
| 6 | Founder makes final selection | Founder | By 14 July 2026 |
| 7 | Vendor agreement signed | Owner TBC + Founder | By 16 July 2026 |

**Decision authority:** Founder (final selection). Owner TBC (recommendation). CA (compliance validation of recommended vendor). No vendor goes live without Founder sign-off.

---

## §8 — VENDOR ONBOARDING PROCESS

Once the vendor is selected (by 16 July 2026):

| Step | Action | Owner | Deadline |
|---|---|---|---|
| 1 | Set up company account on vendor platform | Owner TBC | Day 1 after selection |
| 2 | Upload all active employee master data: name, designation, layer, bank details, PAN, Aadhaar, joining date, salary structure | Owner TBC | Within 3 days |
| 3 | Configure statutory deduction settings: PT registration number (once available), TAN, future PF/ESIC details | CA + Owner TBC | Within 5 days |
| 4 | Test payroll run with dummy data | Owner TBC + Vendor | Within 7 days |
| 5 | Validate test output against expected salaries and deductions | Owner TBC + CA | Within 10 days |
| 6 | Process first live payroll (August 2026 cycle) | Vendor | By 28 August 2026 |
| 7 | First payslips distributed | Vendor | By 7 September 2026 |

**Employee bank details collection:**

Owner TBC collects bank account name, account number, IFSC, and bank name from all employees via Google Form. Collected by 20 July 2026.

---

## §9 — ONGOING VENDOR MANAGEMENT

**Monthly review (by Owner TBC):**

- Verify payroll register accuracy before Founder approval
- Confirm all statutory remittances were made with challan proof
- Confirm payslips distributed to all employees

**Annual vendor review:**

- Owner TBC reviews vendor performance against must-have criteria
- Reassesses pricing against market
- Presents recommendation to Founder: continue / renegotiate / switch

**Vendor change protocol:**

- Minimum 60 days notice to existing vendor
- New vendor onboarding parallel-run for 1 month before full switch
- Founder approval required for any vendor change
- Data export from existing vendor in standard format (CSV / Excel)

---

## §10 — COMPLIANCE AND GOVERNANCE

| Field | Detail |
|---|---|
| **Governing authority** | [[Quintuple-HR-Foundation-Blueprint-v1.2]] §16.4 |
| **Selection deadline** | 16 July 2026 (P0) |
| **Non-compliance consequence** | Continued manual payroll = statutory filing risk, TDS exposure |
| **Escalation** | Owner TBC → Founder if selection delayed beyond 14 July 2026 |
| **Vendor agreement filing** | `Google Drive / HR Records / Vendor-Agreements / Payroll-Vendor-Agreement.pdf` |

---

## §11 — CROSS-REFERENCES

**Parent:** [[Quintuple-HR-Foundation-Blueprint-v1.2]] §16.4

**Companion:** [[hr-operations-handbook-v1.0]] §5.1 (payroll cycle SOP)

**Compliance:** [[statutory-compliance-audit-v1.1]] §5.2 (tax compliance gaps)

**Governing persona:** [[chropod-Scope-v1.0]] | [[cfopod-Scope-v1.0]]

---

## §12 — VERSION CONTROL

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-22 | Initial Payroll Vendor Selection SOP authored per HR Foundation Blueprint v1.2 §16.4. Three vendors shortlisted (Razorpay, Keka, Greythr). Selection deadline: 16 July 2026. | Cowork per Founder direction, Session 5 |

## Correction Log

| Date | Change |
|---|---|
| 2026-09-17 | Sharmila/William/Subasri references removed (non-org, D-2026-08-28); see this row for detail. |
| 2026-08-21 | Ownership correction — pre-governance verbal engagements removed from canon; interim owner Founder. Banner added; substantive process content unchanged. See Decision-Log `D-2026-08-21-personnel-roster-correction`. |
| 2026-08-21 | Governance Invariance closure — version/timestamp correction for the 2026-08-21 ownership/banner edits (25569ef): version v1.0 → v1.0.1 (Authoring Protocol §8 locked-doc patch-bump); last_updated set. No content change in this pass. |
