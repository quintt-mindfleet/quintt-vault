---
title: "Academy — learner information and teaching role matrix amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Organisation-and-Learner-Access/academy-learner-information-and-teaching-role-matrix-amendment-batch.md"
tags: [academy, level-3, authorisation, privacy, locked]
---

# Learner information and teaching role matrix — approved batch

> **Founder-approved exact batch (D-499), not implemented.** This batch restates existing source decisions, not new grants or twelve proven gaps. Check independently held roles, current scope and every source condition. A dash means no default permission from that role for that row, not a denial of all separately authorised roles. No access, processing, operational test, development or release is authorised.

## Comparison and notation

The eight §4.4 information actions and first four §4.5 teaching actions were mechanically compared, including **60 role cells and their exact conditions**, against [[academy-authorization-architecture|approved Level 1 Authorization]] and the [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]]. Selected related clauses in [[academy-identity-account-access-detailed-specification|Identity v2.1]], [[academy-organisation-programme-entitlement-detailed-specification|Organisation and Entitlement]], [[academy-assessment-faculty-certificate-detailed-specification|Assessment]] and [[academy-support-governance-trace-safety-detailed-specification|Support and Governance]] were inspected; this is not exhaustive downstream verification or evidence of working enforcement.

OO = Organisation Owner; OA = Organisation Admin; OC = Organisation Coordinator; FA = Faculty; AS = Assessor; L = Learner. ✓ is allowed within applicable scope; C is conditional; — is no default grant by that role; Assigned is assigned work/scope; Own is the learner's own relevant account or work. Conditions and current assignment, role, purpose, privacy and other applicable restrictions must be checked independently. Sponsors do not automatically access raw assessment answers, private Tutor conversations or faculty notes. Learning record business intentions do not settle legal ownership, retention, access, correction or deletion rights. Learner rights and related policies require qualified review.

## Twelve proposed source-faithful actions

| ID / source action | Source role cells | Source condition | Selected Level 3 comparison |
|---|---|---|---|
| L3K-32 / Invitation and enrolment status | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Coordinator and faculty are scope-limited. | OE-03 covers scoped sponsor status; AF-21 limits faculty work to current authorised assignments. Individual cells still need downstream comparison. |
| L3K-33 / Progress percentage, completed and pending modules | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Sponsored programme only; approved reporting fields. | OE-03 covers appropriately scoped sponsored progress; exact approved fields and recipient cells remain to be traced. |
| L3K-34 / Assessment status and final outcome | OO=✓; OA=✓; OC=C; FA=C; AS=Assigned; L=Own | Faculty access only as required by assigned duties. | OE-03 limits sponsor reporting; AF-19/21 require current assessor assignment. Faculty duty and exact outcome fields still need tracing. |
| L3K-35 / Certificate and completion status | OO=✓; OA=✓; OC=C; FA=C; AS=C; L=Own | Subject to approved reporting and relevant assignment. | OE-17 protects earned certificate access; AF-26 limits verification disclosure. Reporting and assignment cells need independent checks. |
| L3K-36 / Raw assessment answers | OO=—; OA=—; OC=—; FA=C; AS=Assigned; L=Own | Faculty only if specifically required and authorised. | OE-03 excludes sponsor raw answers by default; AF-19 requires assigned assessor work scope. Specific faculty authorisation remains to be traced. |
| L3K-37 / Private tutor conversations | OO=—; OA=—; OC=—; FA=C; AS=—; L=Own | Faculty access only under approved escalation/sharing process. | OE-03 and SG-15 protect private Tutor chats and limited, approved escalation; learner approval applies where required. |
| L3K-38 / Private faculty assessment notes or detailed tutor inferences | OO=—; OA=—; OC=—; FA=C; AS=C; L=C | No sponsor access by default; access for a documented need only. Learner access and correction rights require policy review. | OE-03 excludes sponsor faculty notes by default; rights and correction policy and documented need are not settled. |
| L3K-39 / Personal B2C or another organisation's learning | OO=—; OA=—; OC=—; FA=—; AS=—; L=C | A person may access their own separate account; no transfer or organisational access. | IA-01 and OE-07 distinguish B2C and sponsored histories; separate own-account access is not a transfer or sponsor grant. |
| L3K-40 / Access learning as a learner | FA=C; AS=C; L=Own | Faculty and assessors need separate learner access and entitlement. | OE-09 requires current learner entitlement; AF-21 separates faculty qualification and assignment. Separate learner access must be checked. |
| L3K-41 / View teaching content and cohort roster | FA=Assigned; AS=—; L=— | Minimum necessary for assigned teaching. | AF-19/21 restrict work areas to assigned approved personnel; minimum necessary teaching roster and exact cells need tracing. |
| L3K-42 / Respond to learner escalation | FA=Assigned; AS=—; L=Own | Only the approved escalation context. | SG-15 limits sharing to necessary authorised escalation context and learner approval where required; assignment still requires checking. |
| L3K-43 / Submit a learner assessment | FA=C; AS=C; L=Own | A faculty member or assessor must have a separate learner grant. | AF-21 separates faculty and assessor assignments from learner role; a separate learner grant and programme eligibility are required. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3K-T32 | Coordinator requests enrolment status outside delegated organisation scope. | Block out-of-scope status; faculty only within assignment and learner only own status. |
| L3K-T33 | Sponsor requests another organisation’s progress or fields outside approved reporting. | Do not disclose; limit to the sponsored programme and approved fields. |
| L3K-T34 | Faculty requests an assessment outcome unrelated to assigned duties. | Do not grant under the faculty cell; assigned assessor and learner own access are independently checked. |
| L3K-T35 | An unassigned assessor requests completion status. | Do not infer access; apply approved reporting and relevant assignment to conditional roles. |
| L3K-T36 | Sponsor requests raw assessment answers. | No sponsor default grant; assigned assessor and specifically authorised faculty are separately scoped. |
| L3K-T37 | Faculty requests a private Tutor conversation without approved escalation or sharing. | Block the faculty request; only the approved process can authorise necessary sharing, with learner approval where required. |
| L3K-T38 | Sponsor requests private faculty notes; learner requests correction. | No sponsor default access; assess documented need, and route learner rights and correction under reviewed policy without predetermining the outcome. |
| L3K-T39 | Organisation requests a learner’s separate B2C history. | Deny organisation access and transfer; separately authorised own-account access remains distinct. |
| L3K-T40 | Assessor tries to study solely on assessor assignment. | Require separate learner access and entitlement. |
| L3K-T41 | Faculty requests a roster for an unassigned cohort. | Deny under assigned-teaching authority; limit authorised access to minimum necessary. |
| L3K-T42 | Assessor tries to respond to an escalation solely as assessor. | No default grant under this action; evaluate any separate applicable role and approved context. |
| L3K-T43 | Faculty submits an assessment without a separate learner grant. | Block submission until separately authorised and eligible as learner; faculty role alone is insufficient. |

## Integration and outstanding work

D-499 integrated the exact rows and checks into [[academy-identity-account-access-detailed-specification|Identity v2.2]], coordinated with reporting, privacy, learning, support and assessment specifications; the prior version and original draft remain unchanged. Six remaining §4.5 assessment/certification actions and all ten §4.6 entitlement actions are not in this batch. AUT-11 and AUT-12 remain partial after this approval: compare each downstream consumer and source condition, including independently held roles and later decisions. Learner note/inference access and correction, exact fields, retention, privacy and lawful basis remain open for appropriate review. Candidate checks are not executed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared twelve actions and sixty role cells against the two approved source matrices and selected Level 3 clauses; drafted exact source rows and checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-499; integrated into controlled Identity successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
