---
title: "Academy — support and entitlement action handoffs final batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Payments-and-Entitlements/academy-support-and-entitlement-action-handoffs-final-batch.md"
tags: [academy, level-3, support, entitlement, authorisation, locked]
---

# Support and entitlement action handoffs — approved batch

> **Founder-approved exact batch (D-522); not implemented.** This final proposed batch addresses two remaining support-search/recovery handoffs and ten entitlement action handoffs. The exact source role cells already exist in Identity and the business conditions already exist in Organisation; these conditions explicitly connect them at downstream action boundaries. They are not new role grants or twelve new documents. Other open evidence, policy and reconciliation work remains; calling this a final batch does not establish full Level 3 completion.

## Source comparison and exclusions

Compared [[academy-authorization-architecture|Authorization §§4.2 and 4.6]] and [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]] with [[academy-identity-account-access-detailed-specification|Identity v2.7]] L3I-11–17/L3L-50–55/L3M-56–59, IA-08/15–17/24/26, [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.6]] OE-04/07–10/12/14–18, [[academy-payments-communications-detailed-specification|Payments]] PC-01 and [[academy-support-governance-trace-safety-detailed-specification|Support]]. General scoped checks, exact source-cell transcription and relevant business safeguards already exist; their explicit handoff to the selected downstream actions needs tracing. The remaining §4.2 private-content, correction, exception and support-history boundaries are already elaborated in approved [[academy-sensitive-support-and-emergency-access-boundary-batch-v1.0|L3Z]] and [[academy-progress-correction-and-removal-credit-boundary-batch-v1.0|L3Y]]; do not duplicate or weaken them. Platform entitlement management L3I-17 still requires both its own scope and the specific action below. Source cells are not implementation evidence; a separately held role must be evaluated independently.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AH-01 | Account status search | For user or organisation search and account status, apply the source action: Super Admin permitted within scope; Founder, Operations and Auditor conditional. Limit output to minimum information needed for the authorised operational or audit purpose. | Identity L3I-11 already preserves the exact cells; IA-03/15 give general scope. An audit/status view is not a grant to private content. |
| L3AH-02 | Account access assistance | Apply the separate account-assistance action: Super Admin permitted, Founder and Operations conditional, Auditor not granted by that role. Use a verified support process without disclosure of credentials. | Identity L3I-12 and IA-08/17 already specify role cells and recovery/sensitive checks; exact support identity proof and workflow remain open. |
| L3AH-03 | Preview | For the source preview action allow a learner their own preview under published rules; the listed platform and organisation roles do not grant learner preview on their own. Apply independent verified-email and programme rules. | Identity L3L-50 and Organisation OE-09 already specify own action and the first two free lessons; separate learner roles and entitlements are independently checked. |
| L3AH-04 | Individual purchase | A learner starts their own B2C purchase under applicable programme rules; the listed platform and organisation roles have no grant under that action. Purchase is not activation or proof of AG completion. | L3L-51 and OE-08/10 already specify own purchase, FDE bundle and separate start; provider implementation remains unselected. |
| L3AH-05 | Paid activation | Apply the paid-activation action separately: Super Admin and Operations conditional; the listed Founder, organisation and learner roles have no grant under that action. Require verified payment event or controlled reconciliation, never a client assertion alone. | L3L-52, PC-01 and OE-12 separate payment evidence from access; the source conditions and invoice-basis default both apply where relevant. |
| L3AH-06 | Seat allocation | Apply the seat/entitlement allocation action within organisation and delegated scope, with valid programme entitlements or credits: owner/admin permitted, coordinator conditional, Super Admin/Operations conditional; Founder and learner have no grant under that action. | L3L-53 and OE-04/15 already protect availability, entitlement, credit and delegation; controlled platform authority is independent of organisation authority. |
| L3AH-07 | Accept invitation | For the source acceptance action the learner accepts their own sponsored invitation; listed platform and organisation roles do not accept on the learner’s behalf under that action. Maintain separate B2B account/email and do not transfer B2C history. | L3L-54 and OE-07 distinguish invitation acceptance, separate account and programme start; checks and onboarding remain governed. |
| L3AH-08 | Complimentary access | Apply the complimentary-grant action: Super Admin permitted within scope; Founder and Operations conditional; organisation roles and learner have no grant under this action. Check delegated policy limits, reason and validity. | L3L-55 and OE-18 distinguish general grant authority from nominated faculty allowance and Quintuple acceptance; grant is not qualification or appointment. |
| L3AH-09 | Administrative override | Apply the override action only to conditional Founder or Super Admin authority, scoped, justified, time-bound and audited; Operations, organisation and learner roles have no grant under this action. | L3M-56, IA-17/24 and approved support-exception boundaries already protect privileged scope; override grounds and procedure remain open and do not waive other conditions. |
| L3AH-10 | Suspension and revocation | Under the source action Super Admin is permitted; Founder, Operations, organisation owner and admin are conditional; coordinator and learner have no grant. Distinguish platform authority from organisation seat withdrawal, and suspension from formal removal and credit. | L3M-57 and OE-14/16 already distinguish action, removal and credit; IA-26 stops affected dependent access without removing independent entitlements. |
| L3AH-11 | Restore suspended access | Apply source restoration cells and current scope: Founder, Super Admin, Operations, owner and admin conditional; coordinator and learner have no grant under this action. Record the action; organisation restoration and controlled Quintuple support remain distinct. | L3M-58 and OE-16 already limit restoration and do not automatically pause the original validity; independent exception and notice rules apply. |
| L3AH-12 | Own entitlement status | Under the source action allow the learner to view their own programme and access status; listed platform and organisation roles have no grant under that action. Independently evaluate any separately held applicable role and reporting action. | L3M-59 and IA-15 require current own scope; approved L3AC reporting actions are separate and do not become blanket learner-record access. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AH-T01 | An Auditor searches users for a purpose outside approved audit scope. | Do not disclose status without current authorised audit purpose and conditional scope; minimise information. |
| L3AH-T02 | An Auditor offers account recovery under Auditor role and requests the password. | No assistance grant under that role; use an independently authorised verified support process without credential disclosure. |
| L3AH-T03 | An organisation admin requests preview as a learner using only the admin role. | Check a separately authorised own learner role and applicable preview conditions; admin status alone is not the learner action. |
| L3AH-T04 | A learner purchases an FDE bundle and claims full AG completion. | Do not infer completion or later FDE study authority from purchase; check applicable programme requirements. |
| L3AH-T05 | A browser claims payment succeeded while no verified payment event or controlled reconciliation exists. | Do not activate paid access on client assertion; require applicable source role and verified payment evidence. |
| L3AH-T06 | An Operations Admin allocates an organisation seat outside delegated scope. | Block the affected allocation without independently authorised platform scope, availability and valid entitlements or credits. |
| L3AH-T07 | An organisation owner accepts an invitation on a learner’s behalf using only owner role. | The source acceptance action is learner-own; preserve separate B2B account and do not transfer B2C history. |
| L3AH-T08 | An organisation admin directly grants complimentary access and treats it as faculty qualification. | No grant under organisation role for the platform action; check authorised grant, policy/validity and separately governed qualification. |
| L3AH-T09 | Operations issues an unlimited entitlement override solely by Operations role. | No override grant under that role; a conditional authorised override must be scoped, justified, time-bound and audited. |
| L3AH-T10 | A coordinator suspends a learner and claims an automatic credit. | No grant for that action under coordinator role; suspension is not formal removal and does not automatically create credit. |
| L3AH-T11 | An organisation admin restores access without current scope or a recorded action. | Require applicable conditional restoration authority and action record; do not assume validity has paused. |
| L3AH-T12 | A sponsor asks for a learner’s own entitlement status solely using the learner-own action. | Do not infer a sponsor grant under the learner-own action; evaluate any separate permitted sponsor reporting action and scope. |

## Integration and limits

D-522 integrated the exact conditions and checks once across [[academy-support-governance-trace-safety-detailed-specification|Support v2.1]] and [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.7]], cross-referencing Identity and Payments. Preserve the source matrix, L3Z/L3Y, independent roles and all programme and privacy conditions. Payment evidence, legal basis, support proof, role delegation, exception grounds, implementation, legal/security review and release gates remain open. No action, system or test is executed by this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted twelve final support/entitlement handoffs after comparing remaining grouped source actions and current specifications. |
| v1.0 | 2026-11-23 | D-522 approved the exact conditions and candidate checks; allocated to controlled successors. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
