---
title: "Academy — Level 2 authorisation action reconciliation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-level2-navigation-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/academy-level2-authorisation-action-audit-v0.1.md"
tags: [academy, architecture, authorisation, level-2, reconciliation, draft]
---

# Level 2 — Authorisation action reconciliation

This is a **draft mapping of all 59 action/information rows** in sections 4.1–4.6 of [[academy-authorization-architecture-v1.2|the approved Authorisation Architecture]]. The source matrices and later applicable decisions remain authoritative for role-by-role grants, conditions and denials; a mapping does not grant authority. Relevant responsibilities are identified against [[academy-system-and-component-architecture-v1.1|the approved integrated Level 2 register, §6]]; component specifications linked below are existing Level 3 evidence, not Level 2 authority.

**Status of each row: boundary identified, action completeness not established.** The integrated map defines coarse responsibilities, not all 59 individual operations. Candidate cross-boundaries below identify areas to check, not proof that every action or exception is fully specified or belongs solely to one system. Use the exact source matrix for conditions. Review corresponding current detailed requirements and the receiving boundary before declaring any row covered. No execution, tests, approval of this trace, or new role is implied.

| # | Source matrix / action or information | Relevant Level 2 boundaries to validate | Existing supporting specification |
|---|---|---|---|
| 01 | §4.1: Appoint or revoke Super Admin | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 02 | §4.1: Appoint or revoke Operations Admin | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 03 | §4.1: Appoint or revoke Auditor | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 04 | §4.1: Change platform authorization policy | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 05 | §4.1: View platform operational reporting | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 06 | §4.1: View audit records | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 07 | §4.1: Modify or delete audit history | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 08 | §4.1: Suspend a platform administrator | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 09 | §4.1: Activate emergency access | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 10 | §4.1: Access learner-private content | SYS-01 CMP-03; SYS-09 CMP-20; SYS-08 CMP-18; SYS-06 CMP-13; SYS-05 CMP-09/10/26 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 11 | §4.2: Search user or organisation and view account status | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 12 | §4.2: Assist with account access | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 13 | §4.2: View private tutor conversation | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20; SYS-06 CMP-13 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 14 | §4.2: Correct learner progress | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20; SYS-05 CMP-09/10/26 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 15 | §4.2: Grant temporary support exception | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 16 | §4.2: View support-access history | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 17 | §4.2: Manage platform programme entitlements | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20; SYS-04 CMP-06/07/08 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 18 | §4.3: View organisation profile | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 19 | §4.3: Update organisation profile | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 20 | §4.3: Transfer organisation ownership | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 21 | §4.3: Appoint or remove Organisation Admin | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 22 | §4.3: Appoint or remove Coordinator | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 23 | §4.3: Invite sponsored learners | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 24 | §4.3: Create/manage cohorts and assign learners | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 25 | §4.3: Remove a learner from a programme | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 26 | §4.3: View approved organisation reports | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 27 | §4.3: Export approved reports | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 28 | §4.3: Approve organisation secondary-email policy | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 29 | §4.3: Close organisation account | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 30 | §4.3: Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/16/17 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 31 | §4.3: Access any B2C account or other organisation's learners | SYS-03 CMP-04/05; SYS-01 CMP-03 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 32 | §4.4: Invitation and enrolment status | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 33 | §4.4: Progress percentage, completed and pending modules | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17; SYS-05 CMP-09/10/26 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 34 | §4.4: Assessment status and final outcome | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17; SYS-07 CMP-15/16/17 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 35 | §4.4: Certificate and completion status | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17; SYS-07 CMP-15/16/17 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 36 | §4.4: Raw assessment answers | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17; SYS-07 CMP-15/16/17 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 37 | §4.4: Private tutor conversations | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17; SYS-08 CMP-18; SYS-06 CMP-13 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 38 | §4.4: Private faculty assessment notes or detailed tutor inferences | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17; SYS-08 CMP-18; SYS-06 CMP-13; SYS-07 CMP-15/16/17 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 39 | §4.4: Personal B2C or another organisation's learning | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17; SYS-05 CMP-09/10/26 | [[academy-component-spec-accounts-organisations-v1.0|Grouped component spec]] |
| 40 | §4.5: Access learning as a learner | SYS-07 CMP-15/16/17; SYS-01 CMP-03; SYS-05 CMP-09/10/26 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 41 | §4.5: View teaching content and cohort roster | SYS-07 CMP-15/16/17; SYS-01 CMP-03; SYS-05 CMP-09/10/26 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 42 | §4.5: Respond to learner escalation | SYS-07 CMP-15/16/17; SYS-01 CMP-03 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 43 | §4.5: Submit a learner assessment | SYS-07 CMP-15/16/17; SYS-01 CMP-03 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 44 | §4.5: View a submission and assess Applied Project / Professional Review | SYS-07 CMP-15/16/17; SYS-01 CMP-03 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 45 | §4.5: Record an assessment outcome | SYS-07 CMP-15/16/17; SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 46 | §4.5: Assess own submission | SYS-07 CMP-15/16/17; SYS-01 CMP-03 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 47 | §4.5: Correct an assessment outcome | SYS-07 CMP-15/16/17; SYS-01 CMP-03 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 48 | §4.5: Issue or revoke a certificate | SYS-07 CMP-15/16/17; SYS-01 CMP-03 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 49 | §4.5: View/retain an earned completion certificate | SYS-07 CMP-15/16/17; SYS-01 CMP-03 | [[academy-component-spec-assessment-qualification-v1.0|Grouped component spec]] |
| 50 | §4.6: Access preview | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22; SYS-05 CMP-09/10/26 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 51 | §4.6: Start B2C purchase | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 52 | §4.6: Activate paid access | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 53 | §4.6: Allocate available learner seat and programme entitlements | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 54 | §4.6: Accept sponsored invitation | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 55 | §4.6: Grant complimentary access | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 56 | §4.6: Grant administrative override | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 57 | §4.6: Suspend or revoke programme access | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 58 | §4.6: Restore suspended access | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |
| 59 | §4.6: View own entitlement status | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22 | [[academy-component-spec-enrolment-eligibility-v1.0|Grouped component spec]] |

