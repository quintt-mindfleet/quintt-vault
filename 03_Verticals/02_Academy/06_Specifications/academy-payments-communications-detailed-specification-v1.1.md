---
title: "Academy — Payments and Communications Detailed Specification"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-payments-communications-detailed-specification-v1.0-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, cfopod, ctopod, legalpod, ethicspod, pmopod]
related: ["[[academy-sys-10-payments-communications-architecture-v1.0]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-identity-account-access-detailed-specification-v1.1]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.1]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-payments-communications-detailed-specification-v1.1.md"
tags: [academy, specification, payments, communications, locked]
---

# Academy — Payments and Communications Detailed Specification

> **Founder-approved initial specification, not build-ready.** Covers SYS-10/CMP-22–23 and its boundaries with identity, organisation and entitlement. [[academy-authorization-architecture-v1.2|Authorization]], [[academy-sys-10-payments-communications-architecture-v1.0|SYS-10 architecture]], [[academy-identity-account-access-detailed-specification-v1.1|Identity specification]] and [[academy-organisation-programme-entitlement-detailed-specification-v1.1|Organisation/entitlement specification]] govern if this specification conflicts. Selected decision trace is not exhaustive. Proposed states and tests do not constitute implemented services, approved financial terms or authority to transact.

## 1. Requirements and selected decision trace

| ID | Requirement / source | Boundary / candidate checks | Unresolved detail |
|---|---|---|---|
| PC-01 | Razorpay is payment direction; payment-dependent activation requires trusted confirmation rather than client assertion. A payment, account, seat, programme entitlement, start and FDE study eligibility remain separate facts. SYS-10; Authorization §§4–5; **D-013**, **D-022**, **D-377–381**. | CMP-22/06/08; PC-T01 | Actual integration, verification, reconciliation and activation order require design. |
| PC-02 | For a verified organisation each new request of up to 25 learner seats uses standard-rate direction; above 25 requires custom quote. Count learners, not programme entitlements; do not combine separate requests to set threshold. **D-008**. | CMP-22/07; PC-T02 | Prices, taxes, discount and quote terms not selected. |
| PC-03 | An authorised organisation representative reviews/accepts a custom quote; by default Quintuple manually verifies invoice-basis payment receipt before approving invitations. **D-014**, Authorization §5. | CMP-04/05/22; PC-T03 | Quote lifecycle, payment evidence, authorised reviewers, permitted exceptions and timelines. |
| PC-04 | If payment succeeds but access is delayed, show the status known to Academy and route to Quintuple investigation; do not request repeat payment merely because activation has not completed. **D-058**. | CMP-22/18; PC-T04 | Reconciliation, support handling, eventual state and refunds require explicit policy. |
| PC-05 | Design payment and entitlement effects to prevent duplicate effects on retries, duplicate provider notifications and concurrent operations. Keep individual events and uncertain outcomes traceable; do not claim an effect completed without confirmation. **D-348**, **D-350** and SYS-10. | CMP-22/20; PC-T05 | Idempotency keys, delivery guarantees, reconciliation, accounting authority and dispute workflows not chosen. |
| PC-06 | AG may be bought separately; FDE learner purchase is AG + FDE bundle. Purchase does not prove completion or unlock later FDE study without verified full AG completion and applicable eligibility. **D-013**, **D-377–381**. | CMP-06/08/22; PC-T06 | Actual package/pricing configuration; FDE FQP experienced-entry is separate. |
| PC-07 | No automatic subscription renewal/charge follows expiry; elective renewal or re-enrolment may be available. Explain status and applicable earned-certificate access. **D-022**, **D-057**. | CMP-06/17/23; PC-T07 | Renewal terms, prior progress, communication timing and certificate delivery. |
| PC-08 | Normal Academy email goes only to the current active address. Approved narrow exceptions are initial secondary verification after active A verification, eligible renewal and recovery to verified unexpired secondary B. **D-095**, **D-098–101**; Authorization §§2.3–2.5. | CMP-01/23; PC-T08 | Exact address resolution at send time, code TTL, expiry boundary and queue behaviour need design. |
| PC-09 | Notify in-app five days before secondary verification expiry and retain reminder until re-verification; at expiry show notice and email active address. Within the 15-day post-expiry renewal period eligible B can receive verification directly; later first verify via A. **D-096**, **D-100**. | CMP-01/23; PC-T09 | Timezone and exact inclusive boundary; expired B cannot recover until reverified. |
| PC-10 | Distinguish essential account/assessment communications from optional engagement. Optional return-to-learning messages are limited and stop on learner return or programme rule; respect appropriate preferences. **D-048**, **D-125**. | CMP-23; PC-T10 | Frequencies, categories, preferences, channel/accessibility and capacity. Do not suppress a required notice simply by treating it as optional. |
| PC-11 | Communicate important changes with appropriate impact and next action; provide safe support-request status and no unsupported response guarantee. **D-057**, **D-304**. | CMP-18/23; PC-T11 | Delivery failure, escalation, content templates, urgency and verified capacity. |
| PC-12 | Protect messages from cross-account leakage and unnecessary sensitive data; scope send/review independently and record minimal delivery status. **D-043**, **D-063**, Authorization §§2, 8. | CMP-03/20/23; PC-T12 | Actual data fields, delivery provider, retention, legal review, sender identity and notification controls. |
| PC-13 | Refunds, disputes, programme credit value/expiry, tax and other commercial rules require documented authorised human review and later policy. No refund, special discount or financial service-level promise is invented. Authorization §5.7; **D-084**, **D-090**. | CMP-07/18/22; PC-T13 | Terms, accounting, reporting, legal/financial review and approvals. |
| PC-14 | Offer AG + FDE learner and faculty bundle options under approved terms. Regular faculty applicants have a discounted bundle direction; applicants verified as certified or practising teachers with seven or more years of teaching experience may receive a higher discount regardless of teaching discipline. **D-017**, GAP-01. | CMP-16/22; PC-T14 | Actual products, price, tax, discount amounts, financial/legal review, eligibility and terms. Illustrative prices/percentages are not approved rates, guarantees or automatic entitlements. Keep nominated-staff complimentary allowance separate. |
| PC-15 | For self-funded faculty applicants, payment follows Quintuple confirmation of the selected pathway eligibility and any claimed experience-based discount; use suitable verification evidence without mandating one certificate. An eligible provisionally accepted AG + AG FQP bundle may be purchased before AG completion, but purchase does not unlock AG FQP study, qualification or assignment. **D-020**, **D-024**, GAP-03. | CMP-16/22; PC-T15 | Payment mechanics, evidence/privacy, accessible alternatives, dispute and exception process remain unselected. Preserve separately scoped organisation nomination, sponsored/complimentary and FDE experienced-entry routes. |

## 2. Conceptual payment and notice lifecycle

**Payment:** authorised buyer chooses eligible programme/seat request → obtain applicable price or accepted quote → initiate through separately approved integration → distinguish pending, confirmed, failed and uncertain status → verify trusted provider or authorised manual invoice-basis evidence → deliver a confirmed payment fact to SYS-04 for independent entitlement processing → reconcile duplicate/delayed/uncertain outcomes and support cases. This is a conceptual design, not a selected payment API. Never equate a provider callback, screen message or payment fact with completion, current access, faculty qualification or automatic renewal.

**Notice:** establish authorised purpose and applicable recipient/account → classify essential vs optional → recheck active address or the explicit verified-secondary exception and preferences as applicable → send only minimum information → record a safe confirmed/pending/failed outcome → provide appropriate recovery or human support. Do not infer delivery or user receipt from queued status. Define exact timing and retry logic later.

## 3. Candidate acceptance checks — not executed

| ID | Scenario and expected outcome |
|---|---|
| PC-T01 | Forged browser success arrives without trusted confirmation: no payment-dependent activation. |
| PC-T02 | Verified organisation requests 25 seats and separately 26 seats, each with both programmes: count learners, do not aggregate requests, use standard rate direction for 25 and quote for 26. |
| PC-T03 | Custom invoice-basis quote accepted but receipt unverified: no invitation approval under the default process. |
| PC-T04 | Payment confirmed but entitlement activation fails: show known status and human investigation; do not request a second payment solely for delay. |
| PC-T05 | Duplicate notification or uncertain payment/action retry: prevent duplicate financial/entitlement effects, preserve events and reconcile before claiming success. |
| PC-T06 | AG + FDE purchased without full AG completion: purchase is not verification or permission to study FDE beyond free preview. |
| PC-T07 | Paid term expires: no unapproved automatic charge; show status and elective renewal route and preserve applicable certificate access. |
| PC-T08 | Ordinary message targets inactive secondary B: prevent ordinary send; allow only the specific approved verification/renewal/recovery exceptions after their conditions hold. |
| PC-T09 | B reaches expiry and later renews: in-app reminder/expiry notice and active-address message follow approved rules; direct B renewal only within applicable window. |
| PC-T10 | Learner disables optional engagement: suppress governed optional messages but retain essential notices; stop return reminders on learner return as policy requires. |
| PC-T11 | Support issue recorded while human capacity is unknown: show supportable status, not an invented deadline or resolution. |
| PC-T12 | Sponsor notification includes raw learner answers or cross-organisation context: prevent unauthorised disclosure and minimise content. |
| PC-T13 | User asks for refund or credit cash value: route for authorised review; do not invent eligibility, value or automatic approval. |
| PC-T14 | An eligible regular applicant and a verified teacher with 7+ years in a nontechnical discipline are considered for the respective faculty bundle directions. | Evaluate the applicable direction without excluding the teacher's discipline; do not present an invented rate or conflate sponsored nomination allowance. |
| PC-T15 | A self-funded eligible applicant is provisionally accepted to purchase AG + AG FQP before AG is completed. | Confirm applicable pathway/claimed discount before payment; allow the provisionally accepted purchase under approved terms while keeping AG FQP study locked until full completion is verified. Certificate pending alone is not a blocker after verified completion. |

## 4. Remaining work

Define provider integration/contract and verified callbacks, price and commercial/legal rules, reconciliation and idempotency evidence, message templates and receipt/failure handling, privacy/retention, financial access and support capacity. Existing resources and financial records must not be touched without separate permission. Candidate checks need fixtures, expected/actual results and human review before relevant readiness gates.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted payment and communication requirements, boundaries and candidate checks against selected decisions. |
| v1.0 | 2026-11-23 | Founder approved the reviewed initial document; prior draft preserved. Open decisions, detailed contracts, unexecuted tests and readiness gates remain. |
| v1.1 | 2026-11-23 | Founder approved scoped GAP-01–03 integration under [[academy-faculty-bundle-eligibility-controlled-amendment-proposal-v1.0|controlled proposal]]; v1.0 preserved. Prices, procedures, test execution and development authority remain open. |
