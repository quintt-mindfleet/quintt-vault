---
title: "Academy — Level 4 field disclosure and communications bulk batch"
version: "1.0"
status: locked
supersedes: "[[academy-level4-field-disclosure-communications-bulk-batch]]"
---

# Level 4 bulk batch: field disclosure and communications boundaries

## Purpose, authority and limits

D-534 records Founder approval of the [[academy-level4-action-resource-boundaries-bulk-batch|59-action resource map]] at its stated scope. This Founder-approved working extraction (D-535) develops **selected data-category/field disclosure and communications handoffs**, using approved role/action conditions and the existing draft communications catalogue. It is not an exhaustive field-permission matrix, an approved report schema, legal basis, retention policy, communications template, protocol, provider or permission to send. Source roles, exact action/conditions and independently authorised exceptions prevail; D-533's business options remain unselected. Onboarding is deferred to the separate frontend discussion.

Primary sources: [[academy-identity-account-access-detailed-specification|Identity v2.7]] L3J-26/27 and L3K-32–39; [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.8]] L3I-17/L3J-26 and L3AC; [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.4]] L3AC/L3AD; [[academy-payments-communications-detailed-specification|Payments/communications PC-08–13]]; [[academy-postgresql-enforcement-policy-design|EP policy classes]]; [[academy-level4-data-fields-lifecycle-bulk-batch|candidate data-field extraction]]; [[academy-communications-specification-batch|draft communications catalogue]] and [[academy-communications-delivery-contract|draft delivery contract]]. Candidate field names are from older approved-at-stated-scope proposals, not settled schema or automatically disclosable fields.

## 1. Selected field/category disclosure matrix

**Always:** check actual actor, action, current account, organisation/cohort/assignment and purpose, applicable privacy/consent and exact source role cells. Owning or referencing a record is not permission to view all fields. `Approved status` below means only fields and purposes separately approved for that actor/action; their actual list is still open. A dash or restriction for one source action does not erase separately authorised rights or exceptions. Apply independent PostgreSQL, file/object, service, message and tool checks as applicable.

| Category / candidate fields | Source action / permitted scope | Exclusions, field boundary and open work |
|---|---|---|
| Invitation and enrolment status: `invitation.state`, `accepted_at`, related account/programme status | L3K-32: OO/OA permitted; OC conditional; FA assigned; AS no grant; learner own. Only current sponsored programme/cohort and relevant assigned purpose. | A status view does not grant personal-account history, address proof, raw invitation credentials or creation/acceptance authority. Exact status labels, list fields and retention remain to be designed. |
| Learning progress: `learning_progress.status`, `activity_ref`, programme/module progress | L3K-33: OO/OA permitted; OC conditional; FA assigned; AS no grant; learner own. Approved reporting fields for the sponsored programme only. | Do not equate progress to formal pass or expose personal-account progress. Percentage computation, selected fields and correction history disclosure need approved design. |
| Assessment status and final outcome: `assessment_case.state`, authorised outcome | L3K-34: OO/OA permitted; OC conditional; FA conditional to duties; AS assigned; learner own. Only approved status/outcome fields. | Sponsor status does not give evidence, raw answers, reviewer reasoning or faculty notes. Outcome recording requires separate L3L-45 authority. Exact fields and timing remain open. |
| Completion and certificate status: `completion_verification.state`, `certificate.status` | L3K-35: OO/OA permitted; OC/FA/AS conditional; learner own, subject to reporting and assignment. | Status does not itself verify completion, issue/revoke or grant certificate object access. Pending certificate alone does not defeat verified AG completion for applicable FDE/AG FQP gates. |
| Raw formal answers and submitted evidence: `submission.evidence_ref`, protected object | L3K-36: OO/OA/OC no grant; FA conditional to specific need/authority; AS assigned; learner own under applicable rules. L3L-44 separately applies to assessing. | Do not infer general faculty, support or sponsor access. Object download requires independently authorised storage boundary. Learner copies subject to privacy, security and third-party rights; retention is open. |
| Private Tutor conversation | L3K-37: OO/OA/OC and AS no grant; FA conditional under approved escalation/sharing; learner own. | No automatic transfer of full chat on handoff; learner approval where required, case-specific support exceptions separately governed. Content must not be inserted into routine notice or trace by default. |
| Private faculty notes / detailed Tutor inferences | L3K-38: OO/OA/OC no grant; FA/AS/L conditional, documented need and applicable policy. | Learner rights/correction, faculty scope and retention require policy review; do not promise unrestricted learner or sponsor view. Formal decision reasons and private notes are not automatically the same data. |
| Another personal/sponsored account and learning | L3K-39: OO/OA/OC/FA/AS no grant under this row; L conditional for their own independently authorised separate account. | Identity correspondence does not allow sponsor access, account merging or transfer. Independently evaluate any distinct lawful authority; no default cross-organisation or cross-persona sharing. |
| Organisation report view vs export | L3J-26: OO/OA permitted within current organisation, OC conditional on delegated reporting/scope, L no grant under that action. L3J-27: OO permitted, OA/OC conditional, L no grant; authorised export fields and trace required. | View and export are different actions. Do not infer export from view; no blanket approval of the field list or email attachment. Delegation, retention, recipient and contract conditions remain open. |
| Entitlement, payment and credit status | Learner own entitlement status under L3M-59; organisation/payment operations separately checked under source actions and current applicable scope. | A buyer/organisation is not entitled to raw provider payload, another account's payment evidence or a refund merely from status access. `payment_record`, `payment_attempt`, `credit_event` fields need separate policy and financial/legal review. |
| Address, proof and organisation verification evidence | Identity/account actions under IA-01/04/05/17/21 and source scoped organisation verification; proof recipient is not automatic reader of other evidence. | Address keys, verification codes and evidence references are sensitive implementation details; not report fields by default. Codes only in appropriately protected proof flow; canonicalisation, proof retention and authorised reviewer access open. |
| Persona task/denial/trace and support context | Each actual persona denial goes to Founder via Nex/Masterpod; independently authorised reviewers receive minimised purpose, scope, reason and relevant context. Own support status is separately scoped. | No blanket full-chat capture or sponsor disclosure, no persona editing/deleting own trace. Traceable authorised correction and separately lawful disposal remain possible. Queue durability and retention remain open. |
| Certificate object, evidence and challenge | Own learner access and independently authorised issuer/reviewer according to L3L-48/49 and applicable rules. Earned B2B certificate may remain independently retainable after removal. | Certificate status is not issue/revoke authority; assessor title doesn't issue; object access and identity recovery require separate design. Sponsor record access does not follow departure. |

