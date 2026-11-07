---
title: "Website Legal and Compliance Requirements"
type: framework
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [legalpod, masterpod, ethicspod]
related:
  - "[[Legal-and-Governance-Blueprint-v1.0]]"
  - "[[website-requirements-specification-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-legal-and-compliance-requirements-v1.0.md
tags: [legal, dpdp, compliance, consent]
---

# 15 — Legal and Compliance Requirements

**Quintuple Technology Private Limited**
Version v1.0 · 7 November 2026 · **Authority: what must be published, and why**

> **Scope note.** This document specifies *structure, required contents and process*. It is not legal advice. All drafts must be reviewed and executed by qualified Indian counsel before publication — and for a company that sells governance, that review is also evidence.

---

## 1. Why this is a launch blocker

The current site sells nothing, so its legal pages are decorative. The new site sells courses and collects personal data. That changes the obligation set:

- Selling to consumers online triggers the **Consumer Protection (E-Commerce) Rules, 2020** — seller identity, contact, grievance officer, refund policy
- Collecting personal data triggers the **DPDP Act, 2023** — consent notice, purpose, rights, grievance route
- **Razorpay onboarding requires** terms, privacy and refund policies before it activates an account

The vault already records `LEGAL_ACCEPTANCE: BLOCKED_PENDING_APPROVED_TEXT`. That blocker now genuinely blocks revenue.

## 2. Document set

| ID | Document | URL | Required contents | Owner |
|---|---|---|---|---|
| **L1** | Privacy Notice (DPDP) | `/privacy` | Fiduciary identity · purposes (enquiry handling, demo, programme delivery, analytics) · data categories · consent as basis · retention periods · data-principal rights (access, correction, erasure, withdrawal) · grievance officer + channel · children's data position · sub-processors · cross-border position · version + effective date | Programme drafts; counsel reviews |
| **L2** | Consumer Terms of Service | `/terms` | Scope of service · eligibility (18+) · enrolment and access · fees and taxes · IP in curriculum · acceptable use · academy-specific disclaimers (no guaranteed outcomes) · limitation of liability · termination · governing law and jurisdiction (Chennai) · dispute route | Programme; counsel |
| **L3** | Institutional Terms (MSA) | `/terms/institutional` *(P1)* | Seat definition · invoicing and payment terms · tenure and renewal · data-processing roles (institution = Fiduciary, Quintuple = Processor) · SLAs · IP and licensing · co-branding rights · exit and data return | Programme; counsel |
| **L4** | Refund & Cancellation Policy | `/refunds` | Cooling-off window · cohort transfer vs refund · pro-rata rules · non-refundable items · how to request · processing timeline · institutional vs individual difference | Programme; counsel |
| **L5** | Grievance Redressal Policy | `/grievance` | **Named officer + designation** · `legal@quintt.co.in` · acknowledgement timeline · resolution timeline · escalation path if unresolved | Founder names officer; programme drafts |
| **L6** | DPA + Sub-processor Register | `/security/subprocessors` *(P1)* | Roles · processing purposes · sub-processor list with purpose and region · security measures · breach notification · audit rights | Engineering + counsel |
| **L7** | Cookie & Tracking Notice | `/cookies` | What is set, why, consent basis, how to withdraw. Must match D-SEO-02 (privacy-first, no default cookies) | Programme |
| **L8** | Accessibility Statement | `/accessibility` | Conformance target (WCAG 2.2 AA) · known gaps · contact for accessibility issues · date of last audit | Programme |

## 3. DPDP obligations mapped to site features

| Obligation | Site feature that satisfies it | Status |
|---|---|---|
| Consent notice before collection | Notice text at point of collection + `/privacy` | Required P0 |
| Purpose limitation | Separate consent per purpose (`marketing_followup`, `analytics`) | Required P0 |
| Data minimisation | Form fields limited to what the workflow uses | Required P0 |
| Retention limits | Scheduled purge job — not a stated intention | Required P0 |
| Right to access / correction / erasure | Grievance route + a documented process | Required P0 |
| Withdrawal of consent | One-click in every marketing email + `consent_withdrawn` event | Required P0 |
| Grievance officer | L5 with named individual | **Blocked on O-02** |
| Children's data | Position statement: the site does not knowingly process under-18 data; learner data lives in the product under institutional consent | Required P0 |
| Breach notification | Internal runbook + contact at `legal@quintt.co.in` | P1 |
| Sub-processor disclosure | L6 | P1 |
| DPIA | Not required at launch; document the position | P2 |

