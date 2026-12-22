---
title: "Academy — platform support and organisation role-action matrix amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Organisation-and-Learner-Access/academy-platform-support-and-organisation-role-matrix-amendment-batch.md"
tags: [academy, level-3, authorisation, support, organisation, locked]
---

# Platform support and organisation role-action matrix — draft batch

> **Founder-approved exact batch (D-497), not implemented.** Ten actions reproduce existing source decisions; they are not ten new grants or ten missing documents. The current source remains authoritative and independently authorised conditions apply. No user access, support exception, ownership transfer, technical control or operational test follows from this draft.

## Scope and comparison

Compared seven §4.2 platform operations/support actions and the first three §4.3 organisation-administration actions in [[academy-authorization-architecture|approved Authorization architecture]] with the matching [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]] and selected current clauses of [[academy-identity-account-access-detailed-specification|Identity v1.9]], [[academy-support-governance-trace-safety-detailed-specification|Safety v1.9]] and [[academy-organisation-programme-entitlement-detailed-specification|Organisation and Entitlement v1.3]]. Ten actions and forty cells are transcribed exactly from the sources; selected clause comparisons do not establish end-to-end policy equivalence, implemented enforcement or test results.

Platform roles are **F** Founder, **SA** Platform Super Admin, **OP** Platform Operations Admin, **AU** Platform Auditor. Organisation roles are **OO** verified Organisation Owner, **OA** Organisation Admin, **OC** Organisation Coordinator and **L** Learner. The two role sets are not interchangeable. **✓** is allowed within role scope, **C** conditional, and **—** no default grant for that role. Separately held roles must be independently evaluated; a dash does not deny every other role. Verify current person, account, organisation, purpose, action, assignment, delegation, applicable privacy/learner approval, conditions and trace; a support ticket or organisation role is not blanket platform authority.

## Ten proposed source-faithful actions

| ID / source section and action | Source role cells | Source condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3I-11 / §4.2: Search user or organisation and view account status | F=C; SA=✓; OP=C; AU=C | Minimum information needed for operational or audit purpose. | IA-03/15: Current purpose and role scope are general; exact F/SA/OP/AU action cells and minimised status search require the source. |
| L3I-12 / §4.2: Assist with account access | F=C; SA=✓; OP=C; AU=— | Verified support process; no credential disclosure. | IA-08/17: Account recovery and independently scoped sensitive support are covered; exact support action cells and no credential disclosure need source application. |
| L3I-13 / §4.2: View private tutor conversation | F=C; SA=C; OP=C; AU=— | Case-specific need and controlled approval/basis; not a standing permission. | IA-17, SG-03: Sensitive case-specific support and minimum necessary sharing are covered; source role cells, privacy and approved basis must be applied separately. |
| L3I-14 / §4.2: Correct learner progress | F=—; SA=C; OP=C; AU=— | Evidence, reason and audit required; not a routine privilege. | OE-20: Evidence-backed correction, reason and audit are covered; Founder role is not a default correction grant and SA/OP are conditional under the exact source row. |
| L3I-15 / §4.2: Grant temporary support exception | F=C; SA=C; OP=—; AU=— | Scoped, time-bound, justified and audited. | IA-17: Sensitive exceptions need independent scope checks and recorded reasons; source F/SA conditionality, OP/AU exclusions, time limits and audit need explicit application. |
| L3I-16 / §4.2: View support-access history | F=C; SA=C; OP=—; AU=✓ | Approved evidence only; event visibility does not imply content access. | SG-09, L3B-07: Scoped audit access and independent protection of underlying evidence are covered; support-history role cells remain separately governed by this action. |
| L3I-17 / §4.2: Manage platform programme entitlements | F=C; SA=✓; OP=C; AU=— | Operations only within delegated limits; see §4.6. | IA-15, OE-04/09: Current entitlement and authority checks are covered; platform action cells and more specific §4.6 entitlement rules must both be checked. |
| L3I-18 / §4.3: View organisation profile | OO=✓; OA=✓; OC=C; L=— | Coordinator requires relevant delegation. | IA-03/15: Current organisation and role scopes are general; owner/admin/coordinator/learner profile-view cells require explicit source application. |
| L3I-19 / §4.3: Update organisation profile | OO=✓; OA=✓; OC=—; L=— | Sensitive legal and billing changes may require separate authority. | IA-03/15: General scoped authority applies; owner/admin versus coordinator/learner distinction and sensitive billing/legal checks must be applied from source. |
| L3I-20 / §4.3: Transfer organisation ownership | OO=✓; OA=—; OC=—; L=— | Verification, recipient acceptance and audit. Owner can delegate access without transferring ownership; if truly unavailable, Quintuple verifies before a replacement decision. Recovery procedure remains open. | IA-14: Owner authority, bounded delegation and Quintuple verification before an unavailable-owner replacement decision are covered; source transfer/recipient acceptance/audit and exact role cells apply. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3I-T11 | Operations Admin searches users beyond their operational purpose. | Restrict to minimum authorised information under current duty scope; a role does not provide blanket search. |
| L3I-T12 | Auditor seeks to assist with account recovery using only the audit role. | No default grant under this row; follow independently authorised verified support process without credential disclosure. |
| L3I-T13 | Support ticket requests a full private Tutor conversation. | Do not infer standing permission; apply case-specific authority, approved basis and learner approval where applicable. |
| L3I-T14 | Founder acting only under the Founder role requests a progress correction. | This row gives no default grant to that role; check any separately held applicable role and require evidence, reason and audit. |
| L3I-T15 | Operations Admin seeks to grant a temporary support exception solely by that role. | No default grant under this row; separately authorised exception must be scoped, time-bound, justified and audited. |
| L3I-T16 | Auditor reads approved support-access history and asks for the underlying conversation. | Authorise history only within purpose and scope; history visibility does not grant content access. |
| L3I-T17 | Operations Admin changes a programme entitlement outside delegation. | Block the unapproved operation; additionally apply the specific §4.6 action and applicable conditions. |
| L3I-T18 | Organisation Coordinator views a profile without relevant delegation. | Do not allow under the conditional row until required delegated scope is established. |
| L3I-T19 | Organisation Coordinator attempts to update the organisation profile using only that role. | No default grant under this row; sensitive legal/billing changes need any separate required authority. |
| L3I-T20 | Organisation Admin tries to transfer ownership, or the owner is unavailable. | No default transfer grant to admin; normal transfer requires owner and verification, acceptance and audit. Quintuple verifies before any separately governed replacement decision. |

## Integration and limits

D-497 integrated the exact action rows into [[academy-identity-account-access-detailed-specification|Identity v2.0]], coordinated with organisation, support and data enforcement specifications. Earlier Identity and original draft versions remain unchanged. Apply the original matrix and additional §8 learner-private support rules; learner approval is the default, with only separately controlled exceptions and qualified review where needed. The remaining eleven organisation actions and §§4.4–4.6 are not covered by this batch. Full AUT-09 and AUT-10 also require independent context, exception and downstream checks; no complete group or 40 executed tests are claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared ten source actions and forty cells with the approved matrix and selected current Level 3 clauses; drafted explicit source-faithful requirements and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved exact wording under D-497; integrated in the controlled Identity successor. Candidate checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
