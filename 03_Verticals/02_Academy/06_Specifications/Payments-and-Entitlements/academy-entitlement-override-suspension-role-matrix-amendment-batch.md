---
title: "Academy — entitlement override and suspension role matrix amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Payments-and-Entitlements/academy-entitlement-override-suspension-role-matrix-amendment-batch.md"
tags: [academy, level-3, authorisation, entitlement, locked]
---

# Entitlement override and suspension role matrix — approved batch

> **Founder-approved exact batch (D-501), not implemented.** Four genuine remaining source actions are presented together rather than padding the batch with repeated conditions. These restate approved sources, not new grants or four proven gaps. No actual override, suspension, restoration, access, operational test, development or release is authorised here.

## Comparison and notation

The four remaining §4.6 actions were mechanically compared against [[academy-authorization-architecture|approved Level 1 Authorization]] and the [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]]: **four actions, 28 role cells and exact row conditions**. Selected clauses in [[academy-identity-account-access-detailed-specification|Identity v2.3]] and [[academy-organisation-programme-entitlement-detailed-specification|Organisation and Entitlement]] were inspected. This does not prove full downstream semantic equivalence or working enforcement.

F = Founder; SA = Super Admin; OP = Operations Admin; OO = Organisation Owner; OA = Organisation Admin; OC = Organisation Coordinator; L = Learner. ✓ is allowed within applicable scope; C is conditional; — is no default grant by that role; Own is the learner's own relevant account. Independently check actor, action, current scope, entitlement and source conditions. A separately held role is assessed independently, not automatically granted; a dash does not prohibit all separately authorised roles. Entitlement is not a role; administrative override is a controlled exception, not a permanent tier.

## Four proposed source-faithful actions

| ID / source action | Source role cells | Source condition | Selected Level 3 comparison |
|---|---|---|---|
| L3M-56 / Grant administrative override | F=C; SA=C; OP=—; OO=—; OA=—; OC=—; L=— | Scoped, justified, time-bound and audited. | IA-17/24 cover privileged access and policy change controls; the exact override cells and exception-specific details require further downstream comparison. |
| L3M-57 / Suspend or revoke programme access | F=C; SA=✓; OP=C; OO=C; OA=C; OC=—; L=— | Platform authority and organisation seat withdrawal are distinct processes; suspension is not removal or a credit event. | OE-14/16 distinguish removal, credit and suspension; IA-26 stops access dependent on ended entitlement. Platform authority and seat withdrawal are separate processes. |
| L3M-58 / Restore suspended access | F=C; SA=C; OP=C; OO=C; OA=C; OC=—; L=— | Authorised organisation owner/admin or Quintuple through controlled support, within scope and with recorded action. | OE-16 describes authorised owner/admin or Quintuple restoration within scope and no automatic validity pause; exact role cells and recorded action need downstream tracing. |
| L3M-59 / View own entitlement status | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Programme and access status. | IA-15 requires current actor, resource and scope; own entitlement status details and exact role cells need independent downstream comparison. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3M-T56 | Operations Admin requests a permanent override solely through that role. | No default grant in this row; a separately authorised override is scoped, justified, time-bound and audited, not a permanent entitlement tier. |
| L3M-T57 | An organisation administrator suspends a sponsored learner and a credit is automatically calculated. | Distinguish authorised organisation seat action from platform authority; suspension alone is not formal removal or a credit event. |
| L3M-T58 | Coordinator attempts to restore access without another authorised role, or an authorised owner restores it. | No default coordinator grant in this row; an authorised owner/admin or Quintuple controlled support restores within scope and records the action. Validity does not automatically pause. |
| L3M-T59 | Organisation staff try to view learner-own entitlement status solely under this row. | No default grant through the listed non-learner roles in this action; check any separately authorised reporting action independently. |

## Related conditions and outstanding work

[[academy-organisation-programme-entitlement-detailed-specification|OE-16]] already records that temporary suspension and restoration are distinct from formal removal, do not alone trigger credit, do not automatically pause the one-year period, and need pre-purchase disclosure. Do not duplicate or replace those conditions here. [[academy-identity-account-access-detailed-specification|IA-26]] preserves independently authorised access when entitlement ends. Exact exception authority, reasons, notices, audit details and lifecycle design remain open.

D-501 integrated the exact rows and checks into [[academy-identity-account-access-detailed-specification|Identity v2.4]], coordinated with organisation, entitlement, support and trace specifications; the prior version and original draft remain unchanged. This approval completes source-row transcription of all 59 matrix actions, **not** full downstream clause equivalence, security assurance or completed tests. AUT-13 remains partial pending independent comparison of each consumer and applicable conditions. No candidate check has been executed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared the final four source actions and 28 role cells against both approved matrices and selected Level 3 clauses; drafted rows and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-501; integrated into controlled Identity successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