## 4. Seller identity — a conflict to resolve

The E-Commerce Rules require a site that sells to display the **legal name, address and contact details** of the seller, plus a grievance officer.

Canon currently marks the registered office as **"TBC — never publish."** That rule cannot survive a checkout.

| Item | Publish? | Note |
|---|---|---|
| Legal name: Quintuple Technology Private Limited | **Yes** | Required |
| CIN `U62011TN2025PTC184587` | Recommended | Public record; adds credibility |
| Registered office address | **Yes — blocking** | O-01 |
| Contact email | Yes | `info@quintt.co.in` + `legal@quintt.co.in` |
| Grievance officer name + designation | **Yes — blocking** | O-02 |
| GSTIN | Optional | Not required on the website; required on invoices |

## 5. Annexure A — revisions required (D-PROD-06)

The curriculum document is a **procurement artefact** and is currently marked confidential.

| # | Change |
|---|---|
| 1 | Two editions: **public download** (no commercial terms, no "Confidential") + **confidential proposal annexure** |
| 2 | Eligibility: currently "students of the partner college" — must accommodate **direct B2C enrolment** |
| 3 | Rename `T1-S09` and `T2-S09` (Autonomous Enterprise) to IaaGS vocabulary (D-PROD-05) |
| 4 | Build out **Semester 2** — currently module headings and "hours confirmed at launch." It launches 9 Nov and is sold at ₹15,000 component value |
| 5 | Rename all "MindFleet Academy" → **Quintuple Academy** |
| 6 | Framework-coverage callout (DPDP, RBI, IRDAI, EU AI Act, NIST, OWASP) — the most citable claim in the document |
| 7 | Assessment-integrity section: verification gate, human-in-the-loop, what the learner record contains |
| 8 | Credential definitions + co-branding terms |
| 9 | 75 hours confirmed → aligns with `duration_minutes` 4,500 (D-PROD-04) |
| 10 | Craft: cover, contents, pagination, version + date, **tagged/accessible PDF**, stable download URL |

## 6. Consent banner specification

Given D-SEO-02 (privacy-first), the banner has an unusually easy job:

- **No non-essential scripts fire before a choice**
- Two purposes only: `analytics`, `marketing`
- "Reject all" is at least as prominent as "Accept all"
- Choice stored as a `consent_events` row, never a cookie alone
- Re-prompt on policy version change
- Banner is keyboard-navigable and screen-reader labelled

Because analytics is cookieless, the default state can honestly be "no tracking" — which is the strongest possible position for a governance company, and should be stated on the banner rather than hidden.

## 7. Publication requirements

Every legal page must carry: version number · effective date · a change log · footer link on every page · `lang="en-IN"`. Changes to L1 or L4 require a re-consent prompt where the purpose materially changes.

## 8. Process and sequencing

```
O-01 address + O-02 officer named
        │
        ▼
Programme drafts L1, L2, L4, L5, L7
        │
        ▼
Indian counsel reviews and executes        ← cannot be skipped
        │
        ▼
Publish + Razorpay onboarding
        │
        ▼
L3, L6, L8 follow (P1)
```

**Critical path:** O-01 and O-02 block L1/L5, which block Razorpay, which blocks revenue. They are the two cheapest items on the entire programme and the two most likely to be left until the last day.

## 9. Blocking inputs

| ID | Input | Blocks |
|---|---|---|
| O-01 | Registered office address | L1, L2, footer, Razorpay |
| O-02 | Grievance officer name + designation | L5, L1 |
| O-05 | Analytics tool (affects L7 wording) | L7 |
| O-06 | GST / invoicing details | L3, B2B sales |
| — | Counsel engaged and available before 10 Nov | Publication of everything above |
