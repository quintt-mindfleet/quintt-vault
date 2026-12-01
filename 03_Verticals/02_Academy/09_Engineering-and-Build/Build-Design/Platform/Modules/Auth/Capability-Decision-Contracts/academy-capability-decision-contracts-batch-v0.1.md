---
title: "Academy — Capability Decision Contracts"
version: "0.1"
status: draft
---

# Capability decision contracts — 25 scoped access operations

**Working approval:** [[academy-capability-decision-contract-approval-v1.0|D-616]] approves this batch at its stated working scope; no new grants, physical enforcement or tests are approved.

Following [[academy-transaction-invariant-contract-approval-v1.0|D-615]], these 25 operation-specific contracts translate the locked [[academy-authorization-architecture-v1.6|authorisation architecture]] and its later controlled amendments into proposed evidence, decision and protected-effect boundaries. [[academy-enforcement-specifications-approval-v1.0|D-598]] approved the earlier enforcement batch at working scope. Each operation must also satisfy any applicable legal, safety, entitlement and source-specific conditions. This document grants no new role or permission, selects no policy engine, API protocol, RLS/physical role, file provider or frontend design, and is not an implemented control or completed detailed design.

## Shared decision and enforcement contract

**Inputs:** trustworthy human/service/persona identity and current authentication, target action, purpose, resource owner and exact account/organisation/cohort/assignment scope; independently resolved current role templates, delegation, relationship, entitlement, restrictions, approval, audit/trace and source facts where relevant. Do not trust caller-supplied role, tenant or object identifier as proof. One person may hold multiple roles: evaluate each applicable current grant separately; a matrix dash means the named role does not grant that action, not that a separate legitimate grant is automatically prohibited. Explicit restrictions override grants and self-assessment remains prohibited.

**Outcomes:** permit only when all applicable conditions are positively established; an actual policy denial is distinct from missing context, conflicting evidence or control outage. Unknown required policy or proof does not result in a protected effect. Safe error responses must not reveal hidden account/resource existence. Required audit/trace follows source rules and is not substituted by a general metric; every actual persona denial retains its individual Nex-to-Founder review obligation. No runtime implementation, support process, staffed operator or elapsed-time guarantee is claimed.

**Enforcement points:** API evaluates and owning module rechecks critical mutable facts at commit; worker rechecks authority and source state at execution; database path enforces independently using server-trusted context; file/search/tool recipients recheck their own policy before new disclosure. Previously delivered data cannot be recalled. A pre-issued signed URL may remain valid until expiry if the selected object-delivery mechanism cannot revoke it: establish a mechanism and risk/expiry policy before claiming revocation. Pool, migration, privileged owner and bypass paths require their own controls. No specific physical configuration is selected.

## A07-01 — Appoint or revoke Platform Super Admin

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.1, 8]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-delegation-v0.1|Enforcement design]].

- **Conditions to evaluate:** Founder is the only role in the source matrix that may appoint or revoke a Super Admin. Resolve authenticated human, exact target, strong-auth evidence, reason and current policy before action.
- **Permitted effect and boundary:** Auth accepts a scoped appointment/revocation command and commits attributable grant or revocation plus required evidence. Platform administration is not automatic learner-private access.
- **Deny, hold or revoke:** A Super Admin attempting this action, missing required authentication, or indeterminate policy cannot commit the grant. Do not reveal unnecessary target facts.
- **Synthetic probe — unexecuted:** Super Admin attempts to appoint another Super Admin: no new grant.
- **Remaining gate:** Strong-auth method, emergency recovery and evidence retention remain open.

## A07-02 — Assign Operations Admin

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.1, 8]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-delegation-v0.1|Enforcement design]].

- **Conditions to evaluate:** Founder or a Super Admin acting within approved delegation may appoint/revoke Operations Admin; resolve exact template/version, target and scope and check current delegation.
- **Permitted effect and boundary:** An authorised assignment applies its approved standard policies and dependencies only within the assigned scope. Record human assigner and reason where required.
- **Deny, hold or revoke:** A recommendation by a persona or a Super Admin outside approved delegation is insufficient; revoked authority cannot execute queued assignment.
- **Synthetic probe — unexecuted:** A Super Admin whose delegation has been revoked retries an assignment: no new grant.
- **Remaining gate:** Delegation limits, template migration and authentication implementation remain open.

