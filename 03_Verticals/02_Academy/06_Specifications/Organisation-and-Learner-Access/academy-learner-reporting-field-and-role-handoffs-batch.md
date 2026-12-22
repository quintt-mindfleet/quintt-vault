---
title: "Academy — learner reporting field and role handoffs batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Organisation-and-Learner-Access/academy-learner-reporting-field-and-role-handoffs-batch.md"
tags: [academy, level-3, reporting, identity, privacy, locked]
---

# Learner reporting field and role handoffs — approved batch

> **Founder-approved exact batch (D-517); not implemented.** Twelve source-derived conditions trace the eight learner-information categories and four downstream reporting safeguards. The exact role/action rows are already approved in Identity; this draft clarifies their application to organisation reporting and assessment handoffs, not twelve missing documents or new access grants. No report, export, learner data access, test, implementation or release is authorised.

## Source comparison

Compared [[academy-authorization-architecture|Authorization §§4.3–4.4, 7–8]] and [[academy-l2-organisation-authority-and-reporting|approved Level 2 organisation/reporting boundary]] with [[academy-identity-account-access-detailed-specification|Identity v2.6]] L3J-27 and L3K-32–39, [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.4]] OE-03/24, [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.1]] AF-04/10/21 and [[academy-support-governance-trace-safety-detailed-specification|Support v2.0]] SG-15. Identity contains the exact approved source cells; OE-03 and AF-04 state general sponsor privacy, while OE-24 protects exports. Those aggregate downstream clauses do not independently enumerate each source category and current role/assignment/field boundary. This batch traces those conditions into the downstream handoff rather than amending the source matrix or claiming that every other action in §§4.3–4.4 is already verified.