## Action-by-action supporting evidence review

This cross-check adds individually selected approved requirement clauses to all 59 source-matrix actions. A related clause may cover only part of the action; the source architecture's full role-cell conditions remain authoritative. “Related evidence” is not a claim of complete equality, a missing document, or a passed policy test. Where the note identifies an unresolved actor, condition or operation, it remains an open Level 2 reconciliation point.

| # / source action | Related approved requirement clauses | Specific finding or remaining check |
|---|---|---|
| 01 / §4.1: Appoint or revoke Super Admin | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]] | Role appointment granularity not shown by the cited general privilege rule. |
| 02 / §4.1: Appoint or revoke Operations Admin | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]] | Super Admin delegation for appointing operations staff remains governed by the original matrix. |
| 03 / §4.1: Appoint or revoke Auditor | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]] | Founder-only Auditor appointment remains governed by the original matrix. |
| 04 / §4.1: Change platform authorization policy | [[academy-identity-account-access-detailed-specification-v1.8|IA-24]] | High-risk policy changes require Founder approval and separately authorised execution. |
| 05 / §4.1: View platform operational reporting | [[academy-identity-account-access-detailed-specification-v1.8|IA-03]] | The original matrix retains exact operational report role distinctions. |
| 06 / §4.1: View audit records | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-09]] | Audit access is scoped; exact role distinctions remain in the source matrix. |
| 07 / §4.1: Modify or delete audit history | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-09]] | Personas cannot edit their events; the matrix also restricts ordinary human roles and lawful disposal. |
| 08 / §4.1: Suspend a platform administrator | [[academy-identity-account-access-detailed-specification-v1.8|IA-23]] | Founder or specifically authorised decision, with recorded reason; Super Admin cannot suspend Founder. |
| 09 / §4.1: Activate emergency access | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]] | Limited documented Founder emergency access; exact exceptional policy remains open. |
| 10 / §4.1: Access learner-private content | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]] | Sensitive support defaults to learner approval; separately controlled exceptions need detail. |
| 11 / §4.2: Search user or organisation and view account status | [[academy-identity-account-access-detailed-specification-v1.8|IA-03]] | Scope and minimum operational purpose apply; lookup action details remain in source matrix. |
| 12 / §4.2: Assist with account access | [[academy-identity-account-access-detailed-specification-v1.8|IA-08]] | Recovery is limited to eligible verified routes; no invented support override. |
| 13 / §4.2: View private tutor conversation | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]] | Specific learner approval or permitted exception; a ticket is not blanket access. |
| 14 / §4.2: Correct learner progress | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-20]] | Authorised correction requires evidence, reason and audit. |
| 15 / §4.2: Grant temporary support exception | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]], [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-18]] | Scoped sensitive-access exceptions need independently authorised process and lawful basis. |
| 16 / §4.2: View support-access history | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-09]] | Audit visibility remains purpose-restricted; audit records do not automatically disclose content. |
| 17 / §4.2: Manage platform programme entitlements | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-09]], [[academy-identity-account-access-detailed-specification-v1.8|IA-03]] | Entitlement actions must remain within delegated limits; source matrix determines grants. |
| 18 / §4.3: View organisation profile | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-03]] | Organisation views are scoped; exact per-role profile permissions remain in source matrix. |
| 19 / §4.3: Update organisation profile | [[academy-identity-account-access-detailed-specification-v1.8|IA-14]] | Role delegation is bounded; sensitive profile-change permissions remain in source matrix. |
| 20 / §4.3: Transfer organisation ownership | [[academy-identity-account-access-detailed-specification-v1.8|IA-14]] | Replacement when unavailable requires Quintuple verification and separate decision; transfer process still open. |
| 21 / §4.3: Appoint or remove Organisation Admin | [[academy-identity-account-access-detailed-specification-v1.8|IA-14]] | Owner appoints/removes admins; no default peer appointment. |
| 22 / §4.3: Appoint or remove Coordinator | [[academy-identity-account-access-detailed-specification-v1.8|IA-14]] | Owner delegates defined authority; admin-coordinator scope must follow the source matrix. |
| 23 / §4.3: Invite sponsored learners | [[academy-identity-account-access-detailed-specification-v1.8|IA-13]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-04]] | Current organisation verification, payment approval, seat and entitlement checks apply. |
| 24 / §4.3: Create/manage cohorts and assign learners | [[academy-identity-account-access-detailed-specification-v1.8|IA-03]] | Cohort authority is scoped; concrete management and assignment mapping remains to check. |
| 25 / §4.3: Remove a learner from a programme | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-13]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-14]] | Formal removal and programme-specific credit are separate from temporary suspension. |
| 26 / §4.3: View approved organisation reports | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-03]] | Sponsor reports are limited to authorised scope and approved fields. |
| 27 / §4.3: Export approved reports | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-24]] | Only approved fields and authorised scope may be exported; record the export. |
| 28 / §4.3: Approve organisation secondary-email policy | [[academy-identity-account-access-detailed-specification-v1.8|IA-09]] | Verified owner controls secondary-email policy and controlled delegation. |
| 29 / §4.3: Close organisation account | [[academy-identity-account-access-detailed-specification-v1.8|IA-18]] | Account closure/retention review is related; exact organisation closure policy and authority remain to check. |
| 30 / §4.3: Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-03]] | Quintuple controls faculty and assessors; organisation authority does not appoint them. |
| 31 / §4.3: Access any B2C account or other organisation's learners | [[academy-identity-account-access-detailed-specification-v1.8|IA-01]] | Direct and sponsored accounts and cross-organisation histories are separate. |
| 32 / §4.4: Invitation and enrolment status | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-03]] | Invitation/enrolment reporting remains scoped; individual matrix roles govern. |
| 33 / §4.4: Progress percentage, completed and pending modules | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-03]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-20]] | Sponsor progress reporting and authorised correction remain distinct. |
| 34 / §4.4: Assessment status and final outcome | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-04]] | Sponsor sees approved status/outcomes, not raw evidence by default. |
| 35 / §4.4: Certificate and completion status | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-17]] | Independent certificate access and permitted sponsor reporting remain distinct. |
| 36 / §4.4: Raw assessment answers | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-04]] | Raw assessment evidence is limited to appropriately authorised scope. |
| 37 / §4.4: Private tutor conversations | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]] | Sensitive support access defaults to learner approval and controlled exceptions. |
| 38 / §4.4: Private faculty assessment notes or detailed tutor inferences | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-04]] | Private assessor guidance/evidence is protected; learner correction and access need review. |
| 39 / §4.4: Personal B2C or another organisation's learning | [[academy-identity-account-access-detailed-specification-v1.8|IA-01]] | Separate accounts are independently accessed; no organisational cross-account transfer. |
| 40 / §4.5: Access learning as a learner | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-09]] | Faculty or assessor status does not by itself grant learner entitlement. |
| 41 / §4.5: View teaching content and cohort roster | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-19]] | Work area access is limited to assignments; exact roster/content access remains source-governed. |
| 42 / §4.5: Respond to learner escalation | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-15]] | Explain and minimise shared escalation context; applicable learner approval remains necessary. |
| 43 / §4.5: Submit a learner assessment | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-01]] | Learner activity is distinct; a faculty/assessor needs separate learner entitlement. |
| 44 / §4.5: View a submission and assess Applied Project / Professional Review | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-03]], [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-19]] | Formal review requires an authorised individually assigned human assessor. |
| 45 / §4.5: Record an assessment outcome | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-03]] | Assigned human makes independent formal assessment decision. |
| 46 / §4.5: Assess own submission | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-23]] | Conflict disclosure and separate human review apply; source matrix prohibits self-assessment. |
| 47 / §4.5: Correct an assessment outcome | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-08]] | Challenge/correction is human-controlled; original decision/evidence must be preserved. |
| 48 / §4.5: Issue or revoke a certificate | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-13]] | Specific issuing and revocation authorities and procedures remain open. |
| 49 / §4.5: View/retain an earned completion certificate | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-17]], [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-15]] | Earned B2B certificate remains independently retainable under applicable rules. |
| 50 / §4.6: Access preview | [[academy-identity-account-access-detailed-specification-v1.8|IA-02]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-09]] | Verified-email free preview is separate from later paid access and Tutor entitlement. |
| 51 / §4.6: Start B2C purchase | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-08]] | Purchase does not itself establish access, completion or qualification. |
| 52 / §4.6: Activate paid access | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-09]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-10]] | Entitlement checks and per-programme validity apply; exact activation semantics remain open. |
| 53 / §4.6: Allocate available learner seat and programme entitlements | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-14]] | One learner seat may carry more than one programme entitlement. |
| 54 / §4.6: Accept sponsored invitation | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-07]] | Separate B2B account and email; no automatic history merge. |
| 55 / §4.6: Grant complimentary access | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-18]] | Nomination-related complimentary route is supported; all platform-grant powers must still be checked against the matrix. |
| 56 / §4.6: Grant administrative override | [[academy-identity-account-access-detailed-specification-v1.8|IA-17]], [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-18]] | Exceptional access is scoped and recorded; legal and approval grounds remain open. |
| 57 / §4.6: Suspend or revoke programme access | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-16]] | Suspension differs from formal removal; scoped authority and rights remain in source. |
| 58 / §4.6: Restore suspended access | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-16]] | Restoration needs authorised process and does not automatically extend validity. |
| 59 / §4.6: View own entitlement status | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-09]] | Current programme entitlement is an input; exact display authority stays in the source matrix. |