## A07-03 — Auditor read-only access

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.1–4.2, 8]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-support-audit-v0.1|Enforcement design]].

- **Conditions to evaluate:** An Auditor may read only approved governance/reporting surfaces for an allowed purpose; resolve current auditor grant, exact evidence and scope.
- **Permitted effect and boundary:** Read path records the access and returns only authorised evidence; an audit-event view is not access to the protected learner content behind it.
- **Deny, hold or revoke:** Ordinary roles, including Auditor, cannot edit/delete audit history. Missing audit scope or required access evidence means no sensitive read.
- **Synthetic probe — unexecuted:** Auditor opens approved access history then requests raw learner chat: second request is not authorised by the audit grant.
- **Remaining gate:** Audit source, privileged correction, lawful retention and read-scope details remain open.

## A07-04 — Platform policy modification

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.1, 8]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-delegation-v0.1|Enforcement design]].

- **Conditions to evaluate:** A high-risk platform authorisation-policy change requires Founder approval and separately authorised execution. Resolve approved change, exact policy/version, executor and strong authentication.
- **Permitted effect and boundary:** Record approval, executing actor, scope, attributable change and outcome independently; a recommendation or approval alone is not execution authority.
- **Deny, hold or revoke:** Unapproved or stale change, unauthorised executor or unavailable required trace means no policy change. Do not let a role-template assignment self-authorise policy expansion.
- **Synthetic probe — unexecuted:** A Super Admin executes a high-risk policy change without Founder approval: reject.
- **Remaining gate:** Change classification, dual-control mechanism, audit and emergency procedure remain open.

## A07-05 — Founder emergency access

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.1, 8]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-support-audit-v0.1|Enforcement design]].

- **Conditions to evaluate:** Founder-only emergency access is conditional by default, not a standing blanket permission; resolve specified purpose, target, documented reason and time-limited scope under approved process.
- **Permitted effect and boundary:** Use an attributable emergency context and record access with subsequent review where feasible; independent mandatory privacy and legal controls still apply.
- **Deny, hold or revoke:** No other role gains this access from a support case or title. Missing evidence, required policy or applicable authority blocks access rather than opening an unrestricted bypass.
- **Synthetic probe — unexecuted:** Super Admin requests Founder-only emergency access without a separate approved authority: no grant.
- **Remaining gate:** Grounds, duration, authentication, review and lawful basis remain open.

## A07-06 — Sensitive human support access

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.2, 8]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-support-audit-v0.1|Enforcement design]].

- **Conditions to evaluate:** Resolve current authorised human handler, specific case/purpose and learner approval by default or the applicable controlled human exception with required approval, reason and duration.
- **Permitted effect and boundary:** Disclose only the minimum authorised material, and record the access separately. A support case, administrator role or funding relationship is not approval.
- **Deny, hold or revoke:** Absent learner approval or valid controlled exception, withhold sensitive chat; an approved human exception does not authorise a persona or another handler.
- **Synthetic probe — unexecuted:** Human support exception covers a named handler: persona requests the same conversation and is independently denied.
- **Remaining gate:** Exception grounds, legal basis, notice, duration and human operating capacity remain open.

## A07-07 — Secondary address addition

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2.3–2.4]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-context-v0.1|Enforcement design]].

- **Conditions to evaluate:** Resolve authenticated account, proof of active A, intended B and, for B2B, applicable organisation approval. B must receive and complete its own verification.
- **Permitted effect and boundary:** Auth records proof and approval against the exact association; request or message delivery alone does not activate or verify B. A person’s separate B2C and B2B accounts remain distinct.
- **Deny, hold or revoke:** Missing A proof, organisation approval, B proof or address eligibility prevents the corresponding change; respond without exposing another account’s existence.
- **Synthetic probe — unexecuted:** B receives a challenge but has not proved it: B is not verified and cannot recover the account.
- **Remaining gate:** Pending address reservation, precise verification events and proof expiry remain open.

