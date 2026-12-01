---
title: "Academy — Identity, Recovery and Role Context Operation Contracts"
version: "0.1"
status: draft
---

# Identity, recovery and scoped authority — 25 operation contracts

**Working approval:** [[academy-identity-operation-contract-approval-v1.0|D-621]] approves this batch at its stated working scope; provider, proof, timing and verification choices remain open.

Following [[academy-persona-support-operation-contract-approval-v1.0|D-620]], these 25 logical operations refine [[academy-auth-detail-batch-v0.1|the focused Auth working design]] and [[academy-application-operations-identity-v0.1|identity operation candidates]]. The locked [[academy-authorization-architecture-v1.6|authorisation architecture]], [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0|D-558]] and later controlled amendments prevail. No screen, onboarding field, identity provider, wire protocol, physical schema, role grant or development is approved by this draft.

## Shared identity and operation boundary

A person’s B2C account and each sponsored B2B account remain separate with different associated addresses; no records or progress automatically merge or transfer. An account has at most two associated addresses and at most one active/default. Address association, proof, verification, secure session, organisation relationship, template assignment and entitlement are distinct facts. Address/domain knowledge, possession of an object ID or a client-supplied actor/role is not proof of identity or permission. Protect address enumeration and do not log raw challenge tokens.

For each operation resolve current user/service identity and authoritative account/organisation context, actual action/purpose and relevant policy/approval. A same-scope operation identity and fingerprint may resolve a committed result after current authority is checked; changed payload conflicts. Atomically protect local changes and recoverable local intents where applicable, but a provider message is a separate effect and never proves delivery or user proof. Technical unavailability, missing context and actual denial are distinct, yet none permits a protected operation. Every actual persona denial remains denied and is routed via Nex to Founder.

The approved directions include an unused secondary losing verification after 30 days, an in-app reminder five days before expiry and a 15-day post-expiry renewal route, but precise qualifying events, endpoints, trusted clock and proof lifetimes are open. Do not fabricate them. Recovery via a verified unexpired B when A is inaccessible is a narrow exception; no support override is assumed when neither eligible address is accessible. Legal basis, retention, provider, session mechanics and real-world staffing remain separately governed. All probes below are synthetic and unexecuted.

## A12-01 — `CreateDirectAccount`