## Section findings and outstanding checks

| Source section | Identified boundary / existing evidence | Work still needed |
|---|---|---|
| §4.1 | SYS-01 CMP-03; SYS-09 CMP-20; [[academy-component-spec-policy-enforcement-v1.0|existing grouped specification]] | Privilege appointment/change and emergency access are not separately enumerated in the integrated Level 2 register; establish detailed ownership without inferring a new component. |
| §4.2 | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20; [[academy-component-spec-support-safety-v1.0|existing grouped specification]] | Support-case access, correction and exception authority require action-specific validation against current policy and support sources. |
| §4.3 | SYS-03 CMP-04/05; SYS-01 CMP-03; [[academy-component-spec-accounts-organisations-v1.0|existing grouped specification]] | Organisation role, ownership, cohort and reporting operations need individual coverage; faculty control remains Quintuple-owned. |
| §4.4 | SYS-03 CMP-04/05; SYS-01 CMP-03; SYS-07 CMP-15/17; [[academy-component-spec-accounts-organisations-v1.0|existing grouped specification]] | Reporting and restricted learner evidence require recipient/action checks; a system reference does not grant access. |
| §4.5 | SYS-07 CMP-15/16/17; SYS-01 CMP-03; [[academy-component-spec-assessment-qualification-v1.0|existing grouped specification]] | Assigned human, conflict, certificate authority and controlled corrections need action-level responsibility verification. |
| §4.6 | SYS-04 CMP-06/07/08; SYS-01 CMP-03; SYS-03 CMP-05; SYS-10 CMP-22; [[academy-component-spec-enrolment-eligibility-v1.0|existing grouped specification]] | Entitlement, seat and payment responsibility exists; exact operations and exception ownership remain to be verified. |