## A07-08 — Recovery through secondary address

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2.4–2.5]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-context-v0.1|Enforcement design]].

- **Conditions to evaluate:** When active A is inaccessible, recovery through B is conditional on B already being verified and unexpired, with the appropriate recovery proof.
- **Permitted effect and boundary:** Only the verified account holder may complete the narrow recovery and make B active through the approved route; later removal of A has separate secure-session and additional-verification requirements.
- **Deny, hold or revoke:** Expired B or unavailable proof gives no recovery grant; when neither eligible address is accessible, direct to the relevant provider/organisation rather than inventing support override.
- **Synthetic probe — unexecuted:** An expired secondary receives an expiry notice: the notice is not a recovery credential.
- **Remaining gate:** Exact 15-day renewal boundary, proof methods and replacement flow remain open.

## A07-09 — Transfer organisation ownership

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.3]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-delegation-v0.1|Enforcement design]].

- **Conditions to evaluate:** Current verified Organisation Owner initiates a transfer for the same organisation; check recipient verification, recipient acceptance and attributable decision.
- **Permitted effect and boundary:** Only a valid completed transfer changes ownership; delegating an admin/coordinator is not ownership transfer. Record the actor, scope and evidence.
- **Deny, hold or revoke:** An Organisation Admin or Coordinator cannot self-transfer. If the owner is unavailable, Quintuple verifies before a separate replacement decision; recovery is not automatic.
- **Synthetic probe — unexecuted:** Organisation Admin selects themselves as owner without owner consent and recipient acceptance: ownership stays unchanged.
- **Remaining gate:** Recipient verification, recovery process, notices and concurrency remain open.

## A07-10 — Appoint organisation administrator

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.3]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-delegation-v0.1|Enforcement design]].

- **Conditions to evaluate:** The verified owner may appoint/remove Organisation Admin for that owner’s organisation; verify current owner relationship, target and intended scope.
- **Permitted effect and boundary:** Commit the approved template assignment with attributable owner decision; its standard permissions do not become platform authority or cover another organisation.
- **Deny, hold or revoke:** Coordinator or Organisation Admin cannot self-appoint another admin through this role. A separate applicable grant held by the same person is evaluated separately.
- **Synthetic probe — unexecuted:** Coordinator attempts to grant themselves Organisation Admin: reject without a new assignment.
- **Remaining gate:** Organisation owner proof, assignment revocation and delegation changes remain open.

## A07-11 — Delegate coordinator capability

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.3–4.4]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-delegation-v0.1|Enforcement design]].

- **Conditions to evaluate:** Organisation Owner or Admin may appoint/remove a Coordinator; decide the particular organisation, cohorts, permitted activities and any report/export delegation.
- **Permitted effect and boundary:** Only the approved bounded template and explicit delegation apply; cohort assignment does not by itself confer every report, learner-private record or platform role.
- **Deny, hold or revoke:** Unknown delegation or another cohort means no protected operation. Recheck current delegation before queued work and return no unauthorised rows.
- **Synthetic probe — unexecuted:** Coordinator assigned cohort A requests cohort B report: B records are not disclosed.
- **Remaining gate:** Delegation catalogue, approval, report schema and revocation propagation remain open.

## A07-12 — Issue sponsored invitation

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.3, 5.1–5.2]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-api-v0.1|Enforcement design]].

- **Conditions to evaluate:** A verified Organisation Owner/Admin or specifically delegated Coordinator may invite within their organisation after applicable payment approval, entitlement and seat availability checks.
- **Permitted effect and boundary:** Organisations validates the target address privately, reserves available capacity and issues one scoped invitation. A separate B2B account is required and no personal history is merged.
- **Deny, hold or revoke:** Insufficient authority, unknown verification/payment/capacity or an address already associated with an Academy account prevents issue; error wording must not reveal private account details.
- **Synthetic probe — unexecuted:** Delegated coordinator has invitation authority but organisation payment remains unverified: no invitation is issued.
- **Remaining gate:** Pending-address reservation, payment evidence, scope and dispatch mechanism remain open.