OO = organisation owner; OA = organisation admin; OC = coordinator; FA = faculty; AS = assessor; L = learner. Source `conditional`, `assigned` and `own` require the exact applicable conditions and do not create a universal grant.

## 2. Candidate field-level report/notice design

These are **logical output categories to refine**, not approval to disclose every listed field or a final API schema. A report/export or notice must include only the subset approved for that specific purpose, actor, current account and programme, with its own authority and retention decision.

| Output / source lead | Minimum candidate facts to evaluate | Avoid by default / unresolved questions |
|---|---|---|
| Organisation invitation status (L3K-32) | Scoped invitation reference, current factual status and permitted programme context. | Whether display may include learner name/address, issue/expiry timestamps or actions depends on purpose and approved field list. No proof code, personal-account association or unrelated enrolment. |
| Sponsored progress report (L3K-33) | Approved sponsored learner identifier, programme, authorised progress percentage and completed/pending module indicators. | Exact identification, granularity and calculation/version are open; no raw answers, chat, private notes or another account. Corrected progress needs controlled semantics. |
| Assessment outcome report (L3K-34/35) | Approved status/final outcome or certificate/completion status, programme and relevant reporting context. | Do not include submissions, detailed assessor notes or private inferences simply because result is visible. Determine exact fields, reason/feedback disclosure and issue timing. |
| Learner-own assessment view | Own confirmed submission state, assigned human outcome and meaningful reasons/next challenge route, where applicable. | A promised review date is not invented. If expected window is not established, say not yet known and route for human determination. Protect keys/private notes and third-party rights. |
| Payment or credit status | Authorised own/org scope, factual verified/pending/uncertain state and applicable programme credit band where confirmed. | No full payment provider payload, financial value/expiry or refund commitment invented. Reporting payment is not permission to activate access. |
| Support or denial update | Own/support-authorised request reference, factual state and permitted next route; minimal context for separately authorised reviewer. | Do not claim a human acted, include full conversation or expose internal denial details. Every actual persona denial separately requires Founder review. |

## 3. Communications: source-to-draft handoffs

The named communications documents remain **draft**; source requirements cited below are established separately. A candidate message ID, example or channel is not newly approved. At send/display time check recipient, purpose, account and current authority; ordinary email uses current active address subject to approved verification/renewal/recovery exceptions. A queued intent or provider acceptance is not proof of delivery. Required trace/permission failure blocks affected protected work absent separately approved alternative; a failed message is not automatically a persona denial.