**Working source:** [[academy-auth-detail-accounts-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Requested direct account and proposed address reference; any existing authenticated context is independently resolved.
- **Trusted guard:** Check applicable identity policy, address association and concurrency without revealing another account’s existence. A claimed address is not verified.
- **Result and evidence:** Create a distinct B2C account/association only under approved conditions and record verification as a separate factual state.
- **Conflict, failure and recovery:** A duplicate established association or ambiguous pending reservation cannot create a conflicting account; do not merge another account’s history.
- **Synthetic probe — unexecuted:** A person with a sponsored account requests a direct account: the same associated email cannot establish both accounts.
- **Remaining gate:** Pending/never-verified reservation, proof method, identity provider and deletion rules remain open.

## A12-02 — `EstablishSponsoredAccount`

**Working source:** [[academy-auth-detail-accounts-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth / Organisations.

- **Request facts:** Valid sponsored invitation reference and proposed distinct B2B account/address, with actor and organisation resolved independently.
- **Trusted guard:** Check invitation recipient and eligibility, organisation relationship and address association; a personal account or email domain alone is not sponsored membership.
- **Result and evidence:** Create or bind the permitted B2B account within the approved invitation flow; preserve distinct organisation and account lineage without transfer of personal history.
- **Conflict, failure and recovery:** At or after invitation expiry the acceptance cannot commit; existing account association gives only a safe new-address-needed response.
- **Synthetic probe — unexecuted:** Same person belongs to two organisations: separate accounts and different associated addresses remain necessary.
- **Remaining gate:** Account creation/acceptance atomicity, association proof and pending-address policy remain open.

## A12-03 — `IssuePrimaryVerification`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Account/primary address association reference, verification purpose and operation identity.
- **Trusted guard:** Check the eligible request and exact current challenge version, rate/security policy where approved, and destination without exposing unrelated account existence.
- **Result and evidence:** Record a bounded verification challenge and independently dispatch its notice; dispatch is not verification.
- **Conflict, failure and recovery:** A lost or unknown delivery outcome is reconciled under the chosen delivery contract; a superseded challenge cannot become current by arriving late.
- **Synthetic probe — unexecuted:** A challenge is queued but no proof is submitted: the primary remains unverified.
- **Remaining gate:** Provider, challenge lifetime, abuse controls and delivery behaviour remain open.

## A12-04 — `ConfirmPrimaryVerification`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Specific primary association and current challenge proof; requester identity and challenge version resolved by the owner.
- **Trusted guard:** Validate the exact current challenge and eligibility, and prevent reuse against another association. Never place the proof or raw token in broad logs.
- **Result and evidence:** Record the factual primary verification and its evidence separately from membership, entitlement and any later secondary proof.
- **Conflict, failure and recovery:** Expired, superseded, invalid or unknown proof does not verify an address; provide a safe response without account enumeration.
- **Synthetic probe — unexecuted:** Challenge A is replaced by B: a late proof for A cannot verify the current challenge.
- **Remaining gate:** Proof type, token lifetime, privacy-safe messages and authentication mechanism remain open.

## A12-05 — `RequestSecondaryAddition`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Authenticated secure session, account, current active A and requested secondary-addition operation reference.
- **Trusted guard:** Check account capacity, current active A, applicable organisation approval pathway and requester authority; maintain privacy-safe address checks.
- **Result and evidence:** Begin the A-verification step and create a bounded request state; do not mark B associated/verified from the request alone.
- **Conflict, failure and recovery:** No secure session, no eligible active A or uncertain capacity means hold/reject; exact pending reservation is not invented.
- **Synthetic probe — unexecuted:** User requests B addition but has not proved A for this addition: no B verification challenge is issued yet.
- **Remaining gate:** Session controls, pending reservation, B2B approval timing and proof method remain open.

## A12-06 — `ProveActiveAddressForAddition`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Secondary-addition request, current active A and the proof supplied in response to the A challenge.
- **Trusted guard:** Verify the proof belongs to the current A challenge and active association; A’s prior verification alone is not the new proof for this step.
- **Result and evidence:** Record the qualifying A proof for this specific addition request; B addition and B’s own proof remain separate.
- **Conflict, failure and recovery:** Expired or replaced challenge, changed active address or untrusted proof cannot authorise B; do not disclose another account.
- **Synthetic probe — unexecuted:** A was previously verified but the user has not entered the new A code: B is not added.
- **Remaining gate:** Challenge expiry, precise proof semantics and simultaneous active-address change remain open.

## A12-07 — `ApproveSponsoredSecondary`

**Working source:** [[academy-auth-detail-roles-delegation-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Organisations / authorised organisation actor.

- **Request facts:** Sponsored account, exact proposed secondary-addition request and recorded organisation policy/approval decision.
- **Trusted guard:** Verify the organisation Owner’s authority or controlled delegation and applicable B2B policy; email domain is not proof of ownership or approval.
- **Result and evidence:** Record approval or factual pending/declined status for the exact sponsored account/request; valid existing approval can support routine re-verification where applicable.
- **Conflict, failure and recovery:** Unapproved addition cannot proceed as verified B; approval itself is not B’s verification or access to unrelated personal accounts.
- **Synthetic probe — unexecuted:** Organisation approval is pending despite successful A proof: do not treat B2B addition as fully authorised.
- **Remaining gate:** Delegation scope, approval evidence and withdrawal/only-address handling remain open.

## A12-08 — `IssueSecondaryVerification`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Approved secondary-addition request, proposed B association/address reference and operation identity.
- **Trusted guard:** Confirm current request, successful A proof, applicable organisation approval, capacity and address eligibility before issuing B’s own challenge.
- **Result and evidence:** Create B-specific challenge and record dispatch intent; sending or delivery does not verify B.
- **Conflict, failure and recovery:** A missing A proof, revoked required approval or address conflict blocks challenge/association as applicable; avoid exposing private account existence.
- **Synthetic probe — unexecuted:** Organisation withdraws required approval before challenge issuance: no usable B challenge is issued.
- **Remaining gate:** Pending claim semantics, challenge validity and provider delivery remain open.

## A12-09 — `ConfirmSecondaryVerification`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Exact B association/challenge version and user-provided proof, with the relevant addition or renewal request.
- **Trusted guard:** Validate B’s own current proof, prior A step where applicable and current B2B approval; never treat A’s proof or delivery as B proof.
- **Result and evidence:** Record B verification against the correct association and qualifying time evidence; normal active/default address remains separately controlled.
- **Conflict, failure and recovery:** Superseded/expired proof, revoked approval or conflicting association cannot establish verification; reconcile concurrent changes.
- **Synthetic probe — unexecuted:** A proof exists but B code was never submitted: B remains unverified.
- **Remaining gate:** Proof, clock precision, correlation and delivery mechanics remain open.

## A12-10 — `RecordAddressQualifyingUse`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Account, associated address, supported qualifying event reference and trustworthy event time.
- **Trusted guard:** Verify that the event is a recognised sign-in, recovery or other approved verification action for that address and current account; precise event catalogue remains open.
- **Result and evidence:** Record attributable last qualifying use without silently re-verifying an expired address or conflating the active address with the inactive secondary.
- **Conflict, failure and recovery:** An unknown event type or untrusted timestamp cannot reset the 30-day clock by assumption. Conflicting late events require version/time reconciliation.
- **Synthetic probe — unexecuted:** A notification was sent to B but B was not used: delivery alone does not reset B’s inactivity.
- **Remaining gate:** Exact qualifying events, trusted clock, precision and late-event handling remain open.

## A12-11 — `MaintainSecondaryExpiryReminder`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth / Communications.

- **Request facts:** Secondary verification/version and known last qualifying use/expiry; authenticated display recipient.
- **Trusted guard:** Apply the approved in-app reminder five days before expiry, retained until re-verification, based on current eligible verification and applicable time rules.
- **Result and evidence:** Show only the current relevant reminder to the account holder; verify current status at each display rather than treating a queued notice as permanent.
- **Conflict, failure and recovery:** If B was reverified or is no longer the relevant secondary, suppress the stale reminder; missing time/rule evidence cannot produce an invented expiry.
- **Synthetic probe — unexecuted:** B is reverified while an old reminder waits: do not display the superseded reminder.
- **Remaining gate:** Calculation precision, accessibility and exact event/scheduling rules remain open.

## A12-12 — `ExpireUnusedSecondary`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Secondary association, verified state, last qualifying use and current trusted decision evidence.
- **Trusted guard:** Apply the approved direction that an unused secondary loses verification after 30 days; do not invent unresolved exact boundary, qualifying events or time precision.
- **Result and evidence:** Record factual expiry and create applicable in-app/active-address notice intent; expiry is separate from removal of the address association.
- **Conflict, failure and recovery:** An expired B cannot recover the account until reverified. If the exact boundary or source time is uncertain, hold the disputed change for authorised policy determination.
- **Synthetic probe — unexecuted:** B becomes expired: the address can remain associated but is not a verified recovery route.
- **Remaining gate:** Boundary, event catalogue, trustworthy time and notification delivery remain open.

## A12-13 — `RequestSecondaryRenewalDuringGrace`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Previously verified B, account/association reference and requested renewal within the applicable post-expiry period.
- **Trusted guard:** Check the approved 15-day post-expiry renewal route, current B2B approval where applicable and the exact existing eligibility evidence; exact endpoint remains unresolved.
- **Result and evidence:** If eligible, issue a B-specific renewal verification to B; the grace period renews verification and does not extend its expired verified status.
- **Conflict, failure and recovery:** If boundary or approval is indeterminate, hold for policy determination. Sending the renewal does not verify B or authorise recovery.
- **Synthetic probe — unexecuted:** Expired B receives a direct renewal challenge during its eligible period: B remains unverified until its own proof succeeds.
- **Remaining gate:** Exact 15-day endpoint, notice, proof and trusted time remain open.

## A12-14 — `RequestSecondaryRenewalAfterGrace`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Expired B association and request outside the applicable post-expiry renewal route.
- **Trusted guard:** Verify through active A first under the approved process before B can be reverified; retain B2B approval requirements without demanding a new approval when the existing one is valid.
- **Result and evidence:** Record A proof and then issue B-specific re-verification under current conditions; no status changes on dispatch alone.
- **Conflict, failure and recovery:** If A is inaccessible and no eligible verified recovery address exists, route to relevant email provider or organisation; do not invent a support override.
- **Synthetic probe — unexecuted:** After the renewal period, request B verification without A proof: no B verification is established.
- **Remaining gate:** Exact boundary, A proof, recovery alternatives and active/only-address handling remain open.

## A12-15 — `SwitchActiveVerifiedAddress`

**Working source:** [[academy-auth-detail-address-lifecycle-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Authenticated secure session, account and currently verified associated target address, with operation identity.
- **Trusted guard:** Verify current session, target verification/association and applicable B2B approval. Ordinary switching between verified addresses requires no new code every time.
- **Result and evidence:** Atomically set at most one active/default address, record the change and apply secondary inactivity tracking to the now-inactive address using its last qualifying use.
- **Conflict, failure and recovery:** An expired/unverified or unassociated target cannot become active through this path; a stale concurrent switch is reconciled without two active defaults.
- **Synthetic probe — unexecuted:** User switches to verified B: B is active and A becomes inactive; no code is demanded solely for the ordinary switch.
- **Remaining gate:** Session security/inactivity timing, switch conflicts and precise qualifying use remain open.

## A12-16 — `RecoverThroughVerifiedSecondary`

**Working source:** [[academy-auth-detail-recovery-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Privacy-safe recovery request, associated B and recovery-proof reference; no claimed address is trusted as identity.
- **Trusted guard:** When active A is inaccessible, verify B is already associated, verified and unexpired and that its recovery proof meets the applicable policy.
- **Result and evidence:** On valid proof, establish the later-approved secure recovery session and permit B to become active; delivery of the code is not proof.
- **Conflict, failure and recovery:** Expired or unavailable B cannot recover. If neither eligible address is accessible, direct to the provider/organisation without inventing a bypass.
- **Synthetic probe — unexecuted:** An expired B submits a recovery request: no recovery session is granted from that address.
- **Remaining gate:** Recovery proof, session method, abuse handling and exact time boundaries remain open.

## A12-17 — `RemoveFormerActiveAfterRecovery`

**Working source:** [[academy-auth-detail-recovery-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Recovered account/secure session, formerly active A, current B, extra verification proof through B and operation identity.
- **Trusted guard:** Confirm the secure session, additional B verification and authority for this exact removal; preserve at least the applicable reachable/recovery safeguards.
- **Result and evidence:** Record attributable disassociation or removal of A without transferring its old account data; actual address release remains a separately controlled decision.
- **Conflict, failure and recovery:** Recovery through B alone is not the extra proof needed to remove A. Missing proof or unresolved last-address case prevents an unsafe change.
- **Synthetic probe — unexecuted:** Account recovered through B but no additional B verification: removing A is not committed.
- **Remaining gate:** Verification method, active/only-address withdrawal, retention and release policy remain open.

## A12-18 — `AddReplacementAddressAfterRecovery`

**Working source:** [[academy-auth-detail-recovery-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth / Organisations.

- **Request facts:** Recovered secure account, current active B and proposed replacement C, with a separate addition operation identity.
- **Trusted guard:** Apply the normal active-address proof, target-specific C verification, capacity and applicable sponsored organisation approval rules; treat B as the current active address.
- **Result and evidence:** Create a distinct C verification sequence and preserve A’s release/association history separately; no previous data is transferred by using an address.
- **Conflict, failure and recovery:** If A still occupies the second slot or required proof/approval is missing, do not exceed two associated addresses or assume C is verified.
- **Synthetic probe — unexecuted:** Recovered account still has both A and B associated: C cannot silently become a third associated address.
- **Remaining gate:** Controlled release, proof sequence, pending reservation and sponsored approval remain open.

## A12-19 — `WithdrawSponsoredSecondaryApproval`

**Working source:** [[academy-auth-detail-recovery-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Organisations / Auth.

- **Request facts:** Sponsored account, exact secondary association, authorised organisation decision and reason/evidence reference.
- **Trusted guard:** Verify current organisation authority and that the decision concerns that sponsored account and approved secondary; do not treat domain ownership as authority.
- **Result and evidence:** Record approval withdrawal, notify the learner under approved communications and prevent future use of that address for the sponsored account.
- **Conflict, failure and recovery:** An active or only accessible address needs the separately designed fair/secure process; do not silently grant access to another account or erase earned-certificate rights.
- **Synthetic probe — unexecuted:** Organisation withdraws B approval: a later B renewal cannot rely on the revoked approval.
- **Remaining gate:** Active/only-accessible address procedure, notice delivery, lawful handling and recovery remain open.

## A12-20 — `ReleaseDisassociatedAddress`

**Working source:** [[academy-auth-detail-accounts-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth / privacy owner.

- **Request facts:** Exact address association, authorised release decision and required policy/retention/hold evidence.
- **Trusted guard:** Verify disassociation, applicable controlled release process and any qualified legal/privacy requirements; address possession is not access to former records.
- **Result and evidence:** Record actual release and appropriate evidence; any later use must be for a new account with no automatic transfer of prior history or access.
- **Conflict, failure and recovery:** Do not assume deletion or release is immediate; pending rights/hold or unresolved association is handled through the authorised process.
- **Synthetic probe — unexecuted:** A released address is later verified for a new account: no old learner history is inherited.
- **Remaining gate:** Release timing, uniqueness interaction, data retention and lawful rights remain open.

## A12-21 — `EstablishSecureSession`

**Working source:** [[academy-auth-detail-policy-evaluation-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Specific authenticated proof and intended account context, with required trusted session evidence.
- **Trusted guard:** Validate the selected identity/authentication mechanism once approved, current account status and applicable high-risk authentication; a client-supplied account/role is only a hint.
- **Result and evidence:** Issue or confirm a secure session bound to authenticated identity and permitted context, without implying a programme entitlement or all roles.
- **Conflict, failure and recovery:** Unknown proof, account or required policy cannot create a protected session; hide account existence in unauthorised responses.
- **Synthetic probe — unexecuted:** Knowing an email address without valid proof does not establish the account session.
- **Remaining gate:** Identity provider, session lifetime/inactivity and strong-auth implementation remain open.

## A12-22 — `RevokeOrEndSession`

**Working source:** [[academy-auth-detail-policy-evaluation-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth.

- **Request facts:** Authenticated session/account, authorised sign-out or revocation request and operation identity.
- **Trusted guard:** Check who may end the specific session and whether a privileged or recovery decision needs additional authority/evidence.
- **Result and evidence:** Record the factual session revocation or end; subsequent protected operations must use current valid session and policy.
- **Conflict, failure and recovery:** Queued work rechecks actor/authority at execution. A revocation cannot recall already downloaded data or assume immediate revocation of a previously issued bearer link.
- **Synthetic probe — unexecuted:** A revoked session retries a protected read: the old session cannot authorise the new read.
- **Remaining gate:** Token/session invalidation latency, queued work policy and file-link revocation remain open.

## A12-23 — `AssignApprovedRoleTemplate`

**Working source:** [[academy-auth-detail-roles-delegation-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth / authorised human assigner.

- **Request facts:** Target subject, approved template/version, explicit scope and attributable human assignment decision.
- **Trusted guard:** Check current human delegator authority, target relationship, applicable conditions and strong authentication for privileged actions; persona recommendation is not assignment.
- **Result and evidence:** Record scoped assignment and its approved standard policies/dependencies, subject to current restrictions; preserve assigner and evidence.
- **Conflict, failure and recovery:** Founder-only appointments stay Founder-only; a reporting line or role title cannot self-grant another role or private data.
- **Synthetic probe — unexecuted:** Persona recommends a Super Admin assignment but Founder has not acted: no grant is created.
- **Remaining gate:** Delegation catalogue, template rollout, strong-auth and audit implementation remain open.

## A12-24 — `RevokeScopedRoleAssignment`

**Working source:** [[academy-auth-detail-roles-delegation-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth / authorised human assigner.

- **Request facts:** Exact subject, role/template assignment, scope, decision/evidence and operation identity.
- **Trusted guard:** Verify the actor may revoke this specific assignment under the controlled matrix and current scope; distinguish Founder-only and delegated actions.
- **Result and evidence:** Record attributable revocation without silently deleting historical evidence or revoking unrelated grants; subsequent actions use current authority.
- **Conflict, failure and recovery:** Stale or unauthorised revocation cannot change another scope. Queued or replayed actions must not rely on the revoked grant.
- **Synthetic probe — unexecuted:** Organisation admin’s cohort scope is revoked before an export executes: the old grant cannot authorise that export.
- **Remaining gate:** Template version migration, revocation propagation and evidence retention remain open.

## A12-25 — `ResolveAndEvaluateWorkingContext`

**Working source:** [[academy-auth-detail-policy-evaluation-v0.1|Auth component]]; [[academy-authorization-architecture-v1.6|locked authorisation]]. **Logical owner:** Auth / resource owner.

- **Request facts:** Authenticated human or service/persona, requested account, action, resource, purpose and any untrusted context hint.
- **Trusted guard:** Resolve current role templates, relationships, scope, attributes, restrictions, entitlement, consent and required resource facts independently from trusted owners.
- **Result and evidence:** Return a minimised context-specific permit, actual denial, needs-context or unavailable result; enforce again at the database, file, worker or tool boundary.
- **Conflict, failure and recovery:** Default deny; explicit restriction overrides a grant, and a skill or reporting line alone does not confer permissions. Actual persona denials are routed via Nex to Founder; a failed check is distinct.
- **Synthetic probe — unexecuted:** Client asserts another organisation or an elevated role: no protected access or private existence detail follows.
- **Remaining gate:** Policy engine, trusted context propagation, reason taxonomy and independent enforcement remain open.

## Completion boundary

These 25 operations refine existing requirements; they are not a complete policy/requirement inventory, final legal decision, selected provider, implemented identity control or executed test. Finer source/operation coverage, security mechanisms, address-release policy, legal/privacy duties and proof of cross-account isolation still need completion. Mandatory independent human assessment and the separate Founder-led frontend/onboarding discussion remain. [[academy-tech-pmo-authoring-and-delivery-register-v0.1|The provisional Tech PMO register]] remains the status authority; explicit Founder approval of the completed Tech PMO precedes development in another chat and release is separate.
