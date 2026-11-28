---
title: "Academy — Privacy Rights, Improvement and Review Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-privacy-rights-improvement-review-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-onboarding-governance-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.7]]", "[[academy-identity-account-access-detailed-specification-v1.6]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.4]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-privacy-rights-improvement-review-controlled-amendment-proposal-v1.0.md"
tags: [academy, privacy, governance, controlled-amendment, locked]
---

# Academy — Privacy Rights, Improvement and Review Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** Integrates approved OG-11–13. No data use, provider, notice wording, retention period, deadline, implementation, tests or release is approved here.

## 1. Recommendation and source comparison

**Approved:** integrate three requirements and candidate checks in the current support and identity specifications, with prior versions preserved. Alternatively leave the approved requirements in the gap document: fewer version changes, but notices, rights and ongoing review would remain less visible where detailed work is planned. Founder approved this specific proposal.

| Source and existing coverage | Proposed clarification |
|---|---|
| **D-076, OG-11**; [[academy-support-governance-trace-safety-detailed-specification-v1.2-archived-2026-11-23|Support v1.2]] SG-17 requires category-level documentation; [[academy-ai-teaching-knowledge-detailed-specification-v1.4|AI Teaching v1.4]] TK-12 prohibits unapproved provider training. | SG-19 adds improvement-use disclosure, minimisation and review, while explicitly preserving the separate training decision and qualified reviews. No new data use is approved. |
| **D-077, OG-12**; [[academy-identity-account-access-detailed-specification-v1.2-archived-2026-11-23|Identity v1.2]] IA-18 routes correction/deletion for verified review. | IA-22 adds clear notice and access requests without assuming universal rights, timelines, immediate deletion or weakening account isolation. |
| **D-078, OG-13**; [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance Requirements]] §2 already requires change-triggered and periodic control review. | SG-20 brings that direction to the detailed specification; frequency, owner and evidence remain to be specified, and a document is not evidence of review. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the named detailed specifications, preserving existing rows and identifiers; IDs were checked, prior versions archived and active links repaired.

### Support, Governance, Trace and Safety

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| SG-19 | Define and disclose permitted product-improvement uses of learner information, minimise data, restrict access and review proposed new uses before adoption. **D-076**, OG-11. | CMP-19/20/24; SG-T19 | Model training using learner data is not approved: it needs a separate explicit decision and provider, privacy and legal review. Notice is not automatically consent; actual uses, provider terms, lawful basis, access and retention need review. |
| SG-20 | Review relevant governance controls when a programme, provider, data use or material workflow changes and periodically thereafter. **D-078**, OG-13. | CMP-19/20/25; SG-T20 | Define accountable review owner, triggers, frequency and evidence. Approval of a document is not proof that an operational review occurred; material changes need applicable separate authority and checks. |

### Identity, Accounts and Access

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| IA-22 | Provide clear notice and a route for users to request access, correction or deletion, subject to applicable identity checks, rights and retention obligations. **D-077**, OG-12. | CMP-04/18/23; IA-T25 | Qualified review determines applicable rights and timing; no unconditional immediate deletion or indefinite retention. Preserve separate accounts, sponsored boundaries, independently retainable certificates and applicable audit/assessment records. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| SG-T19 | A provider proposes training on learner conversations under an improvement notice. | Do not infer permission from notice; block training absent separate explicit approval and provider, privacy and legal review. Minimise and restrict any independently approved use. |
| SG-T20 | A provider or material workflow changes. | Trigger review of relevant controls before adoption and record the outcome under defined governance; do not assume a review or approval already occurred. |
| IA-T25 | A user requests access, correction or deletion of information. | Provide notice and route the request for applicable identity, rights and retention review; do not promise unconditional deletion or expose another account. |

## 4. Dependencies and boundaries

Qualified privacy/legal review must determine actual rights, lawful basis, notices, retention and response obligations. Define the review owner, triggers, frequency and evidence; verify actual provider terms and location before any permitted processing. Existing higher authorities, independent access checks, persona denial routing and no automatic cross-account transfer remain intact. No model training, test, development, external access or release follows from publishing or approving this authoring amendment.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded OG-11–13 integration and three unexecuted candidate checks. |
| v1.0 | 2026-11-23 | Founder approved this scoped amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
