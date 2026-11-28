---
title: "Academy — Onboarding, Role Home and Support Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-onboarding-role-home-support-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-approved-gap-integration-register-v1.0]]", "[[academy-onboarding-governance-gap-requirements-v1.0]]", "[[academy-identity-account-access-detailed-specification-v1.5]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.7]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.5]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-onboarding-role-home-support-controlled-amendment-proposal-v1.0.md"
tags: [academy, onboarding, assessment, support, controlled-amendment, locked]
---

# Academy — Onboarding, Role Home and Support Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the three specifications.** This batch integrates approved [[academy-onboarding-governance-gap-requirements-v1.0|OG-01–06]] into identity, assessment/faculty and support specifications. No onboarding fields, mandatory completion criteria, service commitments, implementation, tests or release are selected or performed. Existing locked sources govern.

## 1. Recommendation and scope

**Approved:** add six clear requirements and associated candidate checks across three current specifications. They describe the guided first experience, correction and recommendations, faculty/assessor home, assessment readiness, own support status and appropriate faculty escalation.

**Alternative:** keep the approved OG requirements only in their separate gap document. That avoids new versions but increases the risk that onboarding and role-specific flows omit a settled user-facing requirement. Controlled next versions of the three named specifications contain the exact additions below; prior versions are preserved and active references repaired. This does not approve data collection, a UI design, account changes, actual assessment or human staffing.

## 2. Source comparison and constraints

| Source | Existing coverage / intended addition |
|---|---|
| **D-045, D-060; OG-01–02**; [[academy-identity-account-access-detailed-specification-v1.0-archived-2026-11-23|Identity v1.0]] IA-02/03/11/18 | Verification, separate role scope and correction/deletion route already exist; IA-19–20 add guided first-signup experience, personalised home/recommendations and correction routes. Decide each information item, why needed and how used only **after full requirements are captured**. No required fields, screens, consent assumption or completion rule selected. |
| **D-051, D-053; OG-03–04**; [[academy-assessment-faculty-certificate-detailed-specification-v1.2-archived-2026-11-23|Assessment v1.2]] AF-02/03/19 | Formal review disclosure, independent human assignment and scoped work area already exist. AF-21–22 specify candidate stage visibility, scoped role home and readiness/acknowledgement. Selection, qualification and assignment remain distinct. Acknowledgement is not automatically consent. |
| **D-055, D-059; OG-05–06**; [[academy-support-governance-trace-safety-detailed-specification-v1.0-archived-2026-11-23|Support v1.0]] SG-01/03 | Direct human route and minimised handoff already exist. SG-14–15 specify own-request status and faculty escalation/unassessable-evidence communications. No default transfer of ordinary Tutor chats or promise of immediate response. |
| [[academy-authorization-architecture-v1.2|Authorization]], [[academy-tutor-architecture-v1.2|Tutor]], [[academy-product-scope-and-first-release-boundary-v0.4|Product Scope]] | Preserve email verification before Academy/product/programme information or free lessons, organisation verification before paid actions/invitations, separate accounts and fixed learning sequence. Define accessible paths without assuming exact onboarding/verification order. |

## 3. Exact approved additions

These exact rows and checks were appended in controlled next versions; existing identifiers were preserved and reserved IDs checked for collisions.

### A. Identity, Accounts and Access — add IA-19–20

| ID | Approved requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| IA-19 | A guided onboarding wizard is the first experience after sign-up for every user; the relevant personalised home follows on sign-in. Guide users towards relevant recommendations and meaningful personalisation. **D-045**, OG-01. | CMP-01/04/26; IA-T22 | Decide information, purpose, necessity and use only after full requirements are captured; define role paths, applicable verification ordering, accessibility and continuation. Do not invent mandatory fields, completion rules or consent. Preserve separate accounts and current verification boundaries. |
| IA-20 | Provide a route to correct onboarding information: straightforward edits where permitted and Quintuple review where identity, verification or records require it. Explain recommendations concisely and allow exploration of other eligible options. **D-060**, OG-02. | CMP-04/18/26; IA-T23 | Define permitted edits, evidence, review and notification after fields are agreed. Recommendations cannot bypass eligibility or alter the fixed programme sequence; correction is not permission to merge accounts. |