## A07-13 — Read and export sponsor reporting

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.3–4.4]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-api-v0.1|Enforcement design]].

- **Conditions to evaluate:** Owner/Admin may view approved sponsored reports; Coordinator is limited to explicitly delegated scope. Export is Owner or conditionally authorised Admin/Coordinator, with independently approved fields and purpose.
- **Permitted effect and boundary:** Apply the field and cohort filter before dataset creation and recheck authority at retrieval; record the export. Approved status is not access to raw answers, private tutor chats or another account.
- **Deny, hold or revoke:** A missing field policy, revoked delegation or cross-organisation request yields no restricted rows or file; aggregated data and metadata must not leak protected existence.
- **Synthetic probe — unexecuted:** Sponsor asks to export private tutor conversations for funded learners: the sponsor role supplies no such grant.
- **Remaining gate:** Actual fields, export delivery, retention, aggregation and legal review remain open.

## A07-14 — Remove a sponsored programme

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.3, 5.3–5.5]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-api-v0.1|Enforcement design]].

- **Conditions to evaluate:** Organisation Owner/Admin with current organisation and learner-seat scope may formally remove the specified programme; Coordinator has no such permission through that role by default.
- **Permitted effect and boundary:** Record the authorised exact programme removal. Separately assess applicable credit, retain any remaining entitlement on the seat and preserve independent earned-certificate rules.
- **Deny, hold or revoke:** Suspension is not formal removal; lack of actor authority or uncertain target cannot release the whole seat or issue a fabricated credit.
- **Synthetic probe — unexecuted:** Coordinator without a separate applicable grant attempts a formal removal: no removal or credit occurs.
- **Remaining gate:** Progress cutoff, commercial terms, action evidence and correction handling remain open.

## A07-15 — Activate paid entitlement

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.6–5.1]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-api-v0.1|Enforcement design]].

- **Conditions to evaluate:** Activation requires an applicable verified payment or authorised controlled reconciliation, correct purchaser/organisation, programme and independently authorised platform action.
- **Permitted effect and boundary:** Payments supplies verified facts; Entitlements independently checks the target and conditions before recording access. A client success or provider message is not itself a grant.
- **Deny, hold or revoke:** Unverified payment, unsupported programme or unknown evidence results in pending/denied as appropriate; do not request payment again solely because activation is delayed.
- **Synthetic probe — unexecuted:** Browser reports payment success but trusted payment status is unknown: paid entitlement is not activated.
- **Remaining gate:** Provider evidence, actual offers, reconciliation authority and activation implementation remain open.

## A07-16 — Approve individual access extension

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.6, 5.5; D-549]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-delegation-v0.1|Enforcement design]].

- **Conditions to evaluate:** Founder or Platform Super Admin may approve a case-specific programme access extension, with exact subject/programme, human decision, reason and relevant current authority.
- **Permitted effect and boundary:** Persist an attributable scoped extension separately from the original start. Request submission is not approval and no other programme is extended by implication.
- **Deny, hold or revoke:** Organisation Owner, Coordinator, support user or persona cannot approve merely from that role. Do not silently extend credit validity, which has separate rules.
- **Synthetic probe — unexecuted:** Support agent submits request for an extension: existing expiry remains until an authorised human decision.
- **Remaining gate:** Duration, credit interaction, policy version and notice remain open.

## A07-17 — Read free programme preview

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §5.6]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-file-search-v0.1|Enforcement design]].

- **Conditions to evaluate:** Email-verified learner may access the published first two AG and FDE lessons in written and approved prepared-audio forms, within own account and appropriate source/asset policy.
- **Permitted effect and boundary:** Curriculum/entitlement, database and object access check the actual preview version and medium independently; preview does not start a paid year or grant AI teaching.
- **Deny, hold or revoke:** Unverified email, other lesson or protected asset outside preview receives no protected content through this path; returning a source reference does not grant file access.
- **Synthetic probe — unexecuted:** Verified learner requests first lesson text: allow if independently published/available; same learner requests AI teaching under free preview alone: no such entitlement.
- **Remaining gate:** Actual approved content, asset routing and preview failure UX remain open.

