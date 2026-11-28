---
title: "Academy — Progress, Activity Labels and FQP Verification Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-progress-activity-fqp-verification-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-assessment-delivery-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-content-learning-delivery-detailed-specification-v1.2]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.7]]", "[[academy-learning-experience-architecture-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-progress-activity-fqp-verification-controlled-amendment-proposal-v1.0.md"
tags: [academy, learning, progress, faculty, controlled-amendment, locked]
---

# Academy — Progress, Activity Labels and FQP Verification Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** Integrates approved AD-05–07. No implementation, approved evidence document, assessor appointment, test, development or release is authorised here.

## 1. Recommendation and source comparison

**Approved:** add three requirements and candidate checks to content/delivery and assessment specifications. Alternatively leave the approved details in the gap document and higher sources: that avoids new versions but leaves save-failure communication, activity labels and human AG FQP completion verification less explicit in the detailed specifications. Founder approved this specific proposal.

| Source | Existing coverage / proposed addition |
|---|---|
| **D-152, AD-05**; [[academy-content-learning-delivery-detailed-specification-v1.1-archived-2026-11-23|Content v1.1]] CD-08/T08 | Existing saved-position rules distinguish actually saved work but do not specify a failure notice. CD-23 adds clear communication and a practical next step without promising lost data recovery. |
| **D-153, AD-06**; Content CD-07/T07 | Existing requirement prevents optional work becoming an undisclosed prerequisite. CD-24 adds clear required/optional labels; actual activity classification remains programme-specific and must be verified. |
| **D-160, AD-07**; [[academy-assessment-faculty-certificate-detailed-specification-v1.5-archived-2026-11-23|Assessment v1.5]] AF-11/T11 and [[ag-fqp-complete-qualification-proposal-v0.2|AG FQP source]] | Existing row requires verified full AG completion before AG FQP study but leaves verification open. AF-27 explicitly requires authorised Quintuple personnel to verify an approved completion record including formal components. Certificate may be pending, and purchase/qualification/assignment remain distinct. |
| [[academy-programme-and-content-architecture-v1.3|Programme and Content]], [[academy-authorization-architecture-v1.2|Authorization]] | Preserve fixed programme order, entitlement checks, separate account privacy and source authority. FDE FQP experienced-entry practical pre-check is a separate pathway; do not extend this AG FQP gate to it. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the two named specifications, preserving existing identifiers and rows; IDs were checked, prior versions archived and active links repaired.

### Content and Learning Delivery

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| CD-23 | Clearly notify the learner when recent progress could not be saved and offer a practical next step where possible. **D-152**, AD-05. | CMP-10/26; CD-T23 | Define trustworthy detection, confirmed saved versus unsaved state, retry, accessible communication and recovery. Do not guarantee recovery of unsaved work, transfer across accounts or bypass the required programme sequence. |
| CD-24 | Clearly label required versus optional activities; optional practice must not become an undisclosed prerequisite. **D-153**, AD-06. | CMP-09/10/26; CD-T24 | Classify approved programme activities, designated formal requirements and actual sequence; verify labels and accessibility before release. A label does not independently change programme requirements. |

### Assessment, Faculty and Certificate

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| AF-27 | Before AG FQP study unlocks, authorised Quintuple personnel verify an approved record showing completion of all AG requirements, including formal components. **D-160**, AD-07. | CMP-03/08/15/16; AF-T27 | Define authorised role, acceptable records, identity matching, review, audit and timing. Certificate issuance may be pending after full completion is verified; purchase does not establish completion or confer qualification or assignment. Experienced FDE FQP entry follows its separate application and practical pre-check. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| CD-T23 | Save fails after a lesson interaction. | Clearly distinguish unsaved work from the confirmed saved position and offer an available practical next action; do not guarantee recovery. |
| CD-T24 | Learner skips clearly labelled optional practice. | Do not block progress by treating it as an undisclosed prerequisite; retain actual required programme steps and labels. |
| AF-T27 | Candidate purchases an AG + AG FQP bundle but lacks verified formal AG completion; another has an approved full completion record verified by authorised Quintuple personnel while certificate is pending. | Block AG FQP study for the first; permit the second subject to other current access conditions. Neither purchase nor study confers qualification or assignment. |

## 4. Dependencies and boundaries

Trace actual approved programme activities and AG FQP sources; define save-state reliability, accessible messaging, completion-record trust, qualified human review and operational capacity. No automatic verification, external completion substitute, arbitrary rule or privacy bypass is selected. Candidate checks are unexecuted and require separately authorised tests with expected/actual results and human review. No development, external system access or release follows from publishing or approving this authoring amendment.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded AD-05–07 progress, activity labels and AG FQP completion-verification integration. |
| v1.0 | 2026-11-23 | Founder approved scoped AD-05–07 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