### B. Assessment, Faculty and Certificate — add AF-21–22

| ID | Approved requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| AF-21 | The faculty/assessor home shows only authorised assignments and actions. Faculty candidates can see application, eligibility review, prerequisites, FQP progress and qualification as distinct stages. **D-051**, OG-03. | CMP-03/15/16/26; AF-T21 | Independently check active role, current assignment and scope. Define accessible states and task paths; nomination, selection, qualification and assignment do not automatically confer each other or grant unrelated evidence access. |
| AF-22 | Show an assessment-readiness checklist of completed and outstanding programme requirements and the next available action. Before Professional Review explain purpose, AI involvement, recording, evidence use and human assessment; request acknowledgement of disclosed rules. **D-053**, OG-04. | CMP-15/16/26; AF-T22 | Establish reliable programme-specific criteria, source/evidence, accessible wording and qualified legal/privacy review. Readiness is not a formal pass or certificate; acknowledgement is not automatically consent. |

### C. Support, Governance, Trace and Safety — add SG-14–15

| ID | Approved requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| SG-14 | Users can view their own in-Academy support requests and appropriate status, with email follow-up where appropriate. **D-055**, OG-05. | CMP-03/18/23/26; SG-T14 | Independently authorise account, recipient and case scope; define privacy-safe statuses, accessibility, delivery and human capacity. No fixed response-time guarantee; ordinary email goes to the active address under approved exceptions. |
| SG-15 | When faculty escalation is appropriate, explain what will be shared and what happens next. If evidence cannot be assessed, explain and direct the learner to the next permitted action. **D-059**, OG-06. | CMP-15/16/18; SG-T15 | Share only necessary independently authorised context and obtain learner approval where required; do not automatically transfer ordinary Tutor chats. Unable-to-assess is not automatic pass/fail; define human capacity, permitted action and exception handling. |

## 4. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| IA-T22 | A person signs up for a personal or sponsored account. | Provide guided first experience and relevant home; preserve applicable email/organisation verification and account isolation without invented mandatory information. |
| IA-T23 | User corrects an ordinary onboarding detail and separately requests an identity-sensitive change. | Allow authorised straightforward edit or route to Quintuple review as appropriate; explain recommendations and keep eligibility and fixed sequence intact. |
| AF-T21 | Candidate is qualified but not assigned to a learner. | Show applicable stage and authorised actions, not unrelated learner evidence or assessor authority. |
| AF-T22 | Learner has outstanding assessment requirements before Professional Review. | Show completed/outstanding items and next permitted action; explain AI, recording, evidence use and human assessment and request acknowledgement, without treating readiness as pass or consent. |
| SG-T14 | User opens their support status and guesses another person's case ID. | Return only own authorised status; block unrelated case, protect details and use appropriate follow-up without promising a service deadline. |
| SG-T15 | Faculty escalation is appropriate for evidence that cannot be assessed. | Explain next steps and necessary sharing; obtain applicable approval and independent authority. No automatic transfer of ordinary Tutor chat or automatic pass/fail. |

Existing IA-01–18, AF-01–20 and SG-01–13 and their checks continue unchanged. Synthetic fixtures, current identity/role facts, expected/actual results and human review are needed before separately authorised testing; nothing above proves UI or policy enforcement exists.

## 5. Open work and recommendation

- Finish full decision, programme-source and user-journey trace **before selecting onboarding data fields or required completion steps**. Document each proposed category's purpose, necessity, access, retention and protection; independently assess lawful basis and accessibility.
- Define verification/order and correction paths without bypassing email verification, organisation verification, account separation or approved identity recovery rules.
- Agree real assessment/readiness criteria, role assignment and faculty support capacity; no persona is granted human assessment or appointment authority.
- Specify UI, messaging and service contracts with privacy/security review later. Distinct development, data access, actual testing and release decisions remain required.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded integration of OG-01–06 into identity, assessment and support specifications with six unexecuted candidate checks. |
| v1.0 | 2026-11-23 | Founder approved this scoped amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
