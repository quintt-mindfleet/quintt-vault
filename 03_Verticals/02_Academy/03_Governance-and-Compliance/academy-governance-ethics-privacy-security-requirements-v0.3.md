---
title: "Quintuple Academy — Governance, Ethics, Privacy, Security and Compliance Requirements"
type: vertical-kb
status: locked
version: v0.3
supersedes: "[[academy-governance-ethics-privacy-security-requirements-v0.2-superseded-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ethicspod, legalpod, ctopod, pmopod]
related:
  - "[[academy-product-definition-and-vision-v0.2]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.4]]"
  - "[[academy-user-experience-and-journeys-v0.3]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-learning-experience-architecture-v1.2]]"
  - "[[academy-tutor-architecture-v1.2]]"
  - "[[academy-assessment-and-certification-architecture-v1.2]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/03_Governance-and-Compliance/academy-governance-ethics-privacy-security-requirements-v0.3.md"
tags: [academy, governance, ethics, privacy, security, compliance, approved]
---

# Quintuple Academy — Governance, Ethics, Privacy, Security and Compliance Requirements

> **Founder-approved and locked.** This document consolidates Founder-directed requirements and identifies further work. It is not legal advice, proof of compliance, an implemented control, a production-release decision or an amendment to a locked authority. No development, backup, provider use or external-system action is authorised by this document.

## 1. Purpose, scope and authority

These requirements apply to the intended first-release Academy experience, including B2C and B2B accounts, programmes, onboarding, AI tutor and audio, faculty qualification, assessment, support and operations. They build on the [[academy-product-scope-and-first-release-boundary-v0.4|approved scope]] and [[academy-user-experience-and-journeys-v0.3|approved user journeys]]. The [[academy-authorization-architecture-v1.2|authorization architecture]] and other locked architectures and programme authorities remain in force.

Academy is governance-first: learners' privacy, meaningful human oversight and accountable decisions are part of the service, not an optional later layer. Academy qualifications attest programme-defined capabilities, not employment or a complete judgment of a person. Requirements here need detailed specifications, implementation evidence and appropriate review before release. Separate decisions and authorisation are required for development and deployment.

**Current approved directions:** Authorization §5 records the multi-entitlement learner-seat and programme-specific credit direction. Approved AG FQP sources require verified full AG completion, including formal requirements, before AG FQP study; certificate issuance may follow verified completion. Verification, commercial valuation, implementation and operational arrangements remain open. No exception or PMO record silently changes locked documents.

## 2. Accountability, decisions and exceptions

- The Founder is initially the accountable governance owner; responsibilities must be documented, with appropriate specialist advice. The Founder answered “1” to the ownership question, interpreted as the first option; confirm if this interpretation is incorrect. Necessary independent assessment and qualified review remain separate; Founder ownership is not evidence that they occurred.
- Document who can decide, implement, review and escalate relevant actions, including assessment assignments, provider adoption, privileged access, support, incidents and release. Define delegation, conflicts, cover and availability as the organisation grows. An organisation cannot appoint a Quintuple assessor.
- Record governance exceptions with the reason, risk, approver, duration and review or expiry. Do not waive requirements that cannot lawfully or safely be waived. Define applicable authority and scope; an exception does not amend locked architecture.
- Review affected controls when a programme, provider, data use or material workflow changes, and periodically thereafter. Ownership, review frequency and evidence need definition.
- Provide learners a route to raise unfair-treatment concerns for human review and receive an outcome. Route assessment challenges under the applicable assessment rules; route other concerns appropriately. Define fair handling, conflicts, accessibility and timelines rather than assuming them.

## 3. Personal information, privacy and rights

### 3.1 Collection and purpose

Before collecting a category of personal information, document its purpose, necessity, who needs access, protection, retention and disposal. Collect only suitable information needed for the relevant decision. Identify appropriate lawful handling and user notices through qualified privacy/legal review. Do not assume a common lawful basis, retention period or statutory response deadline for all categories.

