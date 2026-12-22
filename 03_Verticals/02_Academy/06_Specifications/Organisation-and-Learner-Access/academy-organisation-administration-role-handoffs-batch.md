---
title: "Academy — organisation administration role handoffs batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Organisation-and-Learner-Access/academy-organisation-administration-role-handoffs-batch.md"
tags: [academy, level-3, organisation, authorisation, locked]
---

# Organisation administration role handoffs — approved batch

> **Founder-approved exact batch (D-519); not implemented.** Twelve conditions trace the organisation administration actions other than report view/export, which are already handled in the approved L3AC batch. The Identity specification already contains the exact source cells; these are downstream role handoffs, not twelve new grants or missing documents. No organisation access, operations, tests, implementation or release is authorised.

## Source comparison

Compared [[academy-authorization-architecture|Authorization §4.3]] and the [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]] with [[academy-identity-account-access-detailed-specification|Identity v2.6]] L3I-18–20/L3J-21–31, IA-01/03/09/13–15/18, [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.5]] OE-04/05/13/14/16/23/24 and approved [[academy-learner-reporting-field-and-role-handoffs-batch-v1.0|L3AC]] reporting conditions. Existing general guards, invitation rules and reporting constraints are acknowledged. Exact organisation-role conditions at the other downstream action boundaries need explicit tracing. Apply the original matrix, independent roles and current scope; no new legal, billing, closure, retention, recovery or reporting policy is selected.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AE-01 | Profile viewing | Allow organisation owner and admin to view their organisation profile, and coordinator only with relevant delegation; the learner role has no grant under this action. | Identity L3I-18 records exact cells; IA-03/15 require current scoped role and action checks. |
| L3AE-02 | Profile updates | Allow the owner or admin to update their organisation profile within current scope. Coordinator and learner roles have no grant under this action; sensitive legal or billing changes may require separately checked authority. | Identity L3I-19 preserves source cells; IA-15 requires conditions independently, not all updates being automatically equally permitted. |
| L3AE-03 | Ownership transfer | An owner may initiate transfer only with required verification, recipient acceptance and audit; ordinary admin, coordinator or learner roles have no grant under this action. Delegation is not ownership transfer. | Identity L3I-20 and IA-14 protect owner control. If the owner is truly unavailable, Quintuple verifies before a replacement decision; recovery procedure remains open. |
| L3AE-04 | Organisation admin appointment | Initially only the organisation owner may appoint or remove an Organisation Admin under this action; admins, coordinators and learners have no grant and cannot self-escalate. | Identity L3J-21 and IA-14 already preserve owner authority and no default peer appointment. |
| L3AE-05 | Coordinator appointment | Organisation owner or admin may appoint or remove a coordinator within current organisation scope; coordinator and learner roles have no grant under this action. Bound delegated coordinator capabilities. | Identity L3J-22 and IA-14/15 preserve source action and bounded delegation. |
| L3AE-06 | Sponsored invitations | Owner or admin, or a specifically delegated coordinator, may invite only after organisation verification, applicable payment approval, available learner seat and selected entitlement checks. The learner role has no grant under this action. | Identity L3J-23, IA-13 and OE-04/05 already cover invitation, seat reservation and fresh checks. |
| L3AE-07 | Cohorts and assignment | Owner or admin may create/manage cohorts and assign learners; coordinator is conditional and limited to delegated scope. The learner role has no grant under this action. | Identity L3J-24 gives the exact source cells; IA-03/15 require current role, organisation and scope. |
| L3AE-08 | Programme removal | Owner or admin may remove a learner from a programme under current scope and terms; coordinator and learner roles have no grant under this action. Determine programme-specific credit under approved rules, not by assuming a suspension is removal. | Identity L3J-25 and OE-13/14/16 distinguish role, credit, entitlement and suspension; applicable L3Y evidence and review remain authoritative. |
| L3AE-09 | Secondary-email policy | A verified owner approves organisation secondary-email policy; later delegation, if any, is controlled. Admin, coordinator and learner roles have no grant under this policy-approval action; individual additions need authorised organisation approval. | Identity L3J-28 and IA-09 govern policy, delegation and existing approval; separate learner address verification remains required. |
| L3AE-10 | Organisation account closure | Owner closure is conditional on contract, retention and learner-access rules; admin, coordinator and learner roles have no grant under this action. Check these conditions and route unresolved matters for authorised review before closure. | Identity L3J-29 and IA-18 preserve conditional closure and separately reviewed retention, rights and learner access; no automatic deletion is implied. |
| L3AE-11 | Quintuple faculty and assessor authority | Organisation owner, admin, coordinator and learner roles do not appoint, approve or assign Quintuple faculty or assessors for AG or FDE. Quintuple retains programme and assessment control. | Identity L3J-30 and Assessment AF-03/19 already separate sponsor authority from Quintuple appointment and assignment. |
| L3AE-12 | Independent accounts and platform roles | Organisation authority alone does not grant access to personal B2C accounts or another organisation’s learners, or platform authority. A separately held role is independently evaluated with current scope and conditions. | Identity L3J-31, IA-01/03/15 and approved L3AC-08/11 protect separate accounts and independent roles; platform assistance needs its own controlled support authority. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AE-T01 | An undelegated coordinator and a learner request the organisation profile. | Neither gains this profile view through that role; check any independent role and relevant delegation. |
| L3AE-T02 | An admin requests a sensitive billing change without separately required authority. | Do not assume general profile-update permission satisfies additional applicable authority. |
| L3AE-T03 | An admin delegates access and claims ownership has transferred without recipient acceptance. | Delegation is not transfer; require owner action and source verification, acceptance and audit; separately governed unavailable-owner recovery remains open. |
| L3AE-T04 | An admin appoints a peer or a coordinator promotes themselves to admin. | Initial appointment/removal belongs to the owner under the source action; no self-escalation. |
| L3AE-T05 | A coordinator appoints another coordinator and grants all cohorts. | The coordinator role has no grant to appoint under this action; permitted owner/admin delegation must be bounded. |
| L3AE-T06 | A coordinator invites a learner without specific delegation, applicable payment approval or an available seat. | Block the affected invitation unless all applicable delegation, verification, payment, seat and entitlement checks succeed. |
| L3AE-T07 | A coordinator assigns learners outside the delegated cohort. | Restrict to current delegated scope; do not use general coordinator status for other cohorts. |
| L3AE-T08 | A coordinator calls temporary suspension a formal removal and claims credit. | Do not infer removal authority or automatically calculate credit from suspension; apply independently authorised process. |
| L3AE-T09 | An admin approves a new organisation secondary-email policy solely as admin. | Policy approval belongs to verified owner under the source action; evaluate any separately controlled later delegation, plus individual approval. |
| L3AE-T10 | An owner closes the organisation while learner access and retention conditions are unresolved. | Keep the affected closure pending applicable contract, retention and learner-access review; do not automatically delete records. |
| L3AE-T11 | A sponsor attempts to assign its preferred employee as a Quintuple assessor. | Organisation roles do not confer appointment, approval or assignment; Quintuple controls the separate process. |
| L3AE-T12 | An organisation owner requests an employee’s personal account or another organisation’s learners, then claims platform support authority. | Deny via organisation role; evaluate any separately held role through its own authorised scope and controlled process. |

## Integration and limits

D-519 integrated the exact conditions and checks into [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.6]], cross-referencing Identity, Assessment and Support. Keep report view/export in approved L3AC rather than duplicating them. The source matrix, separately held roles and any independently applicable restrictions prevail. Closure, ownership recovery, contract, identity proof, privacy, audit, retention, technical enforcement and release gates remain open. No action or check is performed by this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared organisation actions with downstream requirements; drafted twelve handoffs and unexecuted checks. |
| v1.0 | 2026-11-23 | D-519 approved the exact conditions and candidate checks; integrated into a controlled Organisation successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
