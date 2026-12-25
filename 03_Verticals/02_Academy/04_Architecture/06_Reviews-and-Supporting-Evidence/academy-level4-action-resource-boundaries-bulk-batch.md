---
title: "Academy — Level 4 action/resource boundaries bulk batch"
version: "1.0"
status: locked
supersedes: "[[academy-level4-action-resource-boundaries-bulk-batch]]"
---

# Level 4 bulk batch: action-to-resource boundary mapping

## Status and reading rules

D-533 records Founder approval of the [[academy-level4-state-integrity-and-decisions-bulk-batch|state/integrity working extraction]] at stated scope. Its options were expressly prepared for discussion, **not selected by that approval**. Onboarding remains deferred. This Founder-approved working extraction (D-534) maps the 59 approved Identity source action rows to candidate logical resources and relevant policy-class leads. It is **not** SQL, an exhaustive table/field-permission design, proof of current enforcement, a security review or an approval of development/test/release. It does not add or change any grant. Candidate records and mappings are hypotheses for subsequent implementation design; some resources are concepts without an approved table. The role cells and exact conditions must be read with [[academy-identity-account-access-detailed-specification|Identity v2.7]], [[academy-authorization-architecture|Authorization]] and later current specifications. The [[academy-postgresql-enforcement-policy-design|EP policy classes]] describe logical boundaries, not implemented RLS.

**Notation:** F = Founder, SA = Super Admin, OP = Operations, AU = Auditor, OO/OA/OC = organisation owner/admin/coordinator, FA = faculty, AS = assessor, L = learner. `✓`, `—`, `C`, `A`, `Assigned`, `Own` are the source's notation; conditions and separately authorised roles/exceptions still apply. A dash in a row does not invalidate a separate legitimate action or authority. Source explicit restrictions prevail. `EP` references are **candidate policy leads**, not proof that the listed class is sufficient or that a SQL rule exists. Every protected use checks current actor, action, account/org/assignment, purpose, other conditions and independent data/file/tool/provider boundaries.

**Source fidelity:** source action name, cells and condition below are copied from the bounded [[academy-level3-authorization-action-consumer-index-v0.1|Level 3 historical index]]. Its two 'no direct reference' findings are historical: D-526 subsequently approved the exact L3I-17/L3J-26 handoffs in [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.8]]. The old index and earlier linked specifications remain historical, not current authority. This batch maps resources; it does not repeat a 59-cell semantic audit or claim a complete source-to-runtime policy.

## 1. Selected action → logical resource → policy-class leads

