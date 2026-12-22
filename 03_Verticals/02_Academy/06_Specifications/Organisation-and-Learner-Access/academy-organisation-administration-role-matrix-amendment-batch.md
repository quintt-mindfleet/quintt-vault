---
title: "Academy — organisation administration role-action matrix amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Organisation-and-Learner-Access/academy-organisation-administration-role-matrix-amendment-batch.md"
tags: [academy, level-3, authorisation, organisation, locked]
---

# Organisation administration role-action matrix — approved batch

> **Founder-approved exact batch (D-498), not implemented.** Eleven actions restate existing approved source decisions; they are not eleven new grants or eleven missing documents. Some related Level 3 conditions are already explicit. The source conditions and separate boundaries remain authoritative; no invitation, appointment, export, access, closure, technical control or release is authorised.

## Scope and comparison

Compared the remaining eleven §4.3 organisation-administration actions in [[academy-authorization-architecture|approved Authorization]] with the matching rows in the [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]] and selected current Level 3 clauses in [[academy-identity-account-access-detailed-specification|Identity v2.0]], [[academy-organisation-programme-entitlement-detailed-specification|Organisation and Entitlement v1.3]], [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.0]] and [[academy-sys-07-assessment-faculty-specification|SYS-07]]. This is an **eleven-action, forty-four-cell source transcription with selected clause comparison**, not proof of all downstream semantics or tested enforcement. The first three organisation actions were approved separately in [[academy-platform-support-and-organisation-role-matrix-amendment-batch-v1.0|D-497]].

**OO** = Organisation Owner; **OA** = Organisation Admin; **OC** = Organisation Coordinator; **L** = Learner. **✓** = allowed within role scope; **C** = conditional; **—** = no default grant by that role. A separately held role must be checked independently, and a dash does not deny every other role. Organisation authority is not platform authority. Check current organisation verification, role, delegated action and scope, purpose, applicable payment/seat/entitlement and privacy conditions, source restrictions and required trace. No sponsor automatically obtains another organisation or B2C records, raw answers or private Tutor chats.

## Eleven proposed source-faithful actions

| ID / source action | Source role cells | Source condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3J-21 / Appoint or remove Organisation Admin | OO=✓; OA=—; OC=—; L=— | Owner only initially; no self-escalation. | IA-14: Owner appoints/removes organisation admins and peers are not appointed by default; preserve initial owner-only and no self-escalation. |
| L3J-22 / Appoint or remove Coordinator | OO=✓; OA=✓; OC=—; L=— | Delegated capabilities must be bounded. | IA-14/15: Bounded delegated authority is required; apply the source owner/admin coordinator-appointment row independently. |
| L3J-23 / Invite sponsored learners | OO=✓; OA=✓; OC=C; L=— | Verified organisation and applicable payment approval; coordinator requires specific delegation. Invitation reserves an available learner seat with selected entitlements. | OE-04/05: Verified organisation, payment, seat reservation, selection and coordinator delegation are explicit; no learner grant under the source action. |
| L3J-24 / Create/manage cohorts and assign learners | OO=✓; OA=✓; OC=C; L=— | Coordinator restricted to delegated scope. | IA-03/15: Current role and scope are enforced generally; exact owner/admin/coordinator/learner cohort action cells require source application. |
| L3J-25 / Remove a learner from a programme | OO=✓; OA=✓; OC=—; L=— | Credit is determined under §5; access ends under programme terms. | OE-13/14: Programme-specific removal and credit conditions are covered; source action roles and no automatic additional entitlement apply. |
| L3J-26 / View approved organisation reports | OO=✓; OA=✓; OC=C; L=— | Coordinator is limited to delegated reporting and scope. | OE-03: Only authorised sponsor status is provided; source report-view roles and scoped coordinator delegation apply. |
| L3J-27 / Export approved reports | OO=✓; OA=C; OC=C; L=— | Authorised approved fields and scope only; record the export. Delegation, retention and contract rules apply. | OE-24: Approved fields, independent scope and audit are explicit; conditional admin/coordinator and other role cells require source application. |
| L3J-28 / Approve organisation secondary-email policy | OO=✓; OA=—; OC=—; L=— | Verified owner; any later delegation is controlled. Individual additions need authorised organisation approval. | IA-09: Verified owner controls secondary-email policy and controlled delegation; apply per-addition organisation approval separately. |
| L3J-29 / Close organisation account | OO=C; OA=—; OC=—; L=— | Subject to contract, retention and learner-access rules. | IA-15/18: Default-deny and lawful retention/access checks are general; owner-conditional closure and other role cells need source application. |
| L3J-30 / Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | OO=—; OA=—; OC=—; L=— | Quintuple retains programme and assessment control. | SPEC-07-R01, AF-03: Quintuple controls appointment; organisation roles confer no authority to appoint, approve or assign its assessors. |
| L3J-31 / Access any B2C account or other organisation's learners | OO=—; OA=—; OC=—; L=— | Prohibited through organisation authority. | IA-01, OE-03: Separate direct/sponsored histories and scoped reporting are covered; no organisation-role default authority over B2C or another organisation. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3J-T21 | Organisation Admin tries to appoint a peer using only admin authority. | No default grant under the source row; owner-only initially and no self-escalation. |
| L3J-T22 | Coordinator attempts to appoint another Coordinator with only coordinator authority. | No default grant by that role; any authorised owner/admin appointment uses bounded delegation. |
| L3J-T23 | Coordinator invites a learner without specific delegation, available seat or payment approval. | Block until all applicable conditions are met; no learner-role grant is inferred. |
| L3J-T24 | Coordinator assigns a learner to a cohort outside delegated scope. | Deny or limit to the currently delegated organisation/cohort scope. |
| L3J-T25 | Coordinator tries to remove a learner from a programme using only coordinator authority. | No default grant under this row; authorised removal applies source programme and credit rules. |
| L3J-T26 | Coordinator requests a report outside delegated reporting scope. | Do not expose the out-of-scope report or underlying private evidence. |
| L3J-T27 | Admin requests an export containing unapproved fields. | Require current conditional authority and approved fields/scope; record authorised export and apply retention rules. |
| L3J-T28 | Admin changes secondary-email policy without separately controlled delegated authority. | No default approval grant under this row; individual additions retain applicable organisation approval and verification. |
| L3J-T29 | Owner requests closure without satisfying retention or learner-access obligations. | Treat closure as conditional and route for authorised review; do not automatically remove earned certificates. |
| L3J-T30 | Organisation Owner attempts to appoint a Quintuple assessor using only organisation authority. | Deny under the organisation action row; Quintuple controls assessment appointments. |
| L3J-T31 | Sponsor requests a personal B2C account or another organisation’s learners through organisation authority. | Deny under this role boundary; independently assessed separate authority is not inferred. |

## Integration and limits

D-498 integrated the exact rows and checks into [[academy-identity-account-access-detailed-specification|Identity v2.1]], coordinated with organisation, support, assessment and data-enforcement specifications; the prior version and original draft remain unchanged. Actions 18–20 were approved in D-497. This draft completes a source-faithful transcription of §4.3 actions 18–31, **not** an independent proof of downstream enforcement, full AUT-10 coverage or all conditions across §4.3–4.6. Compare each consumer and applicable later decision separately; legal/privacy, delegation, closure, reports, exception and operating details remain open. No candidate test has been performed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared eleven organisation source actions and forty-four cells against both approved matrices and selected Level 3 clauses; drafted requirements and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-498; integrated into controlled Identity successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