## Specific issues to resolve, not new-file mandates

1. **Privileged lifecycle and emergency access:** the integrated map assigns independent authorisation and trace but does not itself spell out who owns every platform-administrator appointment, suspension, emergency-access execution or approval. Check current detailed IA and governance specifications before deciding whether an architecture amendment is necessary.
2. **Tenant and reporting boundary:** B2C and each B2B account are separate, but exact consumer-tenant representation, complete source/action/recipient mapping and independently enforced reporting/export paths are still open.
3. **Sensitive support:** default learner approval and separately controlled exceptions must be applied without turning a support request or administrator title into access. Legal basis, approved grounds and exact workflow remain open.
4. **Assigned assessment and certificate handling:** human decision, conflict controls, challenge and independent certificate retention need explicit end-to-end ownership; exact issuing/revocation authority and procedures remain open.
5. **Entitlement, invitation and programme credit:** purchase, verification, seat, assignment, entitlement, suspension/removal and credit are distinct; exact expiry, precision and financial terms are not settled here.
6. **Actual denial and safeguards:** independent per-actor authorisation and required trace, Nex/Founder routing and pause/restart remain independently governed. Review later approved decisions rather than relying on an older generic permission matrix alone.

This is an action-name-to-boundary inventory, not a completed role-cell-by-role-cell comparison, proof of an absent file, a complete tenant design, or a passed cross-organisation test. Requirements beyond §4.1–4.6 (including §2 email lifecycle and §5 seat rules) still require fine-grained reconciliation, as do the other eight foundational files. [[academy-foundation-l2-l4-trace-authorization-v0.1|Earlier grouped source trace]] and [[academy-level2-completion-inventory-v0.1|Level 2 file inventory]] remain linked. Programme and Tutor scripts are locked inputs.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Inventoried 59 permission-matrix actions against logical boundaries; no complete semantic reconciliation or operational control claimed. |
| v0.1 | 2026-11-23 | Added action-specific approved-requirement evidence for 59 matrix entries; open role and condition comparisons remain explicit. |
| v0.1 | 2026-11-23 | Corrected three keyword-derived candidate cross-boundaries: admin suspension and support exceptions/history do not imply entitlement or Tutor responsibility. |
