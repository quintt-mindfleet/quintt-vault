---
title: "Academy Level 2 — Organisation authority and reporting"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-organisation-authority-and-reporting-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-scoped-authorisation-boundaries-v1.0]]", "[[academy-l2-organisation-seats-and-entitlements-v1.0]]", "[[academy-sys-03-learner-organisation-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-03_Learner-and-Organisation/academy-l2-organisation-authority-and-reporting-v1.0.md"
tags: [academy, architecture, level-2, authorisation, locked]
---

# Organisation authority and reporting

> **Founder-approved at stated scope (D-474).** Source-derived logical architecture only; existing approved permissions and locked sources remain authoritative. No implementation, tested enforcement or new approval is implied.

## Source and purpose

[[academy-authorization-architecture-v1.2|Authorization]] §§4.3–4.4 defines the authoritative organisation actions and learner-information cells. The existing organisation Level 2 architecture covers invitations, seats and credits, but the individual organisation-administration and reporting actions need explicit logical enforcement points. This draft defines those points without creating a substitute role matrix or granting extra permissions. CMP-03 must apply each exact source role/action cell, delegation, account and condition; separately held platform, organisation, faculty or learner roles are not interchangeable.

## Administration actions

| Source action | Logical handling and boundary |
|---|---|
| View organisation profile | CMP-04 provides only the organisation profile allowed for the actor's current organisation and purpose; coordinator access is conditional on relevant delegation. |
| Update organisation profile | CMP-04 accepts an authorised owner/admin action in that organisation; sensitive legal/billing changes may require separate authority. Coordinator and learner are not granted update by this source row. |
| Transfer ownership | CMP-04 verifies current owner, intended recipient acceptance, appropriate proof and audit before changing ownership. Delegation is not transfer. A genuinely unavailable owner requires Quintuple verification and replacement decision; recovery procedure remains open. |
| Appoint/remove organisation admin | Owner-only initially under the source row; CMP-03 prohibits self-escalation and CMP-04 records the scoped grant. |
| Appoint/remove coordinator | Owner or admin according to source; CMP-04 records bounded delegated capabilities, cohorts and revocation. A coordinator does not appoint another by that row. |
| Invite sponsored learners | CMP-05 checks verified organisation, applicable payment approval, actor and specific coordinator delegation; reserve an available seat with selected programme entitlements. Enforce email eligibility and seven-day cancellation/expiry rules under the approved organisation architecture. |
| Create/manage cohorts and assign learners | CMP-05 verifies current organisation, actor and delegated cohort scope; no assignment to other organisations or authority to appoint Quintuple faculty follows. |
| Remove learner from programme | CMP-05/06 independently check owner/admin authority and programme relationship, then determine programme-specific credit under §5. Coordinator is not granted removal by that source row. Formal removal, suspension and certificate retention are distinct. |
| View organisation reports | CMP-04 returns approved organisation/programme fields for the actor's role and delegated scope. Coordinator requires applicable delegation. |
| Export reports | CMP-03 checks export separately from view; CMP-04 limits fields and current organisation/cohort scope, CMP-20 records the export. OA/OC are conditional; contract, retention and approved delegation still apply. |
| Approve secondary-email policy | CMP-04 checks verified owner under the source row; later delegation is controlled. Individual B2B secondary additions need authorised organisation approval as well as address proof. |
| Close organisation account | Owner action is conditional on contract, retention and learner-access rules; exact procedure remains open. Do not treat closure as blanket deletion of learning, assessment or audit evidence. |
| Appoint/approve/assign AG or FDE Quintuple faculty/assessors; access B2C or another organisation's learners | Deny through organisation authority as stated in the source rows. Quintuple controls faculty and assessor appointment/assignment; separately authorised roles are evaluated independently, not through sponsorship. |

## Learner information boundaries

For invitation/enrolment, progress, assessment status and certificate status, CMP-03 checks the source's different OO/OA/OC/FA/AS/L cells, assignment and approved fields before CMP-04/05, CMP-10 or CMP-15/17 returns data. Learner access is own; coordinator and faculty are scoped; assessor access is assigned or conditional as the source row states. Do not infer the same access across all four status categories.

For **raw assessment answers**, sponsors have no default access; assigned assessor and any specifically authorised faculty access remain source-limited. For **private Tutor conversations**, sponsors and assessors have no default access under that row; faculty requires an approved escalation/sharing process, and learner access is own. For **private faculty notes or detailed Tutor inferences**, no sponsor access by default; authorised documented need and separate privacy/policy review apply to other roles. Separate B2C and other-organisation learning never becomes accessible through an organisation grant; a person may access their own separate account under its own conditions. Event visibility and report metadata do not reveal private content.

## Open items and verification

Required unexecuted checks: owner versus admin appointments, conditional coordinator export, cross-org roster/read denial, faculty assignment revocation, sponsor status with no raw answers/chats, learner access in separate accounts and audit of exports. Precise approved reporting fields, owner-replacement recovery, retention, contractual/legal basis and learner rights remain open. No policy code, actual report or test result is implied.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 action boundaries from the approved authorisation matrix; proposed checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-474); open decisions and unexecuted checks remain. |
