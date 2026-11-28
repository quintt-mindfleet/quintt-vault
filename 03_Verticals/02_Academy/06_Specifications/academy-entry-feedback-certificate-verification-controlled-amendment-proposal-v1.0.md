---
title: "Academy — Entry, Feedback and Certificate Verification Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-entry-feedback-certificate-verification-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-assessment-delivery-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.5]]", "[[academy-assessment-and-certification-architecture-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-entry-feedback-certificate-verification-controlled-amendment-proposal-v1.0.md"
tags: [academy, entry, assessment, certificate, controlled-amendment, locked]
---

# Academy — Entry, Feedback and Certificate Verification Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** Integrates approved AD-01–04. No assessment, certificate service, verification mechanism, new entry route, fee, provider, tests, development or release is approved here.

## 1. Recommendation and source comparison

**Approved:** add four requirements and candidate checks to organisation and assessment specifications. Alternatively leave them in the approved gap document and higher architectures: this avoids new versions but leaves these specific entry, feedback and verification directions less visible in the detailed specifications. Founder approved this specific proposal.

| Source | Existing coverage / proposed addition |
|---|---|
| **D-128, AD-01**; [[academy-organisation-programme-entitlement-detailed-specification-v1.2-archived-2026-11-23|Organisation v1.2]] OE-08/09; [[academy-programme-and-content-architecture-v1.3|Programme and Content]] §2 | Existing entitlement rules preserve the FDE learner bundle, preview and verified full AG completion before later FDE study. OE-25 makes absence of general prior experience explicit without changing those requirements or the experienced FDE FQP pathway. |
| **D-135/137, AD-02**; [[academy-assessment-faculty-certificate-detailed-specification-v1.4-archived-2026-11-23|Assessment v1.4]] AF-02/08; [[academy-assessment-and-certification-architecture-v1.2|Assessment Architecture]] §8 | Existing rows require rules disclosure and feedback/challenge routes. AF-24 adds a meaningful opportunity to improve when a material gap is found and programme-defined resubmission evidence; no universal attempts or fee selected. |
| **D-141, AD-03**; Assessment AF-16 | AF-16 concerns learning-session review status; AF-25 specifies the expected **human assessment** review window and notice of change, without selecting or guaranteeing a deadline. |
| **D-147, AD-04**; Assessment AF-13/15 | Existing rows protect issuance and independently retainable earned B2B certificates; AF-26 adds minimised certificate verification with learner control or appropriately scoped link. No technology, public directory or operational access is selected. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the two named specifications, preserving existing identifiers and rows; IDs were checked, prior versions archived and active links repaired.

### Organisation and Programme Entitlement

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| OE-25 | No prior programming experience is a general entry requirement for FDE learner study, and no prior AI or governance experience is a general entry requirement for AG. **D-128**, AD-01. | CMP-06/08/26; OE-T25 | Preserve programme-specific requirements, FDE learner bundle, free preview and verified full AG completion including formal requirements before later FDE study; certificate may be pending. The experienced FDE FQP pathway retains its distinct application and practical pre-check. Required devices and activities still apply. |

### Assessment, Faculty and Certificate

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| AF-24 | Where formal assessment identifies a material gap, provide meaningful feedback and an opportunity to improve; the applicable programme determines resubmission evidence. Disclose applicable programme rules before formal assessment; no universal reassessment attempt limit or fee is set now. **D-135**, **D-137**, AD-02. | CMP-15/16/18; AF-T24 | Define programme-specific evidence, limits, fees, timelines, capacity and accessible communication. No automatic pass, unlimited attempts or promise of free reassessment. Retain assigned independent human decision and conflict-managed challenge. |
| AF-25 | Show learners the expected human assessment review window and notify them if it changes. **D-141**, AD-03. | CMP-15/16/23/26; AF-T25 | Determine realistic targets and communications from actual human capacity and programme context; no fixed deadline or demonstrated service level is approved. Preserve valid pre-expiry submission handling. |
| AF-26 | Provide an earned-certificate verification method confirming only necessary details, with learner control or an appropriately scoped verification link. **D-147**, AD-04. | CMP-03/17/20; AF-T26 | Decide fields, access/consent model, independently retained B2B certificate access after departure, privacy, fraud safeguards and implementation through reviewed design. No public directory or live verification service is implied; no sponsor learning-record access follows from verification. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| OE-T25 | AG applicant lacks prior AI/governance experience and FDE learner lacks programming experience. | Do not reject on that general basis; apply published programme requirements and the full AG completion gate for later FDE study. Experienced FDE FQP entry retains its separate pre-check. |
| AF-T24 | Assigned human identifies a material formal assessment gap. | Communicate meaningful feedback and opportunity to improve under disclosed programme rules; programme determines resubmission evidence. Do not invent universal fees/attempts or automatically pass. |
| AF-T25 | The expected human assessment review window changes. | Show the expected window and appropriately notify the learner of its change; do not assert an unapproved fixed turnaround. |
| AF-T26 | A third party verifies an earned certificate. | Confirm only necessary details using an approved learner-control or scoped-link design; do not expose sponsored learning records or create a public directory by default. |

## 4. Dependencies and boundaries

Trace approved AG, FDE and both FQP programme sources for each actual requirement; define review capacity, programme-specific rules, verification privacy and accessibility with appropriate human and qualified legal/privacy review. Candidate checks are unexecuted and require separately authorised tests with expected/actual results and human review. Publishing or approving this amendment does not constitute a formal assessment, issue a certificate or authorise development or release.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded AD-01–04 entry, feedback, review-window and certificate-verification integration. |
| v1.0 | 2026-11-23 | Founder approved scoped AD-01–04 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
