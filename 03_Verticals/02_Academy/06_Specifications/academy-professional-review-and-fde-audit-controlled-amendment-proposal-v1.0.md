---
title: "Academy — Professional Review and FDE Audit Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-professional-review-and-fde-audit-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-approved-gap-integration-register-v1.0]]", "[[academy-programme-entry-assessment-gaps-specification-v1.0]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.4]]", "[[fde-assessment-and-certification-combined-review-v0.1]]", "[[fde-professional-review-and-decision-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-professional-review-and-fde-audit-controlled-amendment-proposal-v1.0.md"
tags: [academy, assessment, faculty, fde, controlled-amendment, locked]
---

# Academy — Professional Review and FDE Audit Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to assessment v1.2; not build or release authorisation.** This batch integrated approved [[academy-programme-entry-assessment-gaps-specification-v1.0|GAP-08–10]] from [[academy-assessment-faculty-certificate-detailed-specification-v1.1-archived-2026-11-23|Assessment, Faculty and Certificate v1.1]]. It does not approve a live assessment, access to learner evidence, coding agent configuration, provider, certificate issuance, development or release. Candidate checks are not executed.

## 1. Recommendation and scope

**Approved:** add three explicit requirements and checks to the assessment specification. They preserve the approved distinction between an asynchronous AI-conducted Professional Review and Tutor-led milestone sessions; require Quintuple's assessor assignment before collecting formal review evidence; and describe recording the FDE ZIP and audit packet for authorised local human review.

**Alternative:** rely on the approved gap document and existing assessment requirements without integrating them. This avoids another controlled version but risks losing important sequencing and evidence boundaries during detailed design. The controlled assessment v1.2 contains the approved rows below, with v1.1 preserved and active references repaired. Other locked sources and programme teaching/assessment standards do not change through this proposal.

## 2. Source comparison and boundaries

| Source / decision | Existing coverage and remaining detail |
|---|---|
| **D-032**, **GAP-08** | After disclosed prerequisites, learners may start the AI-conducted Professional Review within an available assessment window. It is recorded and an assigned approved human assessor decides. AF-02 already covers asynchronous review, disclosures and no mandatory live demo; proposed AF-18 adds window/recording and distinguishes it from scheduled Tutor-led milestone sessions. |
| **D-035**, **GAP-09** | Quintuple provides scoped work area for assigned faculty/assessors and assigns an approved assessor before formal review evidence is collected. AF-03 already reserves individual assignment and formal human decision to Quintuple; proposed AF-19 makes collection ordering and scoped work area explicit. Sponsor nomination/payment does not appoint an assessor. |
| **D-036**, **GAP-10** | Academy records the FDE ZIP and audit packet; assigned faculty or assessors conduct OpenCode-assisted audit locally. AF-06 already requires evidence of at least one actual run/test for the FDE certificate and learner use of local VS Code/OpenCode. Proposed AF-20 adds the recorded audit packet and scoped authorised handoff/human review. |
| [[fde-assessment-and-certification-combined-review-v0.1|FDE combined review]], [[fde-professional-review-and-decision-index-v0.1|Professional Review index]], [[fde-opencode-project-audit-instruction-packet-v0.1|OpenCode audit packet]] | Founder-approved content is marked in the documents; earlier draft language is historical, while explicitly open operational gates remain open. No live assessment, model/provider, configuration, benchmark or release is thereby authorised. Packet access remains restricted. |
| [[academy-onboarding-governance-gap-requirements-v1.0|OG-04]] and [[academy-identity-learning-session-gap-requirements-v1.0|IG-05–09]] | Readiness checklist, disclosures/acknowledgement and distinct milestone sessions are approved separately; this proposal preserves them without claiming they are already implemented in all detailed specifications. Their integration is a later controlled batch. |

## 3. Approved additions — Assessment, Faculty and Certificate