| Source action | Source cells | Source condition | Candidate resources and policy leads — not grants |
|---|---|---|---|
| L3H-01 — Appoint or revoke Super Admin | F=✓; SA=—; OP=—; AU=— | Strong authentication, reason and audit. | role_assignment; actor_identity; EP-01/08. |
| L3H-02 — Appoint or revoke Operations Admin | F=✓; SA=✓; OP=—; AU=— | Super Admin operates within approved delegation; audited. | role_assignment; actor_identity; EP-01/08. |
| L3H-03 — Appoint or revoke Auditor | F=✓; SA=—; OP=—; AU=— | Founder appointment supports independence. | role_assignment; actor_identity; EP-01/08. |
| L3H-04 — Change platform authorization policy | F=A; SA=C; OP=—; AU=— | High-risk changes require Founder approval; execution must be separately authorised. | role_assignment; policy change evidence; EP-01/08/09. |
| L3H-05 — View platform operational reporting | F=C; SA=✓; OP=C; AU=✓ | Operations is duty-limited; Auditor is read-only and limited to approved surfaces. | operational reporting; scoped event data; EP-08/09. |
| L3H-06 — View audit records | F=C; SA=C; OP=—; AU=✓ | Access limited to purpose; audit access itself is recorded. | trace_event; support-access history; EP-08. |
| L3H-07 — Modify or delete audit history | F=—; SA=—; OP=—; AU=— | No ordinary role may alter audit history. Retention and lawful handling remain to be defined. | trace_event; authorised corrections/disposal; EP-08. |
| L3H-08 — Suspend a platform administrator | F=✓; SA=C; OP=—; AU=— | Founder or specifically authorised authority decides with recorded reason and review; Super Admin cannot suspend Founder. Delegation and safeguards remain to be defined. | role_assignment; administrator status; EP-01/08/09. |
| L3H-09 — Activate emergency access | F=C; SA=—; OP=—; AU=— | Founder only by default; time-limited, reason recorded and reviewed. | exception evidence; protected resource; EP-08/09. |
| L3H-10 — Access learner-private content | F=C; SA=C; OP=C; AU=— | No blanket access; controlled, case-specific process in §8. | private chat object; support case; EP-08/09. |
| L3I-11 — §4.2: Search user or organisation and view account status | F=C; SA=✓; OP=C; AU=C | Minimum information needed for operational or audit purpose. | account; organisation; scoped status; EP-01/02/09. |
| L3I-12 — §4.2: Assist with account access | F=C; SA=✓; OP=C; AU=— | Verified support process; no credential disclosure. | account_request; address/access proof; EP-01/09. |
| L3I-13 — §4.2: View private tutor conversation | F=C; SA=C; OP=C; AU=— | Case-specific need and controlled approval/basis; not a standing permission. | private chat object; support case; EP-06/08/09. |
| L3I-14 — §4.2: Correct learner progress | F=—; SA=C; OP=C; AU=— | Evidence, reason and audit required; not a routine privilege. | learning_progress; correction evidence; EP-03/08/09. |
| L3I-15 — §4.2: Grant temporary support exception | F=C; SA=C; OP=—; AU=— | Scoped, time-bound, justified and audited. | support exception; authority/expiry evidence; EP-08/09. |
| L3I-16 — §4.2: View support-access history | F=C; SA=C; OP=—; AU=✓ | Approved evidence only; event visibility does not imply content access. | support-access history; trace_event; EP-08. |
| L3I-17 — §4.2: Manage platform programme entitlements | F=C; SA=✓; OP=C; AU=— | Operations only within delegated limits; see §4.6. | programme_entitlement; management action; EP-03/09. |
| L3I-18 — §4.3: View organisation profile | OO=✓; OA=✓; OC=C; L=— | Coordinator requires relevant delegation. | organisation; approved profile; EP-02. |
| L3I-19 — §4.3: Update organisation profile | OO=✓; OA=✓; OC=—; L=— | Sensitive legal and billing changes may require separate authority. | organisation; permitted profile fields; EP-02. |
| L3I-20 — §4.3: Transfer organisation ownership | OO=✓; OA=—; OC=—; L=— | Verification, recipient acceptance and audit. Owner can delegate access without transferring ownership; if truly unavailable, Quintuple verifies before a replacement decision. Recovery procedure remains open. | organisation; ownership/acceptance evidence; EP-02/08. |
| L3J-21 — Appoint or remove Organisation Admin | OO=✓; OA=—; OC=—; L=— | Owner only initially; no self-escalation. | role_assignment; org administrator; EP-02/08. |
| L3J-22 — Appoint or remove Coordinator | OO=✓; OA=✓; OC=—; L=— | Delegated capabilities must be bounded. | role_assignment; coordinator delegation; EP-02/08. |
| L3J-23 — Invite sponsored learners | OO=✓; OA=✓; OC=C; L=— | Verified organisation and applicable payment approval; coordinator requires specific delegation. Invitation reserves an available learner seat with selected entitlements. | invitation; seat_allocation; entitlement; EP-02/03/09. |
| L3J-24 — Create/manage cohorts and assign learners | OO=✓; OA=✓; OC=C; L=— | Coordinator restricted to delegated scope. | cohort/assignment candidate; learner account; EP-02/03. |
| L3J-25 — Remove a learner from a programme | OO=✓; OA=✓; OC=—; L=— | Credit is determined under §5; access ends under programme terms. | programme_entitlement; seat_allocation; credit_event; EP-02/03/09. |
| L3J-26 — View approved organisation reports | OO=✓; OA=✓; OC=C; L=— | Coordinator is limited to delegated reporting and scope. | approved report view; sponsored scope; EP-02/03. |
| L3J-27 — Export approved reports | OO=✓; OA=C; OC=C; L=— | Authorised approved fields and scope only; record the export. Delegation, retention and contract rules apply. | approved report export; trace evidence; EP-02/08. |
| L3J-28 — Approve organisation secondary-email policy | OO=✓; OA=—; OC=—; L=— | Verified owner; any later delegation is controlled. Individual additions need authorised organisation approval. | organisation email policy; approval evidence; EP-01/02. |
| L3J-29 — Close organisation account | OO=C; OA=—; OC=—; L=— | Subject to contract, retention and learner-access rules. | organisation account; closure request; EP-02/08. |
| L3J-30 — Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | OO=—; OA=—; OC=—; L=— | Quintuple retains programme and assessment control. | faculty/assessor appointment authority; EP-02/05/10. |
| L3J-31 — Access any B2C account or other organisation's learners | OO=—; OA=—; OC=—; L=— | Prohibited through organisation authority. | separate direct/other-org account; EP-01/02. |
| L3K-32 — Invitation and enrolment status | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Coordinator and faculty are scope-limited. | invitation; account enrolment status; EP-02/03. |
| L3K-33 — Progress percentage, completed and pending modules | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Sponsored programme only; approved reporting fields. | learning_progress; approved status fields; EP-02/03. |
| L3K-34 — Assessment status and final outcome | OO=✓; OA=✓; OC=C; FA=C; AS=Assigned; L=Own | Faculty access only as required by assigned duties. | assessment_case; approved outcome/status; EP-02/05. |
| L3K-35 — Certificate and completion status | OO=✓; OA=✓; OC=C; FA=C; AS=C; L=Own | Subject to approved reporting and relevant assignment. | completion_verification; certificate status; EP-02/05. |
| L3K-36 — Raw assessment answers | OO=—; OA=—; OC=—; FA=C; AS=Assigned; L=Own | Faculty only if specifically required and authorised. | submission; assessment evidence object; EP-05. |
| L3K-37 — Private tutor conversations | OO=—; OA=—; OC=—; FA=C; AS=—; L=Own | Faculty access only under approved escalation/sharing process. | private tutor conversation object; EP-06/09. |
| L3K-38 — Private faculty assessment notes or detailed tutor inferences | OO=—; OA=—; OC=—; FA=C; AS=C; L=C | No sponsor access by default; access for a documented need only. Learner access and correction rights require policy review. | faculty notes; detailed tutor inferences; EP-05/06/09. |
| L3K-39 — Personal B2C or another organisation's learning | OO=—; OA=—; OC=—; FA=—; AS=—; L=C | A person may access their own separate account; no transfer or organisational access. | separate account learning data; EP-01/02/03. |
| L3K-40 — Access learning as a learner | FA=C; AS=C; L=Own | Faculty and assessors need separate learner access and entitlement. | programme_entitlement; learner content; EP-03/04. |
| L3K-41 — View teaching content and cohort roster | FA=Assigned; AS=—; L=— | Minimum necessary for assigned teaching. | teaching content; cohort roster; EP-02/04. |
| L3K-42 — Respond to learner escalation | FA=Assigned; AS=—; L=Own | Only the approved escalation context. | learner escalation; authorised context; EP-05/09. |
| L3K-43 — Submit a learner assessment | FA=C; AS=C; L=Own | A faculty member or assessor must have a separate learner grant. | assessment_case; submission; EP-03/05. |
| L3L-44 — View a submission and assess Applied Project / Professional Review | FA=C; AS=Assigned; L=Own | Faculty requires a separate approved assessor grant and assignment. | submission; assessment evidence object; EP-05. |
| L3L-45 — Record an assessment outcome | FA=C; AS=Assigned; L=— | Assigned work and approved rubric only. | assessment_decision; review_assignment; EP-05. |
| L3L-46 — Assess own submission | FA=—; AS=—; L=— | Prohibited even when multiple roles are held. | assessment_case; assessment_decision; EP-05. |
| L3L-47 — Correct an assessment outcome | FA=—; AS=C; L=— | Controlled correction or appeal; retain original evidence. Procedure remains open. | assessment_decision; correction/challenge; EP-05/08. |
| L3L-48 — Issue or revoke a certificate | FA=—; AS=—; L=— | Quintuple-authorised process issues after human assessment and all programme requirements; correction or revocation requires controlled human review, recorded reason and appropriate notice. Specific issuing authority and procedures remain open. | certificate; authorised issue/revocation; EP-05/08. |
| L3L-49 — View/retain an earned completion certificate | FA=C; AS=C; L=Own | Entitled learner or separately authorised role; B2B learner may retain it after removal. | certificate; own access/delivery; EP-01/05. |
| L3L-50 — Access preview | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Subject to published preview policy. | preview lesson; content/audio object; EP-03/04. |
| L3L-51 — Start B2C purchase | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Individual programme purchase, currently intended through Razorpay. | purchase request; payment_record; EP-03/09. |
| L3L-52 — Activate paid access | F=—; SA=C; OP=C; OO=—; OA=—; OC=—; L=— | Verified payment event or controlled reconciliation; never a client assertion alone. | payment_record; programme_entitlement; EP-03/09. |
| L3L-53 — Allocate available learner seat and programme entitlements | F=—; SA=C; OP=C; OO=✓; OA=✓; OC=C; L=— | Within organisation and delegated scope, with valid programme entitlements or credits; platform staff only by controlled authority. | seat_allocation; programme_entitlement; EP-02/03/09. |
| L3L-54 — Accept sponsored invitation | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Separate B2B account and email; no transfer of B2C history. | invitation; sponsored account/seat; EP-01/02/03. |
| L3L-55 — Grant complimentary access | F=C; SA=✓; OP=C; OO=—; OA=—; OC=—; L=— | Delegated policy limits, reason and validity. | complimentary programme_entitlement; EP-03/09. |
| L3M-56 — Grant administrative override | F=C; SA=C; OP=—; OO=—; OA=—; OC=—; L=— | Scoped, justified, time-bound and audited. | exception evidence; protected action; EP-08/09. |
| L3M-57 — Suspend or revoke programme access | F=C; SA=✓; OP=C; OO=C; OA=C; OC=—; L=— | Platform authority and organisation seat withdrawal are distinct processes; suspension is not removal or a credit event. | programme_entitlement; suspension/seat action; EP-02/03/09. |
| L3M-58 — Restore suspended access | F=C; SA=C; OP=C; OO=C; OA=C; OC=—; L=— | Authorised organisation owner/admin or Quintuple through controlled support, within scope and with recorded action. | programme_entitlement; restoration action; EP-02/03/09. |
| L3M-59 — View own entitlement status | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Programme and access status. | own programme_entitlement status; EP-01/03. |