| Event / source requirement | Draft candidate / safe factual content | Must not infer; design gap |
|---|---|---|
| Email verification / address lifecycle: IA-04–09, PC-08/09 | [[academy-communications-account-verification|CM-A01–05]]: proof purpose; active-A-first for first B; five-day in-app reminder, expiry notice and active-address email as source requires. | Sending is not verification. Avoid account enumeration; exact clock/proof limits, destination resolution and active/only-address withdrawal remain open. |
| Organisation verification and invitation: IA-11/13; OE-04/05 | [[academy-communications-organisation-verification|CM-O]] and [[academy-communications-invitation-seats|CM-I]]: authorised factual review/invitation/reservation state, expired learner directed to representative. | Delay is not auto-verification; invitation is not acceptance, and message dispatch is not proof of receipt. Exact time edge, delivery failure and recipient fields open. |
| Payment verified but access delayed: PC-04/05 | [[academy-communications-payment-uncertainty|CM-P02/03]]: confirmed payment or unknown status and factual investigation route. | No repeat-payment request solely because activation delayed; no unsupported refund, guarantee, deadline or provider payload. |
| Suspend/remove/credit: OE-13–16 | [[academy-communications-invitation-seats|CM-I04/05]]: authorised factual scope/status and, after calculation, programme and band. | Suspension is not removal; no automatic credit or pause of validity. Credit amounts, rounding, value and expiry remain undecided. |
| Assessment submission/outcome: AF-07/08/25 | [[academy-communications-assessment-certificate|CM-AS02/04/05]]: confirmed/pending/unknown evidence state, factual human outcome and appropriate challenge. | No auto-pass/fail or fixed review window when unknown. Protected evidence, answers and faculty notes are not routine message content. |
| Tutor, memory and essential notices: PC-10; approved Tutor restrictions | [[academy-communications-tutor-memory|CM-T01–04]]: AI disclosure, factual unavailability, optional memory controls and error-report route. | Do not silently alter approved content or suppress required notices because optional messages are disabled. Provider fallback, content, preference categories and delivery remain open. |
| Handoff, denial and pause: PW-06–09/15; SG-27/28 | [[academy-communications-support-handoff|CM-S]] and [[academy-communications-safety-denial|CM-X]]: identify appropriate handoff, factual unavailability or authorised safe review status. | No automatic chat transfer, implied human action, bypass or claim all in-flight effects stopped. Each actual denial still routes separately for Founder review. |

For all communications, independently verify the recipient and template/purpose, minimise content, keep delivery attempt vs confirmed outcome distinct, and reconcile uncertain external effects before unsafe retries. These are design requirements and candidate checks, not a working provider, queue, legal notice, staffed process or SLA.

## 4. Candidate verification — not executed

1. An owner can view approved scoped status but cannot export without the independently applicable L3J-27 conditions; an undelegated coordinator cannot read the report.
2. A sponsor asks for raw answers and private Tutor chats after seeing an outcome; restrict those categories under their own source rows. An assigned assessor's protected file access is separately checked at object boundary.
3. A learner with personal and sponsored accounts views their own progress: no sponsor access to personal history, no implicit transfer and no completion inferred from progress.
4. A factual assessment receipt is pending/uncertain and the expected review window is not established: don't claim submission accepted or a date promised; offer the authorised determination route.
5. After a current active address changes, a queued ordinary message must resolve the authorised active recipient rather than automatically send to the old address; approved B exceptions remain narrow.
6. Provider accepts a send but delivery is not independently verified: do not label delivered; preserve attempt and reconcile uncertainty without exposing protected payloads.
7. Optional reminders disabled: do not suppress essential source-required notices. Do not treat a check outage as actual persona denial; preserve separate review for each actual denial.
8. A former sponsored learner accesses an earned certificate through an authorised route: do not preserve sponsor learning-record access merely for delivery.

## 5. Remaining work and review boundary

The full implementation packet still needs actual approved report fields, field-by-action policy and storage rules, lifecycle/legal basis/retention matrix, selected communication templates and delivery contract review, independently verified provider terms and meaningful operational capacity. These are separate from the unselected business options in [[academy-level4-state-integrity-and-decisions-bulk-batch|state/decision preparation]]. No release readiness, completed Level 4, executed tests or new authority is claimed. No onboarding questions or payment-stage frontend decisions are made here.


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