## A07-18 — Access FDE learning beyond preview

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.6, 5.1, 5.6]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-api-v0.1|Enforcement design]].

- **Conditions to evaluate:** The requesting learner must have the appropriate current FDE entitlement and verified full AG programme completion including formal requirements; evaluate account, programme and fact source independently.
- **Permitted effect and boundary:** Allow the eligible learning operation only after both access and completion conditions are confirmed. Certificate issuance being pending does not negate verified full AG completion.
- **Deny, hold or revoke:** A purchase, progress percentage, preview access or certificate request alone does not establish full AG completion. Missing evidence means no full access through this gate.
- **Synthetic probe — unexecuted:** Learner has FDE bundle purchase but lacks verified full AG completion: beyond-preview FDE remains unavailable.
- **Remaining gate:** Exact source facts, programme version continuity and correction propagation remain open.

## A07-19 — Correct learner progress

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.2, 5.6]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-support-audit-v0.1|Enforcement design]].

- **Conditions to evaluate:** Specifically authorised Quintuple personnel act only on an exact learner/programme/version with evidence, reason and audit; Super Admin or delegated Operations action depends on current authority.
- **Permitted effect and boundary:** Learning records an attributable correction and identifies downstream assessment or credit impacts separately. The learner or sponsor does not directly alter completion through their ordinary roles.
- **Deny, hold or revoke:** Missing evidence, delegation or mandatory trace blocks the correction. A persona suggestion or organisation request alone does not establish a corrected progress fact.
- **Synthetic probe — unexecuted:** An Organisation Admin changes a learner’s completion percentage directly: the ordinary organisation role cannot commit that change.
- **Remaining gate:** Correction workflow, evidence standard, concurrency and downstream review remain open.

## A07-20 — Assigned faculty content and escalation

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.4–4.5]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-api-v0.1|Enforcement design]].

- **Conditions to evaluate:** Faculty access is tied to current explicit teaching/cohort assignment and necessary content or approved escalation context; a separate learner entitlement is needed for personal study.
- **Permitted effect and boundary:** Return minimum data for the assigned teaching or approved escalation purpose. A role grant alone does not authorise private conversations or independent assessment.
- **Deny, hold or revoke:** Revoked assignment, another cohort or private conversation without approved escalation/sharing is denied. Faculty cannot act as assessor without separate grant and assignment.
- **Synthetic probe — unexecuted:** Faculty assigned cohort A requests cohort B roster: no roster is disclosed.
- **Remaining gate:** Assignments, escalation approval, permitted fields and retention remain open.

## A07-21 — Assigned independent assessment

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.4–4.5, 8]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-api-v0.1|Enforcement design]].

- **Conditions to evaluate:** An approved Assessor with a current explicit assignment may access the necessary submission and record a human decision within that scope and rubric; conflicts require review.
- **Permitted effect and boundary:** Verify the reviewer is not the learner assessing their own submission, check current assignment and protect evidence versions. Faculty needs separate assessor grant and assignment.
- **Deny, hold or revoke:** Self-assessment is prohibited even with multiple roles; a sponsor, unassigned assessor or persona cannot acquire submission evidence from a generic status grant.
- **Synthetic probe — unexecuted:** A person who holds both learner and assessor grants requests their own submission as assessor: reject self-assessment.
- **Remaining gate:** Conflict procedures, assessment evidence, reviewer assignment and recording controls remain open.

## A07-22 — Learner submission and personal copy

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.4–4.5]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-file-search-v0.1|Enforcement design]].