## 2. Cross-boundary design rules and negative cases

| Boundary | Design obligation | Candidate verification — not executed |
|---|---|---|
| Actor and roles | Authenticate human/persona/service and independently verify current account, role assignment, action, purpose and organisation where applicable; a client claim or prior decision is not current authority. | Reuse pooled connection or async job after revocation; forge a role or organisation; reject affected protected access. |
| Scoped sponsor reports | Use the actual approved reporting action, current organisation and separately approved fields/purposes. D-526 L3J-26 preserves owner/admin permitted, coordinator conditional, learner no grant under that action. | Request private chats, raw answers or another organisation's learners through report/export; deny absent separately applicable authority. |
| Entitlement administration | D-526 L3I-17 sets the source management cells; separately apply specific activation, allocation, suspension/removal or restoration action and all other conditions. | General Super Admin management authority must not bypass L3L-52's separately conditional activation, delegated limits or verified-payment check. |
| Evidence and object files | Assigned assessor's action, learner own access and approved faculty escalation are distinct. A submission/object identifier or database row is not permission to fetch the file. | Faculty without current assessor assignment, self-assessor, sponsor or unrelated object path tries to read/decide; enforce independently at each boundary. |
| Privileged and audit | Review administrative, migration, owner, superuser, `BYPASSRLS`, support and maintenance paths, including recorded case-specific exception and stronger authentication where required. Ordinary roles cannot alter/delete audit history; traceable authorised correction and separately lawful disposal remain possible. | Owner/bypass service attempts protected read, persona edits own trace, expired exception is reused or audit reader requests private content; refuse absent independently authorised route. |
| Persona, tool and denial | Independently authorise task, recipient, tool, purpose and data; preserve every actual denied persona request via Nex/Masterpod to Founder. Missing required check or trace blocks affected work absent separately approved alternative. | Handoff inherits sender privilege, tool acts after revocation, or required trace store fails: block affected action; outage is not automatically an actual denial, but none may be suppressed. |
| Paid start, version and expiry | Access, preview, payment, activation, programme start, progress, human decision and certificate are separate facts. Preserve enrolled version unless approved transition/correction. | Paid FDE learner without verified full AG completion requests third lesson; approved preview remains separately governed. Revoked entitlement stops affected dependent access without automatically revoking earned certificate. |
| Consent, lifecycle and disclosure | Scope actual fields and lawful purpose, correct and dispose only under separately authorised rules and qualified review. Storage/file/provider terms and India learner-data target remain relevant. | User disables optional personalisation but required assessment/trace persists; an address changes before queued message send; resolve authorised recipient at send time. |

## 3. Non-matrix resources and unresolved mapping

The 59 rows are the chosen Identity action matrix, not all Academy operations. Separately design scoped persona tasks and denial review, `actor_identity`, address proof, organisation verification evidence, object/audio access, progress corrections, finance attempts, FQP candidate/demonstration, support requests, incident/pause, `operation_receipt` and `dispatch_intent` using [[academy-level4-data-fields-lifecycle-bulk-batch|candidate data fields]], [[academy-level4-contract-lifecycle-decision-bulk-batch|contract/lifecycle batch]] and EP-01–12. A mapped resource name does not prove an existing table, grant, field permission or storage implementation. Resolve field-level sponsor output, policy/exception conditions, transaction/context boundaries, actual provider/file/tool controls, qualified privacy/legal retention and evidence of tests before operational use.

The previous batch's start-clock, invitation-time and other options remain **unselected**. Communications functional specifications and delivery contract are drafts, and onboarding is deferred. Prepare any necessary Founder decisions as a compact package with consequences, separate from expert review and implementation choices. No complete Level 4, passed checks, implemented controls or release is claimed.


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