The onboarding wizard remains an **ongoing requirement**: after wider Academy requirements are captured, determine the information needed for each user, why, whether it is required, how it is used, corrected and protected, and when it is deleted. This document does not decide the questions, fields or mandatory data. Do not infer that useful personalisation requires collecting health, psychological or other highly personal information.

### 3.2 Information categories to assess

| Category / purpose | Direction and unresolved controls |
|---|---|
| Account, identity and access | Use necessary account information for identity, verification, authorisation, recovery and service delivery; define fields, notices, storage and lifecycle. Keep B2C and B2B accounts and emails separate; do not transfer personal learning records. |
| Organisation and representative verification | Collect suitable evidence needed for the decision, allow appropriate alternatives, limit access and define retention and deletion before use. PAN, GST or registration details may be relevant but are not mandatory for every organisation by default. |
| Learning progress and activity | Use approved programme progress to support continuity and relevant authorised reporting; define correction and retention. Progress alone does not establish competence. |
| Tutor conversations and saved learning context | Private tutor conversations are not automatically shared with faculty or sponsors. Saved memory is distinct from conversation and formal evidence; allow learners to inspect and request correction/removal of applicable saved context under governed rules. Define privacy, access and retention. |
| Assessment evidence, recorded reviews and outcomes | Restrict access to learner and authorised assigned personnel as appropriate; log sensitive access and retain under an approved policy. Define learner visibility, challenge handling, evidence retention and lawful exceptions. Sponsors see authorised status and outcomes, not raw answers or faculty notes by default. |
| Support and incident records | Record only necessary details, limit access and define retention, user notices and escalation. Support access to sensitive material follows §4. |
| FDE fictional project and audit packet | Define safe upload, access, local review, evidence version and retention. Project processing exceptions do not extend to learner records or recorded review conversations. |

If a learner unexpectedly shares health or other highly personal information, respond respectfully and provide appropriate support guidance under reviewed tutor and escalation rules. Do not design the tutor to seek such information for personalisation. Define safe handling and retention before implementation; no diagnosis, emergency service or medical capability is implied.

### 3.3 Requests and improvement use

Provide clear notices and a route to request access, correction or deletion, subject to applicable rights, identity checks and retention obligations. Provide straightforward edits where permitted; route changes requiring review to Quintuple. Define timelines and identity checks following qualified review. Do not promise unconditional immediate deletion or indefinite retention.

Define and disclose permitted product-improvement purposes, minimise information and restrict access. Review proposed new uses before adoption. **Use of learner information for model training is not approved by this direction**; any such proposal requires a separate decision and provider, privacy and legal review. Do not assume providers' data practices from marketing.

## 4. Security, authorisation and audit

- Use approved roles, relationships, current assignments, entitlements and conditions to restrict access. Default-deny and the role-specific rules of the locked authorization architecture apply; a role switch does not grant access. Keep B2C/B2B accounts and organisations separate.
- Grant personnel access only for an approved role and current need, review it periodically and promptly remove or adjust it when work or assignment ends. Define an access register, review frequency, ownership and offboarding.
- Sensitive support access defaults to learner approval and minimum necessary scope for a defined purpose, is recorded and is removed when no longer needed. Controlled exceptional grounds must follow the locked architecture; define approvals, expiry and notification. No credential disclosure through support.
- Record significant governed events, including role and access changes, entitlements, payment decisions, assessment assignments/outcomes and approved sensitive access. Limit audit-log access and define retention and protection; do not treat all ordinary private tutor chats as general audit logs. The locked architecture states ordinary roles may not alter audit history; lawful handling and retention remain to be designed.
- Protect assessment and verification evidence with authorised access, appropriate storage and transmission safeguards, and documented retention. Detailed security requirements, vulnerability management, authentication, provider configurations and verification evidence still require specification and review; no control is represented as implemented.

### Persona interactions and trace privacy

