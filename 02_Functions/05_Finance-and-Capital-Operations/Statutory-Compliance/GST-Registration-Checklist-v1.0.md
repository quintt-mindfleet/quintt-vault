---
title: GST Registration Checklist v1.0
type: statutory-checklist
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-09-17
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - cfopod
  - legalpod
related:
  - "[[Finance-and-Capital-Operations-Blueprint-v1.0]]"
  - "[[CA-Appointment-Brief-v1.0]]"
  - "[[Statutory-Compliance-Audit-v1.0]]"
  - "[[Statutory-Compliance-Calendar-v1.0]]"
  - "[[cfopod-Scope-v1.0]]"
vault_path: Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/Statutory-Compliance/GST-Registration-Checklist-v1.0.md
tags: [statutory-checklist, gst, registration, finance, p0, cfopod, compliance]
---
# GST Registration Checklist v1.0
> **The canonical reference for Quintuple Technology Private Limited's GST registration
> requirements, process, and post-registration obligations.** Authored as a P0 child of
> [[Finance-and-Capital-Operations-Blueprint-v1.0]] §6.1 (Sub-domain 3 — Statutory &
> Regulatory Compliance). This document defines what GST registration requires, the
> correct SAC code classification for Quintuple's services, the application process, and
> the recurring compliance obligations that activate immediately upon GSTIN confirmation.
---

> **STATUS — 2026-09-17:** GST registration has **not yet been initiated**. Initiation is
> targeted for **22-Sep-2026** (Founder-stated, 2026-09-17). Not in progress; not complete.

## §1 — FOUNDATIONAL PREMISE
### 1.1 Why GST Registration Is P0
Distributor OS is a software service. 18% GST applies under the CGST + SGST split (9% + 9%
for intra-state; IGST 18% for inter-state). GST registration is mandatory before the first
commercial invoice is raised. The consequence of issuing an invoice without a GSTIN is
twofold: (a) the invoice is non-compliant and cannot be used by the customer as input tax
credit, making Quintuple commercially uncompetitive with GST-registered competitors; and
(b) Quintuple is operating as an unregistered supplier beyond the ₹20 lakh threshold,
which is a statutory offence under the GST Act.
MindFleet Academy (B2C education) carries a separate GST treatment question — see §3.3.
### 1.2 Threshold Note
The mandatory registration threshold for service providers is aggregate turnover exceeding
₹20 lakh in a financial year (₹10 lakh for special category states — Tamil Nadu is not a
special category state). However, voluntary registration before the threshold is crossed
is both permitted and advisable when:
- The business provides B2B services where customers require a tax invoice
- The business intends to claim input tax credit on purchases
- The business is building a compliance track record for Series A
Quintuple's correct posture: register voluntarily and immediately regardless of whether
the ₹20 lakh threshold has been crossed. Commercial credibility and compliance readiness
take precedence over the threshold question.
---
## §2 — SERVICE CLASSIFICATION
### 2.1 SAC Code
Quintuple's primary service falls under:
| SAC Code | Description | GST Rate |
|---|---|---|
| **998314** | Information technology (IT) design and development services | 18% |
| **998313** | Software licence fees (SaaS subscription model) | 18% |
**Recommended SAC for Distributor OS:** 998313 (SaaS subscription — recurring monthly
licence fee model). The CA confirms this before REG-01 is filed.
**Recommended SAC for MindFleet Academy (B2C):** Educational services provided by
private entities not approved by a regulatory body are taxable at 18%. However, if the
Academy is structured under an approved educational body, exemption may apply. The CA
must advise on this classification before Academy invoicing begins. Until the CA confirms
the correct treatment, Academy invoices must not be raised.
### 2.2 Place of Supply
For software services (SaaS):
- B2B (MYLK Factory as Tenant 1): Place of supply = location of the registered recipient.
  If MYLK Factory is registered in Tamil Nadu → intra-state supply → CGST + SGST.
  If registered in another state → inter-state supply → IGST.
- B2C (Academy students): Place of supply = location of the recipient. For individuals,
  this is typically the state of residence. IGST applies for inter-state; CGST + SGST
  for intra-state.
