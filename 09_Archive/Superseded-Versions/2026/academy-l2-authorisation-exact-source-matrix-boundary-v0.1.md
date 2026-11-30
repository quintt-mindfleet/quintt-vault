---
title: "Academy — Authorisation exact source-matrix action boundary"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-scoped-authorisation-boundaries-v1.0]]", "[[academy-l2-platform-administration-and-sensitive-access-v1.0]]", "[[academy-l2-organisation-authority-and-reporting-v1.0]]", "[[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-01_Identity-and-Access/academy-l2-authorisation-exact-source-matrix-boundary-v0.1.md"
tags: [academy, architecture, level-2, authorisation, draft]
---

# Authorisation exact source-matrix action boundary

> **Draft for Founder review, not an approved grant, implemented control or release.** This supplement explicitly presents the approved source cells alongside their logical enforcement boundaries. It does not amend, supersede or expand the locked matrix; if the snapshot and current applicable source diverge, block the affected decision and resolve the difference through controlled review, not silent precedence inversion.

## Decision path and interpretation

[[academy-authorization-architecture-v1.2|Authorisation]] §§3–4 defines these 59 actions and 272 role cells. [[academy-l2-scoped-authorisation-boundaries-v1.0|Scoped enforcement]] establishes actual actor, separately held grant, account, purpose, action, resource, vertical/organisation, assignment and current validity; apply the exact source row and each condition at each protected data, tool or action boundary. The following is a reviewable **source snapshot**, not a new policy definition, exhaustive action inventory, executable policy or tested implementation. ✓ means allowed within role scope; C means conditional as stated; A means approval, not execution; Assigned means explicitly assigned work; Own means own account or work; — means that role has no default grant. A dash does not prohibit an independently evaluated separate grant held by the same person. Do not convert C or A to unconditional execution; approval does not bypass consent, privacy, lawful basis, separation of duties, entitlement or audit.

Platform rows are logically handled by [[academy-l2-platform-administration-and-sensitive-access-v1.0|platform administration]]; organisation and information rows by [[academy-l2-organisation-authority-and-reporting-v1.0|organisation authority and reporting]]; teaching, assessment and entitlement rows by [[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0|teaching and entitlement action boundary]], together with their named related approved lifecycle boundaries. CMP-03 makes the scoped decision; actual data/action owners independently enforce it, and CMP-20 supports protected accountability. Unavailable required permission or trace blocks affected work absent an independently approved safe alternative. Do not treat the component owner or diagram as a privilege. Refer to [[academy-level2-authorisation-downstream-action-check-v0.1|row-by-row downstream check]] for what cited specifications do and do not restate.

## Exact source rows

| No. / action | Role cells (source notation) | Source condition or boundary |
|---|---|---|
| 01 / §4.1: Appoint or revoke Super Admin | F=✓; SA=—; OP=—; AU=— | Strong authentication, reason and audit. |
| 02 / §4.1: Appoint or revoke Operations Admin | F=✓; SA=✓; OP=—; AU=— | Super Admin operates within approved delegation; audited. |
| 03 / §4.1: Appoint or revoke Auditor | F=✓; SA=—; OP=—; AU=— | Founder appointment supports independence. |
| 04 / §4.1: Change platform authorization policy | F=A; SA=C; OP=—; AU=— | High-risk changes require Founder approval; execution must be separately authorised. |
| 05 / §4.1: View platform operational reporting | F=C; SA=✓; OP=C; AU=✓ | Operations is duty-limited; Auditor is read-only and limited to approved surfaces. |
| 06 / §4.1: View audit records | F=C; SA=C; OP=—; AU=✓ | Access limited to purpose; audit access itself is recorded. |
| 07 / §4.1: Modify or delete audit history | F=—; SA=—; OP=—; AU=— | No ordinary role may alter audit history. Retention and lawful handling remain to be defined. |
| 08 / §4.1: Suspend a platform administrator | F=✓; SA=C; OP=—; AU=— | Founder or specifically authorised authority decides with recorded reason and review; Super Admin cannot suspend Founder. Delegation and safeguards remain to be defined. |
| 09 / §4.1: Activate emergency access | F=C; SA=—; OP=—; AU=— | Founder only by default; time-limited, reason recorded and reviewed. |
| 10 / §4.1: Access learner-private content | F=C; SA=C; OP=C; AU=— | No blanket access; controlled, case-specific process in §8. |
| 11 / §4.2: Search user or organisation and view account status | F=C; SA=✓; OP=C; AU=C | Minimum information needed for operational or audit purpose. |
| 12 / §4.2: Assist with account access | F=C; SA=✓; OP=C; AU=— | Verified support process; no credential disclosure. |
| 13 / §4.2: View private tutor conversation | F=C; SA=C; OP=C; AU=— | Case-specific need and controlled approval/basis; not a standing permission. |
| 14 / §4.2: Correct learner progress | F=—; SA=C; OP=C; AU=— | Evidence, reason and audit required; not a routine privilege. |
| 15 / §4.2: Grant temporary support exception | F=C; SA=C; OP=—; AU=— | Scoped, time-bound, justified and audited. |
| 16 / §4.2: View support-access history | F=C; SA=C; OP=—; AU=✓ | Approved evidence only; event visibility does not imply content access. |
| 17 / §4.2: Manage platform programme entitlements | F=C; SA=✓; OP=C; AU=— | Operations only within delegated limits; see §4.6. |
| 18 / §4.3: View organisation profile | OO=✓; OA=✓; OC=C; L=— | Coordinator requires relevant delegation. |
| 19 / §4.3: Update organisation profile | OO=✓; OA=✓; OC=—; L=— | Sensitive legal and billing changes may require separate authority. |
| 20 / §4.3: Transfer organisation ownership | OO=✓; OA=—; OC=—; L=— | Verification, recipient acceptance and audit. Owner can delegate access without transferring ownership; if truly unavailable, Quintuple verifies before a replacement decision. Recovery procedure remains open. |
| 21 / §4.3: Appoint or remove Organisation Admin | OO=✓; OA=—; OC=—; L=— | Owner only initially; no self-escalation. |
| 22 / §4.3: Appoint or remove Coordinator | OO=✓; OA=✓; OC=—; L=— | Delegated capabilities must be bounded. |
| 23 / §4.3: Invite sponsored learners | OO=✓; OA=✓; OC=C; L=— | Verified organisation and applicable payment approval; coordinator requires specific delegation. Invitation reserves an available learner seat with selected entitlements. |
| 24 / §4.3: Create/manage cohorts and assign learners | OO=✓; OA=✓; OC=C; L=— | Coordinator restricted to delegated scope. |
| 25 / §4.3: Remove a learner from a programme | OO=✓; OA=✓; OC=—; L=— | Credit is determined under §5; access ends under programme terms. |
| 26 / §4.3: View approved organisation reports | OO=✓; OA=✓; OC=C; L=— | Coordinator is limited to delegated reporting and scope. |
| 27 / §4.3: Export approved reports | OO=✓; OA=C; OC=C; L=— | Authorised approved fields and scope only; record the export. Delegation, retention and contract rules apply. |
| 28 / §4.3: Approve organisation secondary-email policy | OO=✓; OA=—; OC=—; L=— | Verified owner; any later delegation is controlled. Individual additions need authorised organisation approval. |
| 29 / §4.3: Close organisation account | OO=C; OA=—; OC=—; L=— | Subject to contract, retention and learner-access rules. |
| 30 / §4.3: Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | OO=—; OA=—; OC=—; L=— | Quintuple retains programme and assessment control. |
| 31 / §4.3: Access any B2C account or other organisation's learners | OO=—; OA=—; OC=—; L=— | Prohibited through organisation authority. |
| 32 / §4.4: Invitation and enrolment status | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Coordinator and faculty are scope-limited. |
| 33 / §4.4: Progress percentage, completed and pending modules | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Sponsored programme only; approved reporting fields. |
| 34 / §4.4: Assessment status and final outcome | OO=✓; OA=✓; OC=C; FA=C; AS=Assigned; L=Own | Faculty access only as required by assigned duties. |
| 35 / §4.4: Certificate and completion status | OO=✓; OA=✓; OC=C; FA=C; AS=C; L=Own | Subject to approved reporting and relevant assignment. |
| 36 / §4.4: Raw assessment answers | OO=—; OA=—; OC=—; FA=C; AS=Assigned; L=Own | Faculty only if specifically required and authorised. |
| 37 / §4.4: Private tutor conversations | OO=—; OA=—; OC=—; FA=C; AS=—; L=Own | Faculty access only under approved escalation/sharing process. |
| 38 / §4.4: Private faculty assessment notes or detailed tutor inferences | OO=—; OA=—; OC=—; FA=C; AS=C; L=C | No sponsor access by default; access for a documented need only. Learner access and correction rights require policy review. |
| 39 / §4.4: Personal B2C or another organisation's learning | OO=—; OA=—; OC=—; FA=—; AS=—; L=C | A person may access their own separate account; no transfer or organisational access. |
| 40 / §4.5: Access learning as a learner | FA=C; AS=C; L=Own | Faculty and assessors need separate learner access and entitlement. |
| 41 / §4.5: View teaching content and cohort roster | FA=Assigned; AS=—; L=— | Minimum necessary for assigned teaching. |
| 42 / §4.5: Respond to learner escalation | FA=Assigned; AS=—; L=Own | Only the approved escalation context. |
| 43 / §4.5: Submit a learner assessment | FA=C; AS=C; L=Own | A faculty member or assessor must have a separate learner grant. |
| 44 / §4.5: View a submission and assess Applied Project / Professional Review | FA=C; AS=Assigned; L=Own | Faculty requires a separate approved assessor grant and assignment. |
| 45 / §4.5: Record an assessment outcome | FA=C; AS=Assigned; L=— | Assigned work and approved rubric only. |
| 46 / §4.5: Assess own submission | FA=—; AS=—; L=— | Prohibited even when multiple roles are held. |
| 47 / §4.5: Correct an assessment outcome | FA=—; AS=C; L=— | Controlled correction or appeal; retain original evidence. Procedure remains open. |
| 48 / §4.5: Issue or revoke a certificate | FA=—; AS=—; L=— | Quintuple-authorised process issues after human assessment and all programme requirements; correction or revocation requires controlled human review, recorded reason and appropriate notice. Specific issuing authority and procedures remain open. |
| 49 / §4.5: View/retain an earned completion certificate | FA=C; AS=C; L=Own | Entitled learner or separately authorised role; B2B learner may retain it after removal. |
| 50 / §4.6: Access preview | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Subject to published preview policy. |
| 51 / §4.6: Start B2C purchase | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Individual programme purchase, currently intended through Razorpay. |
| 52 / §4.6: Activate paid access | F=—; SA=C; OP=C; OO=—; OA=—; OC=—; L=— | Verified payment event or controlled reconciliation; never a client assertion alone. |
| 53 / §4.6: Allocate available learner seat and programme entitlements | F=—; SA=C; OP=C; OO=✓; OA=✓; OC=C; L=— | Within organisation and delegated scope, with valid programme entitlements or credits; platform staff only by controlled authority. |
| 54 / §4.6: Accept sponsored invitation | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Separate B2B account and email; no transfer of B2C history. |
| 55 / §4.6: Grant complimentary access | F=C; SA=✓; OP=C; OO=—; OA=—; OC=—; L=— | Delegated policy limits, reason and validity. |
| 56 / §4.6: Grant administrative override | F=C; SA=C; OP=—; OO=—; OA=—; OC=—; L=— | Scoped, justified, time-bound and audited. |
| 57 / §4.6: Suspend or revoke programme access | F=C; SA=✓; OP=C; OO=C; OA=C; OC=—; L=— | Platform authority and organisation seat withdrawal are distinct processes; suspension is not removal or a credit event. |
| 58 / §4.6: Restore suspended access | F=C; SA=C; OP=C; OO=C; OA=C; OC=—; L=— | Authorised organisation owner/admin or Quintuple through controlled support, within scope and with recorded action. |
| 59 / §4.6: View own entitlement status | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Programme and access status. |

## Change, validation and remaining decisions

Source changes require controlled comparison of each affected action and condition, authorised approval and versioning of all affected references. Disagreement between source, snapshot and downstream design must be resolved before using the affected rule. Emergency grounds, privacy/legal basis, delegated limits, certificate issuer, retention, detailed policy expressions and operating procedures remain open where their authorities leave them open. Representative allow, deny, condition-not-met, expiry/revocation, cross-organisation, separate-role, approval-versus-execution, audit-failure and self-assessment cases are **proposed only**, not executed. This document selects no software, database, deployment or release.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed explicit source-cell action boundary; no policy grant or operational authority created. |
