---
title: "Academy — Level 3 authorization action consumer index"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-authorization-action-consumer-index-v0.1.md"
tags: [academy, level-3, authorization, trace, draft]
---

# Authorization action → current handoff reference index

A source-to-handoff comparison and reference index, not a grant or a security audit. Exact action, cells and conditions are copied from the 59 approved matrix rows in [[academy-identity-account-access-detailed-specification-v2.7|Identity v2.7]] (L3H–M); earlier comparison mechanically matched these to Level 2. The last column locates current detailed-specification L3 handoff rows that explicitly cite each action ID, searching the nine current functional specifications. The source cells and condition were compared with the named handoff text: the cited 57 have consistent relevant role/action conditions when the referenced governing Identity row is applied; some handoffs intentionally do not repeat every cell. It does not search every system or contract file and a citation by itself does not prove equivalence or actual enforcement. “No direct reference” is a trace gap, not proof that no requirement exists. For rows that do not repeat every cell, apply the governing Identity action rather than infer that omitted roles have a grant; the two unreferenced actions remain proposed for explicit handoff clarification. Current source role notation and separate role grants govern.

| Source action | Exact cells | Source condition | Current L3 handoff row(s) explicitly citing action |
|---|---|---|---|
| L3H-01 — Appoint or revoke Super Admin | F=✓; SA=—; OP=—; AU=— | Strong authentication, reason and audit. | [[academy-identity-account-access-detailed-specification-v2.7|L3AF-01]] |
| L3H-02 — Appoint or revoke Operations Admin | F=✓; SA=✓; OP=—; AU=— | Super Admin operates within approved delegation; audited. | [[academy-identity-account-access-detailed-specification-v2.7|L3AF-02]] |
| L3H-03 — Appoint or revoke Auditor | F=✓; SA=—; OP=—; AU=— | Founder appointment supports independence. | [[academy-identity-account-access-detailed-specification-v2.7|L3AF-03]] |
| L3H-04 — Change platform authorization policy | F=A; SA=C; OP=—; AU=— | High-risk changes require Founder approval; execution must be separately authorised. | [[academy-identity-account-access-detailed-specification-v2.7|L3AF-04]] |
| L3H-05 — View platform operational reporting | F=C; SA=✓; OP=C; AU=✓ | Operations is duty-limited; Auditor is read-only and limited to approved surfaces. | [[academy-identity-account-access-detailed-specification-v2.7|L3AF-05]] |
| L3H-06 — View audit records | F=C; SA=C; OP=—; AU=✓ | Access limited to purpose; audit access itself is recorded. | [[academy-identity-account-access-detailed-specification-v2.7|L3Z-09]]; [[academy-identity-account-access-detailed-specification-v2.7|L3AF-06]] |
| L3H-07 — Modify or delete audit history | F=—; SA=—; OP=—; AU=— | No ordinary role may alter audit history. Retention and lawful handling remain to be defined. | [[academy-identity-account-access-detailed-specification-v2.7|L3AF-07]] |
| L3H-08 — Suspend a platform administrator | F=✓; SA=C; OP=—; AU=— | Founder or specifically authorised authority decides with recorded reason and review; Super Admin cannot suspend Founder. Delegation and safeguards remain to be defined. | [[academy-identity-account-access-detailed-specification-v2.7|L3AF-08]] |
| L3H-09 — Activate emergency access | F=C; SA=—; OP=—; AU=— | Founder only by default; time-limited, reason recorded and reviewed. | [[academy-identity-account-access-detailed-specification-v2.7|L3Z-07]]; [[academy-identity-account-access-detailed-specification-v2.7|L3AF-09]] |
| L3H-10 — Access learner-private content | F=C; SA=C; OP=C; AU=— | No blanket access; controlled, case-specific process in §8. | [[academy-identity-account-access-detailed-specification-v2.7|L3Z-05]]; [[academy-identity-account-access-detailed-specification-v2.7|L3AF-10]] |
| L3I-11 — §4.2: Search user or organisation and view account status | F=C; SA=✓; OP=C; AU=C | Minimum information needed for operational or audit purpose. | [[academy-support-governance-trace-safety-detailed-specification-v2.1|L3AH-01]] |
| L3I-12 — §4.2: Assist with account access | F=C; SA=✓; OP=C; AU=— | Verified support process; no credential disclosure. | [[academy-support-governance-trace-safety-detailed-specification-v2.1|L3AH-02]] |
| L3I-13 — §4.2: View private tutor conversation | F=C; SA=C; OP=C; AU=— | Case-specific need and controlled approval/basis; not a standing permission. | [[academy-identity-account-access-detailed-specification-v2.7|L3Z-05]] |
| L3I-14 — §4.2: Correct learner progress | F=—; SA=C; OP=C; AU=— | Evidence, reason and audit required; not a routine privilege. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3Y-06]]; [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3Y-07]] |
| L3I-15 — §4.2: Grant temporary support exception | F=C; SA=C; OP=—; AU=— | Scoped, time-bound, justified and audited. | [[academy-identity-account-access-detailed-specification-v2.7|L3Z-04]]; [[academy-identity-account-access-detailed-specification-v2.7|L3Z-06]] |
| L3I-16 — §4.2: View support-access history | F=C; SA=C; OP=—; AU=✓ | Approved evidence only; event visibility does not imply content access. | [[academy-identity-account-access-detailed-specification-v2.7|L3Z-09]] |
| L3I-17 — §4.2: Manage platform programme entitlements | F=C; SA=✓; OP=C; AU=— | Operations only within delegated limits; see §4.6. | **No direct handoff reference found in searched rows** |
| L3I-18 — §4.3: View organisation profile | OO=✓; OA=✓; OC=C; L=— | Coordinator requires relevant delegation. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-01]] |
| L3I-19 — §4.3: Update organisation profile | OO=✓; OA=✓; OC=—; L=— | Sensitive legal and billing changes may require separate authority. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-02]] |
| L3I-20 — §4.3: Transfer organisation ownership | OO=✓; OA=—; OC=—; L=— | Verification, recipient acceptance and audit. Owner can delegate access without transferring ownership; if truly unavailable, Quintuple verifies before a replacement decision. Recovery procedure remains open. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-03]] |
| L3J-21 — Appoint or remove Organisation Admin | OO=✓; OA=—; OC=—; L=— | Owner only initially; no self-escalation. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-04]] |
| L3J-22 — Appoint or remove Coordinator | OO=✓; OA=✓; OC=—; L=— | Delegated capabilities must be bounded. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-05]] |
| L3J-23 — Invite sponsored learners | OO=✓; OA=✓; OC=C; L=— | Verified organisation and applicable payment approval; coordinator requires specific delegation. Invitation reserves an available learner seat with selected entitlements. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-06]] |
| L3J-24 — Create/manage cohorts and assign learners | OO=✓; OA=✓; OC=C; L=— | Coordinator restricted to delegated scope. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-07]] |
| L3J-25 — Remove a learner from a programme | OO=✓; OA=✓; OC=—; L=— | Credit is determined under §5; access ends under programme terms. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-08]] |
| L3J-26 — View approved organisation reports | OO=✓; OA=✓; OC=C; L=— | Coordinator is limited to delegated reporting and scope. | **No direct handoff reference found in searched rows** |
| L3J-27 — Export approved reports | OO=✓; OA=C; OC=C; L=— | Authorised approved fields and scope only; record the export. Delegation, retention and contract rules apply. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AC-10]] |
| L3J-28 — Approve organisation secondary-email policy | OO=✓; OA=—; OC=—; L=— | Verified owner; any later delegation is controlled. Individual additions need authorised organisation approval. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-09]] |
| L3J-29 — Close organisation account | OO=C; OA=—; OC=—; L=— | Subject to contract, retention and learner-access rules. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-10]] |
| L3J-30 — Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | OO=—; OA=—; OC=—; L=— | Quintuple retains programme and assessment control. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-11]] |
| L3J-31 — Access any B2C account or other organisation's learners | OO=—; OA=—; OC=—; L=— | Prohibited through organisation authority. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AE-12]] |
| L3K-32 — Invitation and enrolment status | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Coordinator and faculty are scope-limited. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AC-01]] |
| L3K-33 — Progress percentage, completed and pending modules | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Sponsored programme only; approved reporting fields. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AC-02]] |
| L3K-34 — Assessment status and final outcome | OO=✓; OA=✓; OC=C; FA=C; AS=Assigned; L=Own | Faculty access only as required by assigned duties. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AC-03]] |
| L3K-35 — Certificate and completion status | OO=✓; OA=✓; OC=C; FA=C; AS=C; L=Own | Subject to approved reporting and relevant assignment. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AC-04]] |
| L3K-36 — Raw assessment answers | OO=—; OA=—; OC=—; FA=C; AS=Assigned; L=Own | Faculty only if specifically required and authorised. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AC-05]] |
| L3K-37 — Private tutor conversations | OO=—; OA=—; OC=—; FA=C; AS=—; L=Own | Faculty access only under approved escalation/sharing process. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AC-06]] |
| L3K-38 — Private faculty assessment notes or detailed tutor inferences | OO=—; OA=—; OC=—; FA=C; AS=C; L=C | No sponsor access by default; access for a documented need only. Learner access and correction rights require policy review. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AC-07]] |
| L3K-39 — Personal B2C or another organisation's learning | OO=—; OA=—; OC=—; FA=—; AS=—; L=C | A person may access their own separate account; no transfer or organisational access. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AC-08]] |
| L3K-40 — Access learning as a learner | FA=C; AS=C; L=Own | Faculty and assessors need separate learner access and entitlement. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-01]] |
| L3K-41 — View teaching content and cohort roster | FA=Assigned; AS=—; L=— | Minimum necessary for assigned teaching. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-02]] |
| L3K-42 — Respond to learner escalation | FA=Assigned; AS=—; L=Own | Only the approved escalation context. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-03]] |
| L3K-43 — Submit a learner assessment | FA=C; AS=C; L=Own | A faculty member or assessor must have a separate learner grant. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-04]] |
| L3L-44 — View a submission and assess Applied Project / Professional Review | FA=C; AS=Assigned; L=Own | Faculty requires a separate approved assessor grant and assignment. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-05]] |
| L3L-45 — Record an assessment outcome | FA=C; AS=Assigned; L=— | Assigned work and approved rubric only. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-06]] |
| L3L-46 — Assess own submission | FA=—; AS=—; L=— | Prohibited even when multiple roles are held. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-07]] |
| L3L-47 — Correct an assessment outcome | FA=—; AS=C; L=— | Controlled correction or appeal; retain original evidence. Procedure remains open. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-08]] |
| L3L-48 — Issue or revoke a certificate | FA=—; AS=—; L=— | Quintuple-authorised process issues after human assessment and all programme requirements; correction or revocation requires controlled human review, recorded reason and appropriate notice. Specific issuing authority and procedures remain open. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-09]]; [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-10]] |
| L3L-49 — View/retain an earned completion certificate | FA=C; AS=C; L=Own | Entitled learner or separately authorised role; B2B learner may retain it after removal. | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|L3AD-11]] |
| L3L-50 — Access preview | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Subject to published preview policy. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-03]] |
| L3L-51 — Start B2C purchase | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Individual programme purchase, currently intended through Razorpay. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-04]] |
| L3L-52 — Activate paid access | F=—; SA=C; OP=C; OO=—; OA=—; OC=—; L=— | Verified payment event or controlled reconciliation; never a client assertion alone. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-05]] |
| L3L-53 — Allocate available learner seat and programme entitlements | F=—; SA=C; OP=C; OO=✓; OA=✓; OC=C; L=— | Within organisation and delegated scope, with valid programme entitlements or credits; platform staff only by controlled authority. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-06]] |
| L3L-54 — Accept sponsored invitation | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Separate B2B account and email; no transfer of B2C history. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-07]] |
| L3L-55 — Grant complimentary access | F=C; SA=✓; OP=C; OO=—; OA=—; OC=—; L=— | Delegated policy limits, reason and validity. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-08]] |
| L3M-56 — Grant administrative override | F=C; SA=C; OP=—; OO=—; OA=—; OC=—; L=— | Scoped, justified, time-bound and audited. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-09]] |
| L3M-57 — Suspend or revoke programme access | F=C; SA=✓; OP=C; OO=C; OA=C; OC=—; L=— | Platform authority and organisation seat withdrawal are distinct processes; suspension is not removal or a credit event. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-10]] |
| L3M-58 — Restore suspended access | F=C; SA=C; OP=C; OO=C; OA=C; OC=—; L=— | Authorised organisation owner/admin or Quintuple through controlled support, within scope and with recorded action. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-11]] |
| L3M-59 — View own entitlement status | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Programme and access status. | [[academy-organisation-programme-entitlement-detailed-specification-v1.7|L3AH-12]] |

## Interpretation

57 rows have at least one explicit downstream handoff reference in this bounded search; L3I-17 and L3J-26 have none. The source rows themselves remain authoritative. [[academy-level3-minimal-closure-decisions-v0.1|Minimal closure pack]] proposes two exact downstream clarifications and requires their controlled integration before status closure. This comparison is limited to the 59 named source actions and referenced handoffs; detailed downstream enforcement, timing, legal review and tests remain separate. Cross-account, privileged, assignment, timing, actual denial versus outage and exception/legal decisions remain independently governed. No synthetic or live tests were run.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Indexed 59 source actions against explicit downstream L3 references in nine current detailed specifications; two actions lack a direct cited handoff in this search. |
