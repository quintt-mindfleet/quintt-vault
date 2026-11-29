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
| 08 | §4.1: Suspend a platform administrator | SYS-01 CMP-03; SYS-09 CMP-20; SYS-04 CMP-06/07/08 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 09 | §4.1: Activate emergency access | SYS-01 CMP-03; SYS-09 CMP-20 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 10 | §4.1: Access learner-private content | SYS-01 CMP-03; SYS-09 CMP-20; SYS-08 CMP-18; SYS-06 CMP-13; SYS-05 CMP-09/10/26 | [[academy-component-spec-policy-enforcement-v1.0|Grouped component spec]] |
| 11 | §4.2: Search user or organisation and view account status | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 12 | §4.2: Assist with account access | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 13 | §4.2: View private tutor conversation | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20; SYS-06 CMP-13 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 14 | §4.2: Correct learner progress | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20; SYS-05 CMP-09/10/26 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 15 | §4.2: Grant temporary support exception | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20; SYS-06 CMP-13 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
| 16 | §4.2: View support-access history | SYS-01 CMP-03; SYS-08 CMP-18; SYS-09 CMP-20; SYS-06 CMP-13 | [[academy-component-spec-support-safety-v1.0|Grouped component spec]] |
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
