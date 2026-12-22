---
title: "Academy — platform governance role and action handoffs batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Persona-and-Support/academy-platform-governance-role-action-handoffs-batch.md"
tags: [academy, level-3, platform, governance, authorisation, locked]
---

# Platform governance role and action handoffs — approved batch

> **Founder-approved exact batch (D-520); not implemented.** Twelve conditions trace ten source platform-governance actions and two cross-action safeguards into downstream handoffs. Identity already contains the exact source cells, and sensitive-support and audit protections are already approved; these are not twelve new grants or missing documents. No appointment, access, operation, test, implementation or release is authorised.

## Source comparison

Compared [[academy-authorization-architecture|Authorization §4.1, §§7–8]] and the [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]] with [[academy-identity-account-access-detailed-specification|Identity v2.6]] L3H-01–10 and IA-03/15/17/23/24, [[academy-support-governance-trace-safety-detailed-specification|Support v2.0]] SG-08/09/13, [[academy-infrastructure-operations-detailed-specification|Infrastructure]] IO-10 and approved [[academy-sensitive-support-and-emergency-access-boundary-batch-v1.0|L3Z]]. General scope, independent approvals, sensitive support and audit protections already exist; individual governance-action role cells need clear downstream application. Apply the original matrix, separately held roles and separately governed exception processes. This draft does not choose a new role, policy, legal basis, authentication mechanism, retention rule or emergency procedure.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AF-01 | Super Admin appointment | Under the source appointment action only the Founder role may appoint or revoke a Super Admin; require strong authentication, a recorded reason and audit. Super Admin, Operations and Auditor roles have no grant under this action. | L3H-01 preserves exact source cells; IA-15/17 already require scoped authority, stronger authentication and reasons. |
| L3AF-02 | Operations Admin appointment | The Founder or Super Admin may appoint or revoke an Operations Admin; Super Admin acts only within approved delegation. Audit the action; Operations and Auditor roles have no grant under this action. | L3H-02 preserves exact cells; IA-15 checks current role, scope and delegation independently. |
| L3AF-03 | Auditor appointment | Under the source appointment action only the Founder role may appoint or revoke an Auditor; Super Admin, Operations and Auditor roles have no grant under this action. Preserve the stated independence boundary. | L3H-03 records the exact source cells; appointment is distinct from subsequent scoped read authority. |
| L3AF-04 | Authorization policy change | High-risk authorisation policy changes need Founder approval and separately authorised execution. Super Admin participation is conditional; Operations and Auditor roles have no grant under this action. Do not treat approval as execution authority. | L3H-04 and IA-24 distinguish approval from independently authorised execution; policy risk classification and delegation remain open. |
| L3AF-05 | Operational reporting | Super Admin and Auditor may view authorised platform operational reporting within their source scope; Founder and Operations are conditional. Limit Operations to its duties and Auditor to approved read-only surfaces. | L3H-05 records exact cells; IA-03/15 independently check purpose and current scope, and no view confers underlying private-content access. |
| L3AF-06 | Audit record viewing | Auditor may view approved audit records within authorised purpose and scope; Founder and Super Admin are conditional, while Operations has no grant under this action. Record access to audit records. | L3H-06, SG-09 and L3Z-09 preserve scoped audit access and independently protected underlying content. |
| L3AF-07 | Audit history protection | No ordinary Founder, Super Admin, Operations or Auditor role may modify or delete audit history under this action. Preserve authorised human-controlled traceable correction and separately lawful disposal without treating either as routine role permission. | L3H-07 and approved L3B-08/09 already distinguish correction and lawful retention/disposal from ordinary audit-history alteration. |
| L3AF-08 | Administrator suspension | Founder may suspend a platform administrator; Super Admin is conditional, Operations and Auditor have no grant under this action. Require an authorised decision, recorded reason and review; Super Admin cannot suspend Founder. | L3H-08 and IA-23 already preserve the authority and Founder protection; safeguards, delegation and recovery remain open. |
| L3AF-09 | Emergency access | Founder emergency access is conditional and Founder-only by default under its source action; limit scope and time, record the reason and provide review after use where feasible. Super Admin, Operations and Auditor have no grant under that action. | L3H-09 and approved L3Z-07 preserve the exact role boundary; duration, lawful basis, exception grounds and review policy are not selected. |
| L3AF-10 | Learner-private content | Founder, Super Admin and Operations may access learner-private content only conditionally through a controlled case-specific process; Auditor has no grant under this action. Default to explicit learner approval and apply only separately approved exceptions and lawful basis. | L3H-10 and L3Z-01/05 already preserve conditional access and learner-approval default; a role or support case is not blanket permission. |
| L3AF-11 | Separate grants and actions | Evaluate each separately held role and its current applicable conditions independently for the actual protected action. An approval, appointment or reporting access under one action does not automatically confer a different action or underlying-content access. | IA-03/15, IA-24 and L3Z-09 already distinguish separate grants, approval and protected evidence; a dash under one role is not a denial of a separate valid role. |
| L3AF-12 | Missing authority and trace | When current authority, required authentication, scope, reason or required trace is missing or unavailable, block the affected privileged action and route uncertainty for authorised human resolution. Recheck authority before later execution. | IA-15/17 and IO-10 already require current boundary and affected-operation protection; actual systems, review capacity and audit design remain open. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AF-T01 | A Super Admin attempts to appoint a second Super Admin under their Super Admin role. | No grant under that source action; require the independently authorised Founder action and applicable strong authentication, reason and audit. |
| L3AF-T02 | A Super Admin attempts to revoke an Operations Admin outside approved delegation. | Do not execute outside current approved delegation; retain required audit and independently check any other role. |
| L3AF-T03 | An Operations Admin nominates and directly appoints an Auditor under Operations authority. | No appointment grant under that role; use the Founder appointment action and preserve independence. |
| L3AF-T04 | Founder approves a high-risk authorisation change and an unauthorised actor deploys it. | Approval does not itself confer execution authority; require separately authorised execution and applicable safeguards. |
| L3AF-T05 | An Auditor tries to change data through an operational-reporting surface. | Auditor reporting access is scoped read-only; no write authority follows from viewing. |
| L3AF-T06 | An Operations Admin requests audit records solely using the Operations role. | No grant under that action; independently evaluate any separate role and authorised purpose; record allowed audit access. |
| L3AF-T07 | An administrator attempts to erase an inconvenient audit event as ordinary cleanup. | No ordinary role may alter or delete audit history; authorised traceable correction and separately lawful disposal are distinct governed processes. |
| L3AF-T08 | A Super Admin attempts to suspend the Founder or an administrator without conditional authority. | Super Admin cannot suspend Founder; independently check any administrator suspension authority, reason and review. |
| L3AF-T09 | An Operations Admin invokes Founder emergency access merely because an issue is urgent. | No grant under the emergency action; any independently authorised process is separate and cannot bypass its own safeguards. |
| L3AF-T10 | An Auditor requests a learner’s private conversation because an audit event exists. | Audit event visibility does not grant the underlying private content; independently check the relevant source role/action and lawful case-specific basis. |
| L3AF-T11 | A person holding two independently granted roles requests a privileged action. | Evaluate the role and conditions that actually authorise that action; do not combine unrelated grants or treat one role’s dash as a blanket ban on the other. |
| L3AF-T12 | Required audit trace is unavailable during a privileged role change. | Block the affected action when required trace cannot be recorded; route the issue for authorised resolution and recheck before later execution. |

## Integration and limits

D-520 integrated the exact conditions and checks into [[academy-identity-account-access-detailed-specification|Identity v2.7]] with cross-references to Support and Infrastructure. The source matrix and approved L3Z and audit-correction boundaries remain authoritative. The exact permissions, independent role grants, privacy/legal review, operational processes, safe trace mechanism, tests and release gates require separate work; none is authorised here.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared platform governance actions with selected downstream safeguards and drafted twelve handoffs with unexecuted checks. |
| v1.0 | 2026-11-23 | D-520 approved the exact conditions and candidate checks; integrated into a controlled Identity successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