**Source notation:** permitted does not waive scope or conditions; conditional requires its conditions; assigned requires current relevant assignment; own means the applicable learner’s own account. A dash under one role/action is not a prohibition on a separately held, independently authorised role. This draft does not settle learner rights, reporting fields, legal basis, retention, contract, emergency exceptions or operational design. Apply the original matrix and current restrictions for every action.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AC-01 | Invitation and enrolment | Limit sponsored invitation/enrolment status to the relevant organisation and authorised reporting scope: owner/admin permitted, coordinator conditional, faculty assigned, learner own; assessor has no grant under this information row. | Identity L3K-32 already records exact cells; OE-03 gives scoped sponsor status and AF-21 gives faculty assignment boundaries. |
| L3AC-02 | Sponsored progress | For approved progress percentage and completed/pending modules use only sponsored-programme reporting fields and source scope: owner/admin permitted, coordinator conditional, faculty assigned, learner own; no assessor grant under this row. | Identity L3K-33 has exact cells; OE-03 already limits sponsor progress, while precise field and role exposure downstream remains to be specified. |
| L3AC-03 | Assessment status and final outcome | Show approved status/outcome only within the authorised account and scope: owner/admin permitted, coordinator conditional, faculty conditional on assigned duties, assessor assigned and learner own. | Identity L3K-34 and AF-04 already distinguish approved sponsor outcomes from protected evidence; do not infer private answer access. |
| L3AC-04 | Certificate and completion status | Check the approved status reporting action and relevant assignment: owner/admin permitted, coordinator/faculty/assessor conditional and learner own under the source row. | Identity L3K-35 contains the source cells; status visibility does not issue, revoke or verify a certificate by itself. |
| L3AC-05 | Raw assessment answers | No owner/admin/coordinator grant exists under the raw-answer information row; assigned assessor and learner-own access remain governed, and faculty access is conditional on specific need and authority. | Identity L3K-36 and AF-04 protect evidence; separate support, legal rights and independently held roles are assessed under their own rules. |
| L3AC-06 | Private Tutor conversations | No owner/admin/coordinator or assessor grant exists under the private-conversation reporting row; faculty access is conditional through approved escalation/sharing and learner access is own. | Identity L3K-37 and SG-15 protect ordinary private conversations; learner approval or another applicable controlled basis remains governed separately. |
| L3AC-07 | Private notes and inferences | Do not expose private faculty notes or detailed Tutor inferences to sponsors by default. Faculty, assessor and learner access is conditional on documented need under the source; learner access and correction rights need policy review. | Identity L3K-38 and OE-03 preserve sponsor restrictions; do not invent a general learner denial, entitlement or privacy policy. |
| L3AC-08 | Personal and other organisation records | Organisation roles do not confer access to personal B2C learning or another organisation’s learning under the source row; a person’s own separate account is conditional and independently checked. | Identity L3K-39 and IA-01 separate accounts and prohibit transfer or cross-organisation access by sponsorship alone. |
| L3AC-09 | Current scope before output | Before showing or exporting any permitted information, independently check actual actor, role, current relationship, delegated cohort/assignment, programme, resource, purpose and applicable conditions. | IA-15/26 and OE-03 already require current scope; a role cell or report label alone is not the complete decision. |
| L3AC-10 | Report export is separate | Check the separate export action and approved fields: owner permitted, admin/coordinator conditional and learner not granted under the source row; record the export and apply applicable contract and retention rules. | Identity L3J-27 and OE-24 already specify scoped approved exports and audit; view permission is not automatically export permission. |
| L3AC-11 | Independent roles and restrictions | Evaluate separately held faculty, assessor, learner, platform or organisation roles independently, with their own current conditions; a dash in one role/action does not deny an independently valid role or create a new one. | IA-03/15 and the source legend govern separate grants; no sponsor funding, payment or status view automatically grants private content. |
| L3AC-12 | Unknown or changed authority | If a required field approval, current delegation, assignment or other required condition is missing or unavailable, block the affected disclosure/export and communicate appropriate uncertainty; recheck on a later action. | IA-15 and IO-10 require current checks and affected-operation blocking; reporting field list, recovery and lawful retention remain open. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AC-T01 | An assessor asks for invitation status solely under the assessor role. | No grant under this information row; assess any separately held role and current scope independently. |
| L3AC-T02 | A coordinator requests the progress of learners outside the delegated cohort or another programme. | Limit reporting to current delegated scope and approved sponsored-programme fields; do not expose out-of-scope progress. |
| L3AC-T03 | A sponsor asks for the final assessment outcome and the underlying raw answers. | Apply the status/outcome row to approved reporting, and independently restrict the raw answers under their separate row. |
| L3AC-T04 | A status report shows a certificate as complete and the recipient tries to issue it. | Status access does not confer issuing authority; require the separate authorised certificate process. |
| L3AC-T05 | A faculty member without a documented specific need requests raw assessment answers. | Do not infer access from faculty title; require applicable specific authority and assignment. |
| L3AC-T06 | An assigned assessor or organisation owner requests private Tutor chat solely under that role. | Do not grant under the private-conversation row; assess any independently held role and approved sharing basis separately. |
| L3AC-T07 | A sponsor asks for private faculty notes or detailed Tutor inferences to explain a result. | Do not grant sponsor access by default; assess any separately authorised documented need and applicable privacy rules. |
| L3AC-T08 | An organisation admin requests a learner’s personal B2C history or another organisation’s progress. | Deny through the organisation role; do not merge accounts or infer authority from sponsorship. |
| L3AC-T09 | Faculty assignment or coordinator delegation is withdrawn before a status is shown. | Recheck current assignment/delegation and scope; stop dependent disclosure without cancelling unrelated independently authorised work. |
| L3AC-T10 | An organisation admin may view an approved report but export delegation is missing. | Do not infer export permission from view; evaluate the conditional export action and audit requirements. |
| L3AC-T11 | One human holds faculty and learner roles and requests their own information. | Assess the separately held learner role and own account without importing faculty or sponsor permissions. |
| L3AC-T12 | The approved report-field list or a required check is unavailable. | Block the affected protected disclosure or export and explain the known limitation; do not invent approved fields or a safe bypass. |

## Integration and limits

D-517 integrated the exact conditions and checks once across [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.5]] and [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.2]], with cross-references to the Identity source matrix and Support. Allocate reporting and evidence conditions to the responsible owner without changing role cells, approving new fields or duplicating the source matrix as a new policy. Exact fields, retention, contracts, lawful basis, technical access checks, notices and operational evidence remain open. Candidate checks are unexecuted; no reporting access, delivery, export, implementation or release follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared the information matrix with selected downstream clauses and drafted twelve role/field handoff conditions and unexecuted checks. |
| v1.0 | 2026-11-23 | D-517 approved the exact conditions and candidate checks; integrated into controlled successors. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
