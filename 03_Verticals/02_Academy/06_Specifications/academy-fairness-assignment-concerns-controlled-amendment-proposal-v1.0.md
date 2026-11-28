---
title: "Academy — Fairness and Assignment Concerns Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-fairness-assignment-concerns-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-onboarding-governance-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.6]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.7]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-fairness-assignment-concerns-controlled-amendment-proposal-v1.0.md"
tags: [academy, fairness, assessment, controlled-amendment, locked]
---

# Academy — Fairness and Assignment Concerns Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** Integrates approved OG-15 and reviews existing coverage of OG-14. It appoints no reviewer, creates no operational process, and authorises no test, development or release.

## 1. Recommendation and comparison

**Approved:** add two complementary requirements and checks to support and assessment specifications. Alternatively leave OG-15 in the approved gap document and rely on the current partial assessment challenge/conflict provisions; this avoids new versions but leaves general unfair-treatment concerns and the faculty/assessor disclosure route less explicit. Founder approved this specific proposal.

| Source | Existing coverage / treatment |
|---|---|
| **D-074, OG-15**; [[academy-assessment-faculty-certificate-detailed-specification-v1.3-archived-2026-11-23|Assessment v1.3]] AF-03/07–09 | AF-03 already requires conflict review and an independent assigned human; AF-07 addresses unassessable evidence and AF-08 assessment challenges. AF-23 adds the faculty/assessor route to disclose assignment concerns before proceeding; it does not replace these safeguards or programme challenge rules. |
| **D-074, OG-15**; [[academy-support-governance-trace-safety-detailed-specification-v1.3-archived-2026-11-23|Support v1.3]] SG-01/03/15 | Human support and scoped handoff already exist. SG-21 makes the general learner unfair-treatment concern route and outcome explicit, including but not limited to assessment challenges. |
| **D-080, OG-14**; [[academy-organisation-programme-entitlement-detailed-specification-v1.3|Organisation v1.3]] OE-14 and OE-T14 | Existing requirement already says final entitlement removal ends allocation and the removed programme's credit is assessed; OE-T14 checks distinct AG then final FDE removal. **No duplicate amendment recommended.** Allocation reuse, credit value and accounting remain open; this is source comparison, not evidence of an executed check or complete lifecycle trace. |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment Architecture]], [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance Requirements]] | Existing human decision, fairness, challenge, privacy and conflict rules continue to govern. No blanket access to evidence, guaranteed timing or automatic decision is created. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the named detailed specifications, preserving existing rows and identifiers; IDs were checked, prior versions archived and active links repaired. No organisation specification amendment was made for OG-14.

### Support, Governance, Trace and Safety

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| SG-21 | Provide a route for learners to raise unfair-treatment concerns for human review and receive an outcome. Route assessment challenges under applicable programme rules and other concerns appropriately. **D-074**, OG-15. | CMP-18/19; SG-T21 | Define confidential accessible routing, independent review authority, conflict handling, communication and capacity. No guaranteed response time or automatic outcome; protect information and independently authorise access. |

### Assessment, Faculty and Certificate

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| AF-23 | Faculty and assessors can disclose conflicts, insufficient evidence or other assignment concerns to Quintuple before proceeding. **D-074**, OG-15. | CMP-15/16/18; AF-T23 | Define confidential route, appropriate human review, scope, communication and reassignment. Preserve independently assigned human decision, existing challenge rules, conflict management and unable-to-assess handling; no automatic pass or failure. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| SG-T21 | Learner raises an unfair-treatment concern, including one outside an assessment challenge. | Route to authorised human review and communicate an outcome as appropriate; protect information and use applicable programme rules for assessment challenges. |
| AF-T23 | Assigned assessor reports conflict or insufficient evidence before proceeding. | Route concern for authorised human review; do not proceed outside assignment and conflict rules or convert insufficient evidence automatically into pass/fail. Communicate next permitted action as appropriate. |

## 4. Dependencies and boundaries

Define review ownership, independent conflict-managed fallback for a solo Founder, handling of confidential evidence, accessible communications and capacity. Qualified legal/privacy review may be needed; no arbitrary deadline or new role is selected. OE-14/T14 remain the relevant existing seat/credit coverage, not proof of credit accounting, implementation or test execution. Wider programme-source trace and the remaining gap groups continue separately.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed OG-15 fairness and assignment concerns integration, and recorded existing OG-14 coverage. |
| v1.0 | 2026-11-23 | Founder approved scoped OG-15 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