The CA confirms the correct GST treatment per customer before each first invoice.
---
## §3 — REGISTRATION REQUIREMENTS
### 3.1 Documents Required for Form REG-01
The following documents are required for GST registration. All must be provided to the
CA before REG-01 is filed.
| Document | Specification | Status |
|---|---|---|
| PAN of the company | Quintuple Technology Private Limited PAN | Required |
| Certificate of Incorporation | CIN: U62011TN2025PTC184587 — [[certificate-of-incorporation-v1.0]] | Required |
| Proof of principal place of business | Rent agreement or ownership document for registered office | Required |
| Bank account statement | Latest statement showing company account, IFSC, branch | Required |
| Authorised signatory details | PAN + Aadhaar of the Director (Founder) | Required |
| Photograph of authorised signatory | Passport-size photo of Founder | Required |
| Digital Signature Certificate (DSC) | Class 2 or Class 3 DSC of the Founder | Required — if not available, Aadhaar-based e-sign can substitute |
### 3.2 Application Process
1. CA files Form GST REG-01 on the GST portal ([www.gst.gov.in](https://www.gst.gov.in))
2. Portal generates Application Reference Number (ARN) immediately
3. GST officer reviews the application — standard processing time: 7 working days
4. If additional documents are required, portal issues a notice (Form GST REG-03) — CA
   responds within 7 working days
5. Upon approval, GSTIN is issued via Form GST REG-06
6. GST Registration Certificate downloaded from the portal and committed to vault at:
   `02_Functions/05_Finance-and-Capital-Operations/Statutory-Compliance/GST-Registration-Certificate.pdf`
   (Closed IP, Founder-only access)
### 3.3 GSTIN Format
GSTIN is a 15-digit alphanumeric identifier:
- Digits 1–2: State code (Tamil Nadu = 33)
- Digits 3–12: PAN of the entity
- Digit 13: Entity number (1 for first registration)
- Digit 14: Z (default)
- Digit 15: Check digit
Quintuple's GSTIN will begin with **33** (Tamil Nadu state code).
---
## §4 — POST-REGISTRATION OBLIGATIONS
Registration is not the end state. The following obligations activate immediately upon
GSTIN confirmation and must be handed to the CA as standing scope.
### 4.1 Invoice Compliance
Every invoice raised after GSTIN activation must contain:
- Quintuple Technology Private Limited's GSTIN
- Customer's GSTIN (if B2B registered entity)
- SAC code for the service
- Taxable value
- GST amount (CGST + SGST or IGST — stated separately)
- Invoice number (sequential, financial-year-prefixed: e.g., QT/2026-27/001)
- Invoice date
- Place of supply
The CA provides a compliant invoice template before the first invoice is raised. Template
committed to vault at:
`08_Templates/Finance/GST-Compliant-Invoice-Template-v1.0` (when authored).
### 4.2 Recurring Filing Obligations
| Return | Deadline | Content |
|---|---|---|
| GSTR-1 | 11th of following month | Outward supplies (sales invoices) |
| GSTR-3B | 20th of following month | Summary return + GST payment |
| GSTR-9 (Annual) | December 31 | Annual reconciliation |
The CA files all three. cfopod maintains the compliance calendar per
[[Statutory-Compliance-Calendar-v1.0]] (P1 child document).
### 4.3 Input Tax Credit
Quintuple may claim input tax credit (ITC) on GST paid on business purchases — cloud
infrastructure, software subscriptions, professional services — provided the supplier
is GST-registered and the purchase is for business use. The CA maintains the ITC register
and reconciles it monthly during GSTR-3B filing.
### 4.4 GST Payment Mechanics
GST collected from customers is a liability, not revenue. It sits in a GST liability
ledger until remitted. The CA computes the net GST payable (output tax minus ITC) and
initiates payment via the GST portal's electronic cash ledger by the 20th of each month.
The Founder authorises the payment before remittance. Failure to remit by the 20th
attracts interest at 18% per annum on the outstanding amount.
---
## §5 — INTER-DOCUMENT REFERENCES
This document is authored as a requirements and process reference. It does not duplicate
content owned by adjacent documents:
- CA engagement scope (§2 of [[CA-Appointment-Brief-v1.0]]) owns the CA's operational
  responsibility for GST filing
- Annual compliance calendar ([[Statutory-Compliance-Calendar-v1.0]] — P1) owns the
  deadline tracking rhythm
- Revenue recognition policy ([[Revenue-Recognition-Policy-v1.0]] — P1) owns the GST
  treatment per revenue type in detail
- Statutory compliance audit ([[Statutory-Compliance-Audit-v1.0]]) owns the pre-registration
  arrear quantification
---
## §6 — AMENDMENT TRIGGERS
1. GST registration confirmed — update §3.2 with actual GSTIN and registration date
2. SAC code confirmed by CA — update §2.1 with CA-confirmed codes
3. Academy GST treatment decided — update §2.1 Academy row
4. New state of operations — new GSTIN registration required; this document is amended
   to add the additional registration
5. GST law amendment affecting Quintuple's service classification or rate
Amendment authority: Founder. cfopod co-authors amendments to §4 (post-registration
obligations) once operationally active.
---
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-17 | Status narrative update — GST registration not yet initiated; initiation targeted 22-Sep-2026 (Founder-stated, 2026-09-17). Not in progress, not complete. Stale reference to the Wednesday CA onboarding meeting removed from §2.1. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-08 | Initial GST Registration Checklist authored as P0 child of [[Finance-and-Capital-Operations-Blueprint-v1.0]] §6.1. Establishes Quintuple's GST registration requirements, SAC code classification (998313 for Distributor OS SaaS), Form REG-01 document requirements, application process, post-registration filing obligations (GSTR-1, GSTR-3B, GSTR-9), invoice compliance requirements, and ITC mechanics. Academy GST treatment flagged as pending CA confirmation. | Anand Ganesan (Founder & MD) — authored with AI Chief Architect function |