Clearly identify each persona as AI and provide appropriate human escalation. For each persona interaction, maintain a minimised trace appropriate to purpose, including participants, relevant purpose, permission decision and outcome, and link authorised handoffs. This does not make ordinary private conversations general audit records or automatically authorise full-conversation capture. Define lawful basis, notice, fields, access, retention, correction and disposal through qualified review; reviewers and administrators do not receive unrestricted content access merely because of their roles.

## 5. AI, tutor and human oversight

1. **Disclosure:** clearly identify AI interactions and explain their purpose, important limitations and relevant human review at appropriate points. Before recorded Professional Review, explain AI involvement, recording, evidence use and human assessment and request acknowledgement of disclosed rules. Before faculty-reviewed Tutor-led Learning Sessions, explain the relevant evidence review and if a session counts as formal assessment. Wording, accessibility and legal basis require review.
2. **Role limits:** the tutor supports teaching and appropriate practice within approved curriculum, honestly communicates uncertainty and offers appropriate support or escalation. It must not independently determine qualification or certify. Recommendations must be understandable, revisable and within eligibility and programme sequence.
3. **Evidence and inference:** clearly distinguish what a learner said or did, AI interpretation and uncertainty. Assigned faculty and assessors can review supporting evidence and disagree; human decision-making remains independent. Ordinary conversations are not automatically faculty-reviewed.
4. **Quality before release:** test representative scenarios, including uncertainty, inappropriate requests, inaccuracies and escalation; review failures and fixes. Define test cases, acceptance thresholds, responsible reviewers and evidence later. Synthetic test results do not demonstrate real-learner outcomes.
5. **Issues after release:** assess and contain serious tutor-quality or safety issues under incident authority; containment may include temporarily disabling the affected capability, with appropriate communication. Preserve other authorised content where technically possible. Define response, restart and review procedures.
6. **Provider/model change:** before adoption, assess material changes against approved uses, data handling, quality and safety; keep a change record. Specify monitoring and response to changes initiated by providers, including when advance notice is unavailable. A chosen provider is not approved merely because it is named.

### Human persona oversight

Maintain accountable human oversight of each persona. Routine responses already within approved authority do not require individual human preapproval; use sampling and escalation as appropriate. Formal assessment outcomes and other reserved decisions remain with the independently authorised human. Human reviewers' own access remains independently authorised for purpose and scope; review status alone does not grant private content access.

## 6. Assessment, fairness and faculty

Quintuple controls current curricula, faculty and assessment. Nomination, complimentary access, application acceptance, qualification and assignment are different stages. For each formal review, Quintuple assigns an approved human assessor before formal evidence collection. An assessor decides independently under approved programme rules; AI output and OpenCode-assisted FDE audit scores are advisory.

Faculty and assessors need a route to disclose conflicts, insufficient evidence and other concerns to Quintuple before proceeding. Quintuple reviews and may reassign; nobody assesses their own submission. Define role-appropriate access and assignment, time and review processes. Provide learner feedback, challenge or reassessment under disclosed rules. If evidence cannot be assessed, explain and direct the learner to the next permitted action; unable-to-assess is not automatically a pass or fail.

A technical interruption to recorded review should not automatically fail an attempt. Preserve evidence where possible, inform the learner and route under a fair policy. Define evidence integrity, continuation, reassessment and retention. FDE completion requires evidence of at least one actual application run/test reviewed by a human; do not mandate a live demo or imply that AI awards the certificate.

## 7. Providers, location and external processing

Before using an AI or audio provider, verify its identity, applicable terms and rights, processing location, data handling and suitability. India is the target for learner-data storage and AI processing. The in-principle US/EU hosting exception is limited to **fictional educational project processing**; it does not extend to learner records or recorded review conversations. Map actual data flows and review applicable privacy/security requirements before provider adoption. Local OpenCode installation does not prove model processing is local.

English lesson text is authoritative and prepared English audio is intended for first release, but audio production, licensing, provider terms, processing checks and listening review are separate prerequisites. No provider terms, rights or production approval are established here.