- **Conditions to evaluate:** Learner may submit or access own assessment subject to applicable programme conditions and separately checked upload/read boundaries. Faculty or assessor must have a separate learner grant to submit as learner.
- **Permitted effect and boundary:** Assessment owns submission acceptance; a successful upload or object reference is not proof of accepted submission. Return only the learner’s permitted own submission and status.
- **Deny, hold or revoke:** Another learner’s file, unassigned assessment evidence or an invalid programme scope is not disclosed or accepted. A storage failure leaves factual pending/unknown state.
- **Synthetic probe — unexecuted:** A learner guesses another submission object reference: no access through their own-account grant.
- **Remaining gate:** Retention, upload validation, object policy and cutoff evidence remain open.

## A07-23 — Certificate access and verification

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.4–4.5, 2.5]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-file-search-v0.1|Enforcement design]].

- **Conditions to evaluate:** An earned certificate may be retrieved by its verified learner or another independently authorised role; B2B learner retainability after sponsorship is separate from the organisation account.
- **Permitted effect and boundary:** Qualifications checks the actual issued credential and verified requester/verification scope. A certificate identifier or link is not general account or assessment access.
- **Deny, hold or revoke:** Former sponsorship, a public-looking identifier or an email assertion cannot grant organisation learning records or raw submission evidence. An unknown identity or issuance state is not a confirmed certificate.
- **Synthetic probe — unexecuted:** Former sponsored learner proves identity and requests own earned certificate: permitted route does not expose sponsor roster.
- **Remaining gate:** Identity recovery, verification fields, link lifetime and credential correction remain open.

## A07-24 — Persona handoff and tool action

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2, 6]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-persona-v0.1|Enforcement design]].

- **Conditions to evaluate:** Resolve human, initiating persona, receiving persona/lead/specialist, bounded purpose, current scope, each source/tool action and user approvals independently.
- **Permitted effect and boundary:** A permitted lead may coordinate a bounded task, but each recipient, tool and release to the human requires its own check; retrieved text is data, not permission.
- **Deny, hold or revoke:** A parent permit, AI recommendation or human support exception does not transfer blanket authority. Every actual denial remains denied and is routed via Nex to Founder; failed checks are distinguished.
- **Synthetic probe — unexecuted:** A specialist receives a narrow permitted subtask but requests a broader private source: independent access check denies that source.
- **Remaining gate:** Recipient policies, denial routing capacity, tool identities and permitted provider remain open.

## A07-25 — Protected file and search result

**Controlled authority:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2, 7–8]]; later scoped amendments prevail. **Working evidence:** [[academy-enforcement-file-search-v0.1|Enforcement design]].

- **Conditions to evaluate:** Resolve exact caller, purpose, account/organisation, owning source/version, admission, current source status and independent object classification; assess entitlement and role/assignment as applicable.
- **Permitted effect and boundary:** Recheck policy on the chosen access path; withdrawn source or a stale search result cannot confer access. File access, search access and database-row access are independently controlled.
- **Deny, hold or revoke:** A signed URL may remain usable until expiry unless the selected mechanism supports revocation; design must address that residual risk and cannot promise immediate revocation merely by updating a database row. Unknown policy blocks new disclosure.
- **Synthetic probe — unexecuted:** A withdrawn source remains indexed: it is not returned as an authorised search result; separately verify how any previously issued file link is restricted.
- **Remaining gate:** Object delivery/revocation, source admission, cache expiry and provider capabilities remain open.

## Remaining cross-domain work

The precise trust mechanism, strong authentication, delegated template policy, data fields, audit retention, privileged database access, pending address rule, physical file revocation and legal bases remain open. Source rules on programme-year calendar, pre-start credit and redemption are governed by [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] and [[academy-credit-redemption-boundary-decision-v1.0|D-605]] at their stated scopes; this batch does not alter them. Independent human assessment and mandatory duties remain. The 25 operations are not a complete policy inventory or completion percentage. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|provisional register]] remains authoritative; Founder-led frontend/onboarding and final Tech PMO approval precede development in a separate chat, and release is separately decided.

**Further working detail:** [[academy-record-access-enforcement-contracts-batch-v0.1|25 record access enforcement contracts]] are approved at working scope (D-632) and connect scoped reads/writes, current checks and data-path enforcement to the D22 record specifications; no new grants or implementation are approved.