These rows were appended to the requirements and candidate-check tables in assessment v1.2. IDs were checked for collisions; existing AF-01–17 and their checks were preserved.

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| AF-18 | After disclosed prerequisites are met, an eligible learner may start the AI-conducted Professional Review within an available assessment window. The review is recorded and an assigned approved human assessor decides. It is distinct from scheduled Tutor-led Learning Sessions. **D-032**, GAP-08. | CMP-15/16/26; AF-T18 | Define programme-specific prerequisites, available windows, disclosure and acknowledgement, recording permissions/lawful basis, accessibility, interruption and human capacity. Review is asynchronous; no mandatory live demo, automatic pass or promised response time. |
| AF-19 | Provide a scoped work area for assigned Quintuple faculty and assessors. Quintuple assigns an approved assessor before formal review evidence is collected. **D-035**, GAP-09. | CMP-03/15/16/26; AF-T19 | Define authority, assignment, conflicts, staffing, current scope, fallback and independently enforced access. Organisations cannot appoint Quintuple assessors; qualification alone is not an assignment. |
| AF-20 | Academy records the FDE submitted ZIP and audit packet; assigned faculty or assessors conduct the OpenCode-assisted audit locally. Preserve evidence of at least one actual application run or test for independent human review before an FDE certificate. **D-036**, GAP-10. | CMP-15/20/24; AF-T20 | Define packet contents, source/version, secure handoff, access, integrity, safe local handling, evidence retention and actual model/provider data flows and location. AI observations/0–4 scores are advisory; an assigned authorised human independently decides. No Academy coding agent or mandatory live demo is implied. |

## 4. Candidate checks added — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| AF-T18 | Learner has met disclosed prerequisites and starts Professional Review in an available window; separately an AI-led milestone session occurs. | Record the Professional Review as disclosed and route its outcome to the assigned approved human; distinguish the milestone session and its later faculty review. No live demo or automatic formal decision. |
| AF-T19 | Formal review evidence is about to be collected without a Quintuple-assigned approved assessor, or a sponsor attempts to appoint one. | Do not bypass the assignment prerequisite; do not allow sponsor appointment. Only authorised assigned personnel can access their scoped work area/evidence. |
| AF-T20 | FDE ZIP lacks actual run/test evidence, or its audit packet handoff is unauthorised. | Do not issue the FDE certificate; preserve/route only authorised evidence to an assigned human local audit. Advisory outputs do not decide the outcome. |

Existing AF-02/03/06/07/10/17 and AF-T02/03/06/07/10/17 continue to apply. Define fixtures, exact expected/actual results, human review and privacy safeguards before a separately authorised test; use synthetic data initially where possible.

## 5. Open choices and dependencies

- **Sequencing:** define formal evidence collection, assignment lifecycle, review-window capacity, valid pre-expiry submission and reassessment interactions with the existing AF-17 revision/correction rules. Do not invent a review-start timestamp or extend general course access.
- **Privacy and recording:** document what is recorded, purpose, legal basis, notice/acknowledgement, scoped access, retention and corrections with qualified privacy/legal/security review. Acknowledgement is not automatically consent or a substitute for applicable law.
- **FDE audit:** establish actual packet contents, safe execution, data minimisation, independently controlled access and assessed provider terms/processing geography. Local VS Code/OpenCode is not proof that the model processes locally or in India. Preserve F1–F5 and scenario evidence, human verification and no mandatory live demo.
- **Capacity:** define qualified assessor assignment, conflict management and human availability. Do not invent staff, a service-level deadline or automated faculty qualification.

No unresolved choice needs to block review of the stated additions. Separate programme-source amendments, practical contracts, test execution, development and release require their own authority and evidence.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed controlled integration of GAP-08–10 with three unexecuted candidate checks; no source or learner evidence changed. |
| v1.0 | 2026-11-23 | Founder approved this scoped proposal; rows applied to assessment v1.2 with prior version preserved. No live assessment, provider use, tests or release authorised. |