## 8. Incident response and continuity

Record and assess potential security or privacy incidents promptly, contain immediate risk where safe, and escalate to the accountable owner without waiting for full root cause. Define severity, ownership, evidence, communications, specialist assistance, recovery and post-incident review. Identify applicable notification duties and deadlines through qualified review; none are assumed here.

Where tutor or audio is unavailable, explain the affected capability and retain access to other available authorised content where technically possible, with a support route. Define and test degraded operation; do not promise universal availability.

The Founder chose a backup of the **previous system** without testing or performing a restore; untested recoverability remains unknown. That decision applies only to the previous system. The new production database's backup, recovery, testing, cutover and rollback requirements remain to be decided during operations authoring. No backup, restoration, database change or production action has been carried out or authorised here.

### Founder-directed pause and restart

A Founder-directed pause may cover a capability, a persona or all Academy personas; separately authorised named operators may pause, and restart requires Founder approval. Stop safely stoppable in-flight work, flag completed or unstoppable work, and recheck authority on recovery. Detailed operations, evidence and tests remain to be specified; no working control or appointed pause operator is implied.

## 9. Governance readiness and release evidence

Before production release, identify applicable obligations and map each to a control, owner, evidence and decision. Obtain appropriate qualified privacy, legal and security review where needed. Keep a practical checklist current; a checklist alone is neither proof of compliance nor an approval to deploy.

| Readiness area | Minimum evidence to define and obtain | Status now |
|---|---|---|
| Obligations and notices | Applicable obligations and reviewed notices mapped to controls and owners. | Not established; qualified review required. |
| Data lifecycle and requests | Purpose/necessity inventory, access, retention, deletion, user-request and provider data-flow rules. | Not established. |
| Authorisation and audit | Approved role/assignment and sensitive access controls, access review and auditable event evidence. | Detailed specification and verification pending; locked architecture exists. |
| AI and audio | Provider due diligence, disclosures, representative testing, issue response and audio rights/listening evidence. | Not established; no provider approval or audio production implied. |
| Assessment and fairness | Assigned human oversight, conflict handling, evidence protection, feedback and challenge arrangements. | Detailed operation and readiness evidence pending. |
| Incident and continuity | Approved incident process, notification review, support, new-system recovery and operational readiness evidence. | Not established; previous-system backup recoverability unverified. |
| Release | Synthetic-user UAT and all applicable product, security, privacy, assessment and operations gates; Founder release decision and separate action authorisation. | Not ready; gate criteria and evidence remain to be defined and accepted. |

Synthetic UAT may precede broad availability after all gates pass; it does not prove actual learner outcomes or production readiness on its own. Approval of this document establishes its direction, but does not imply completed legal review, testing, implementation, release or deployment.

## 10. Open authoring and next steps

Complete the onboarding data-purpose analysis after broader requirements authoring. Develop detailed privacy and retention rules, rights handling, controls and evidence, AI/provider evaluations, threat and incident procedures, accessibility criteria, role/assignment specifications and assessment operating procedures. Seek qualified review where appropriate. Specify and verify implementation of the approved seat-credit and AG FQP directions; define owners, exception authority and ongoing review frequency. Resolve recovery and cutover requirements for the new production database. Prices and commercial terms remain outside this governance decision.

Maintain decisions and risks in [[academy-pmo-master-index-v0.1|the PMO master index]], and develop architecture, specifications, data contracts and operations under separate authoring work. The manual Excel workbook is not automatically synchronised with the Markdown PMO.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Consolidated Founder governance directions and open requirements into a draft for review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the governance requirements; locked without resolving open reviews or amending other locked authorities. |
| v0.2 | 2026-11-23 | Incorporated Founder-approved persona trace privacy, human oversight and pause/restart reconciliation; previous v0.1 preserved. |
| v0.3 | 2026-11-23 | Incorporated Founder-approved historical-status corrections for existing seat-credit and AG FQP decisions; substantive rules and open implementation preserved. |
