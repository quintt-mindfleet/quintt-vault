---
title: "Academy — API Interaction Contracts"
version: "0.1"
status: draft
---

# API interactions — 25 request and response contracts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-api-interaction-contracts-approval-v1.0|D-626]] approves this batch at its stated working scope; protocol, implementation and verification remain open.

Following [[academy-operational-evidence-signals-approval-v1.0|D-625]], these proposed logical interactions refine the [[academy-build-api-operation-envelope-matrix-v0.1|API operation envelope]], [[academy-integration-api-contracts-v0.1|cross-module API boundary]] and the existing domain contracts. They specify consumer-visible facts and owner responsibilities, not endpoint routes, HTTP codes, an OpenAPI schema, selected framework, new permission, product tests or development authorisation. Under D-606 the API is initially inside Platform `apps/api`; later extraction needs a deliberate decision. Controlled decisions and independent domain checks prevail.

**Further working detail:** [[academy-logical-api-message-contracts-batch-v0.1|25 logical API message contracts]] are approved at working scope (D-637) and propose field shapes and validation without selecting a wire protocol or authorising implementation.

## Common request and response envelope — working proposal

A request carries operation-specific references and requested purpose; a server independently authenticates actor and resolves current account, organisation, relationship, role, resource, consent and permitted action. Client-supplied identity, scope, price, time, result or file link is a claim, never proof. A correlation reference identifies an interaction; it is not a permission, a durable business result or an idempotency key. Proposed mutations carry a scoped operation/idempotency identity bound to actor, operation, scope and payload fingerprint; replay of the same intent is reconciled with the original authorised outcome, changed intent conflicts, and lookup of any stored result needs **current** permission. Exact key scope, retention, concurrency and protocol remain open.

Responses expose only the minimum supported factual outcome for the current requester, with meaningful separation of `confirmed` local effect, pending, denied, needs-context, unavailable and uncertain as applicable; conflict is a logical condition, not a selected wire code. An accepted queue, provider acceptance, upload, suggestion or request is not a completed external/business effect. An unavailable policy or required trace blocks affected work, but is not an actual denial. Avoid resource enumeration; retain sensitive reasons and protected references only in appropriately authorised stores. External provider and file effects are outside a local database transaction. On timeout, reconcile before unsafe repeat. No response field below overrides applicable disclosure, consent or legal restrictions.

## X17-01 — Select account context

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Auth.

- **Minimum request (logical):** `account_ref`, requested `purpose`; authenticated identity is server-derived.
- **Authorised response (logical):** On permitted selection return scoped `context_ref` and `account_category`; otherwise safe `needs_context`, `denied` or `unavailable` without other-account details.
- **Server-side authority and invariants:** Verify the account belongs to the actor and current relationship is valid; context selection does not merge B2C/B2B histories or create a role.
- **Conflict, uncertainty and recovery:** Revocation or stale selection makes later protected use re-evaluate context; a cached response is not authority.
- **Candidate verification — unexecuted:** An actor selects a sponsored account and then loses its relationship: a later protected read cannot use the old context as a grant.
- **Remaining interface or policy gate:** Session binding, context expiry and accessible account selection remain open.

## X17-02 — Start address verification

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Auth.

- **Minimum request (logical):** `account_ref`, proposed `address` and address role; operation identity for retries.
- **Authorised response (logical):** Return a minimal verification state and opaque flow reference if allowed; dispatch or provider acceptance is not proof of address verification.
- **Server-side authority and invariants:** Check current actor/account and A-first, two-associated-address and uniqueness requirements without revealing another account’s address association.
- **Conflict, uncertainty and recovery:** Unknown send remains unknown; do not bind verified status from a delivery event or send unbounded duplicate challenges.
- **Candidate verification — unexecuted:** Delivery succeeds but no valid proof is returned: status is not verified.
- **Remaining interface or policy gate:** Proof method, address normalisation, pending reservation and retry/expiry rules remain open.

## X17-03 — Complete address proof

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Auth.

- **Minimum request (logical):** Opaque `flow_ref`, protected proof material and operation identity; proof material must not enter ordinary logs.
- **Authorised response (logical):** Return only confirmed verified association or a safe pending/invalid/indeterminate outcome; no reusable proof or unrelated address is echoed.
- **Server-side authority and invariants:** Validate flow, account, appropriate own-address proof, current association and applicable timing; recheck all independent policy conditions.
- **Conflict, uncertainty and recovery:** Consumed, expired or uncertain proof cannot silently verify a different flow; an uncertain commit must be looked up before repeat.
- **Candidate verification — unexecuted:** Proof for address A cannot verify a different pending address B.
- **Remaining interface or policy gate:** Proof provider, canonicalisation, timing and safe external error distinctions remain open.

## X17-04 — Assign scoped role

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Auth / Organisations.

- **Minimum request (logical):** `subject_ref`, approved `template_version_ref`, requested `scope_ref` and operation identity.
- **Authorised response (logical):** Return assignment reference and its scoped status only to an authorised viewer; a proposed persona recommendation is not an assignment.
- **Server-side authority and invariants:** Verify authorised human assigner, exact approved template, subject, scope and current delegable authority; reporting is not private access.
- **Conflict, uncertainty and recovery:** Concurrent revocation or stale template requires a new current decision; a duplicate request cannot create duplicate grants.
- **Candidate verification — unexecuted:** A persona suggests a role for a learner: no role assignment is confirmed without the authorised human.
- **Remaining interface or policy gate:** Delegation, version semantics and conflict response remain open.

## X17-05 — Read organisation review state

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Organisations.

- **Minimum request (logical):** Requested organisation reference and business purpose.
- **Authorised response (logical):** Return only permitted review status and necessary next-step category; do not disclose another organisation or confidential reviewer evidence.
- **Server-side authority and invariants:** Authenticate and authorise the requester’s current organisation relationship and permitted view; pending is not verified.
- **Conflict, uncertainty and recovery:** An unavailable verification source is indeterminate, not an assumed verified or denied decision.
- **Candidate verification — unexecuted:** A sponsor from organisation A asks for organisation B review details: no disclosure.
- **Remaining interface or policy gate:** Fields visible by role, permitted status taxonomy and review workflow remain open.

## X17-06 — Create purchase intent

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Payments / commercial owner.

- **Minimum request (logical):** Programme or seat selection, buyer context and operation identity; optional client offer reference is only a request.
- **Authorised response (logical):** Return order reference, authoritative offer/terms reference if available and order state; it is not payment or entitlement confirmation.
- **Server-side authority and invariants:** Derive permitted scope, approved offer and price independently; do not let client price, unapproved offer or sponsor identity control settlement.
- **Conflict, uncertainty and recovery:** Changed selection under the same scoped idempotency key conflicts; unknown price or terms blocks a chargeable intent.
- **Candidate verification — unexecuted:** Client submits a lower price than the approved offer: the client price does not establish the charge.
- **Remaining interface or policy gate:** Offer catalogue, valuation, provider and currency rules remain open.

## X17-07 — Reconcile payment status

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Payments.

- **Minimum request (logical):** Authorised `order_ref` or `attempt_ref`; no raw payment credentials in application payload or response.
- **Authorised response (logical):** Return separate payment evidence state and fulfilment state when authorised: verified, pending/uncertain or conflicting as supported.
- **Server-side authority and invariants:** Check buyer/organisation scope and authenticated provider evidence against order, merchant and amount; a browser success claim is not proof.
- **Conflict, uncertainty and recovery:** If provider outcome is unknown, report uncertainty and reconcile before another potentially non-idempotent charge; verified payment survives failed activation.
- **Candidate verification — unexecuted:** Charge may have succeeded but provider request times out: response must not claim failed or demand another charge.
- **Remaining interface or policy gate:** Provider protocol, safe status vocabulary and authorised finance review remain open.

## X17-08 — Issue sponsored invitation

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Organisations / Communications.

- **Minimum request (logical):** `organisation_ref`, permitted recipient reference, selected programme entitlement(s), operation identity and optional expected seat-pool revision.
- **Authorised response (logical):** Return invitation/seat reference, actual Academy issue/queue instant and expiry if confirmed; notification delivery status is separate.
- **Server-side authority and invariants:** Recheck sponsor authority, organisation verification, paid scope and available capacity, with a protected atomic or equivalent reservation/issue transition.
- **Conflict, uncertainty and recovery:** Concurrent last-seat claims cannot both reserve; uncertain response is reconciled by scoped operation identity. Provider failure does not reset the clock.
- **Candidate verification — unexecuted:** Two sponsors attempt the last seat concurrently: at most one valid reservation commits.
- **Remaining interface or policy gate:** Early reissue, provider details, exact representation and concurrency mechanism remain open.

## X17-09 — Accept sponsored invitation

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Organisations / Entitlements.

- **Minimum request (logical):** Opaque invitation credential/reference and selected eligible account; operation identity for retry.
- **Authorised response (logical):** Return factual acceptance and any separately evidenced start state, not email delivery or an automatic completion.
- **Server-side authority and invariants:** Verify intended recipient/account and current pending invitation; acceptance commits strictly before issue/queue plus 168 elapsed hours with required checks.
- **Conflict, uncertainty and recovery:** Acceptance versus cancellation/expiry races on the same source state; a lost response is looked up rather than creating another seat or restart.
- **Candidate verification — unexecuted:** At exactly 168 elapsed hours the pending invitation cannot be newly accepted.
- **Remaining interface or policy gate:** Time source, precision, recipient proof and concurrency implementation remain open.

## X17-10 — Check entitlement and programme eligibility

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Entitlements / Assessment.

- **Minimum request (logical):** `account_ref`, programme/version and requested action or purpose.
- **Authorised response (logical):** Return only authorised eligibility or indeterminate category with relevant permitted next step; avoid exposing another account or protected assessment reasoning.
- **Server-side authority and invariants:** Resolve current account, relationship, programme, verified facts and action-specific policy. FDE bundle study requires verified full AG completion; experienced FDE FQP has a distinct pre-check.
- **Conflict, uncertainty and recovery:** Eligibility lookup does not itself start programme time or reserve access; stale evidence must be rechecked at the actual start.
- **Candidate verification — unexecuted:** AG study progress without full formal completion cannot establish bundle FDE study eligibility.
- **Remaining interface or policy gate:** Pre-check details, eligible views and trusted data-version strategy remain open.

## X17-11 — Initiate bundle FDE

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Entitlements.

- **Minimum request (logical):** `account_ref`, eligible bundle programme/version, deliberate initiation request and operation identity.
- **Authorised response (logical):** Return confirmed actual start and calculated expiry only when committed; otherwise appropriate pending, denied, conflict or uncertain state.
- **Server-side authority and invariants:** Recheck verified full AG completion and current entitlement at deliberate initiation; certificate pending after full completion alone is not a blocker.
- **Conflict, uncertainty and recovery:** Retry cannot reset original start. If commit outcome is unknown, reconcile before creating a new anchor.
- **Candidate verification — unexecuted:** Opening a preview or receiving a bundle invitation does not start FDE time.
- **Remaining interface or policy gate:** Start action representation, clock precision and source-evidence correlation remain open.

## X17-12 — Initiate paid FQP

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Entitlements / Qualifications.

- **Minimum request (logical):** `account_ref`, paid FQP programme and original faculty/assessor/combined pathway, explicit initiation and operation identity.
- **Authorised response (logical):** Return original paid FQP start and expiry when actually committed; no operational role assignment is implied.
- **Server-side authority and invariants:** Check current payment and pathway-specific eligibility for direct or sponsored learner, plus distinct experienced FDE pre-check when applicable.
- **Conflict, uncertainty and recovery:** Repeated requests resolve the existing start without restarting; complimentary FQP timing is not inferred.
- **Candidate verification — unexecuted:** A qualified or invited learner who has not deliberately initiated paid FQP has no fabricated paid-FQP start.
- **Remaining interface or policy gate:** Complimentary offer/timing, exact pathway check and conflict semantics remain open.

## X17-13 — Record formal removal and credit decision

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Organisations / Learning / Entitlements.

- **Minimum request (logical):** Authorised removal request, programme/account reference, expected state and operation identity; progress basis is independently derived.
- **Authorised response (logical):** Return formal removal confirmation and separate credit-determination state; suspension is not removal and a pending determination is not issued credit.
- **Server-side authority and invariants:** Verify removal authority and authoritative completion evidence; apply approved bands of at most 20% full, above 20% through 50% half, above 50% none where applicable.
- **Conflict, uncertainty and recovery:** D-604’s specified paid sponsored FDE bundle or paid sponsored FQP pre-start removal exception, with no paid unit completed, uses full same-programme credit expiring one year after removal; FQP must match the original pathway. No fictional start or automatic cash refund.
- **Candidate verification — unexecuted:** A qualifying paid sponsored FDE bundle formally removed before starting with no paid unit completed does not require a fabricated programme start.
- **Remaining interface or policy gate:** Progress cutoff, credit value, exact D-604 calendar calculation and correction process remain open.

## X17-14 — Commit credit redemption

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Working or controlled source]]. **Owning boundary:** Entitlements / Payments.

- **Minimum request (logical):** Target programme and original FQP pathway where applicable, selected full fraction or two eligible halves, operation identity and approved purchase context.
- **Authorised response (logical):** Return committed consumption with contributing fraction references or a safe conflict/pending/uncertain result; request or reservation alone is not redemption.
- **Server-side authority and invariants:** At commit verify each contributor remains valid strictly before its own expiry, is unconsumed and matches the same programme and FQP pathway; protect consumption together.
- **Conflict, uncertainty and recovery:** Two concurrent requests cannot consume the same half twice; a later unconsumed half survives expiry of an earlier half. Unknown commit is reconciled.
- **Candidate verification — unexecuted:** Two eligible halves expire at different times: once the first expires, no combined redemption may commit, but the later unused half remains.
- **Remaining interface or policy gate:** Reservation, pricing, payment terms and physical transaction remain open.

## X17-15 — Read authorised lesson

**Source:** [[academy-learning-assessment-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Curriculum / Entitlements.

- **Minimum request (logical):** `account_ref`, lesson/version reference and permitted content type or purpose.
- **Authorised response (logical):** Return the permitted published content or a bounded access result; object ID or metadata is not an access grant.
- **Server-side authority and invariants:** Evaluate current account, publication, entitlement or approved preview and independent file permission; first two free AG/FDE lessons require verified email and provide text/prepared audio without AI teaching.
- **Conflict, uncertainty and recovery:** Withdrawal or unavailable policy blocks affected protected content; stale URL or cache cannot establish fresh authorisation.
- **Candidate verification — unexecuted:** A verified free-preview learner requests a third lesson without entitlement: no paid content is returned.
- **Remaining interface or policy gate:** Delivery channel, asset rules, error representation and cache revocation remain open.

## X17-16 — Record learning progress

**Source:** [[academy-learning-assessment-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Learning.

- **Minimum request (logical):** Account, programme/version, unit/version, attributable activity evidence and operation identity.
- **Authorised response (logical):** Return confirmed progress write or a pending/uncertain state, not formal assessment completion or a pass.
- **Server-side authority and invariants:** Independently verify current scope, applicable unit and qualifying activity; a client-supplied percentage alone is not an authoritative progress basis.
- **Conflict, uncertainty and recovery:** Duplicate activity must not double-apply; a lost acknowledgement is reconciled against the original write before new effects.
- **Candidate verification — unexecuted:** A progress save response is lost after commit: retry must not create another qualifying event.
- **Remaining interface or policy gate:** Qualifying events, correction rules and version transition remain open.

## X17-17 — Create bounded evidence upload

**Source:** [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Assessment / protected-file service.

- **Minimum request (logical):** Attempt or case reference, intended evidence purpose and declared object characteristics.
- **Authorised response (logical):** Return a scoped staging reference and permitted upload mechanism only if authorised; neither successful staging nor link possession is a submitted assessment.
- **Server-side authority and invariants:** Verify actor’s current domain access and intended file purpose; independently enforce selected size/type/validation and storage controls.
- **Conflict, uncertainty and recovery:** Untrusted object stays unavailable to dependent protected use until required checks and domain finalisation; stale bearer capability risks need explicit design.
- **Candidate verification — unexecuted:** The file upload succeeds but formal submission is not finalised: response cannot claim accepted submission.
- **Remaining interface or policy gate:** Upload method, scan policy, capability lifetime and revocation remain open.

## X17-18 — Finalise assessment submission

**Source:** [[academy-learning-assessment-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Assessment.

- **Minimum request (logical):** Assessment attempt, exact staged evidence version references, operation identity and expected attempt version if selected.
- **Authorised response (logical):** Return submission reference, authoritative recorded receipt and accepted/pending/uncertain state only when supported; never echo private evidence unnecessarily.
- **Server-side authority and invariants:** Check learner, attempt, exact object integrity/readiness and applicable submission rules at commit; independently protect object access.
- **Conflict, uncertainty and recovery:** Unknown finalisation is reconciled before retry; missing evidence is not automatically a fail or a fabricated timely receipt.
- **Candidate verification — unexecuted:** Objects upload before cutoff but commit outcome is unknown: response must not assert timely acceptance solely from upload time.
- **Remaining interface or policy gate:** Cutoff semantics, integrity, resubmission and receipt precision remain open.

## X17-19 — Record independent human assessment

**Source:** [[academy-human-assessment-decision-v0.1|Working or controlled source]]. **Owning boundary:** Assessment / assigned independent human.

- **Minimum request (logical):** Submission and exact standard/evidence versions, human outcome and required rationale reference; operation identity.
- **Authorised response (logical):** Return attributable recorded decision and version to authorised parties; learner/sponsor views contain only separately permitted fields.
- **Server-side authority and invariants:** Verify human assignment, independence and current authority. For FDE, ZIP and recorded Professional Review are considered together for FC1–FC8 with relevant actual run/test evidence.
- **Conflict, uncertainty and recovery:** A model recommendation, unassigned reviewer or missing required evidence cannot yield a confirmed human pass; conflicting corrections retain provenance.
- **Candidate verification — unexecuted:** An AI-generated summary says pass with no independent human decision: response cannot present a human pass.
- **Remaining interface or policy gate:** Reviewer capacity, correction policy and evidence visibility remain open.

## X17-20 — Read credential status

**Source:** [[academy-human-assessment-credential-v0.1|Working or controlled source]]. **Owning boundary:** Qualifications / Communications.

- **Minimum request (logical):** Scoped credential or completion reference and permitted verification/delivery purpose.
- **Authorised response (logical):** Return separately evidenced completion, issued credential and delivery states as allowed; never include project, recording or private review evidence by default.
- **Server-side authority and invariants:** Check recipient identity and applicable verification/disclosure scope; qualification does not confer operational role and issuance is not delivery.
- **Conflict, uncertainty and recovery:** Unknown delivery does not justify issuing again. Public verification, if selected, reveals only approved fields and avoids enumeration.
- **Candidate verification — unexecuted:** Issued credential and failed delivery remain distinct; requester receives no raw assessment files.
- **Remaining interface or policy gate:** Public verification design, recipient proof and correction/revocation remain open.

## X17-21 — Start persona task

**Source:** [[academy-persona-support-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Persona coordination / Auth.

- **Minimum request (logical):** Requested persona capability, purpose and scoped task reference with minimum necessary input and operation identity.
- **Authorised response (logical):** Return authorised task reference and factual accepted/pending/denied/unavailable state; accepted work is not a completed tool effect.
- **Server-side authority and invariants:** Independently evaluate actor, persona, consent, task, source and each downstream tool; persona identity or requested role is not permission.
- **Conflict, uncertainty and recovery:** Actual persona denial stays denied and creates individual Nex-to-Founder review; missing context and technical indeterminate are not fabricated denials.
- **Candidate verification — unexecuted:** Policy service times out before task start: no protected action runs and no false actual denial is recorded.
- **Remaining interface or policy gate:** Actor inventory, providers, trace availability and precise task status remain open.

## X17-22 — Inspect persona task or tool outcome

**Source:** [[academy-persona-support-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Persona coordination / tool owner.

- **Minimum request (logical):** Scoped task reference and requested status purpose.
- **Authorised response (logical):** Return only authorised factual status: pending, completed, failed, stopped or unknown as evidenced; proposed output is not proof of a remote action.
- **Server-side authority and invariants:** Recheck current relationship, task purpose, permitted recipient and output classification before disclosure; every recipient and tool stays independently authorised.
- **Conflict, uncertainty and recovery:** Remote timeout remains unknown until reconciled; a pause may stop future work without undoing completed effects.
- **Candidate verification — unexecuted:** Remote tool may have completed before timeout: status remains unknown until evidence confirms the effect.
- **Remaining interface or policy gate:** Provider evidence, output filtering, cancellation and reconciliation remain open.

## X17-23 — Withdraw persona request

**Source:** [[academy-persona-support-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Persona coordination / Governance.

- **Minimum request (logical):** Authorised task reference, withdrawal intent and operation identity.
- **Authorised response (logical):** Return factual state for each safely stoppable work item or unknown where an external effect cannot be determined; withdrawal is not proof of rollback.
- **Server-side authority and invariants:** Verify requester and current task scope; stop permitted work and preserve independent safety and actual-denial review obligations.
- **Conflict, uncertainty and recovery:** If withdrawal races with a tool call, reconcile the remote result; do not delete a pending denial review or automatically restart paused work.
- **Candidate verification — unexecuted:** Request is withdrawn after an actual denial: underlying work stops but the separate Nex-to-Founder obligation remains.
- **Remaining interface or policy gate:** Remote cancellation, pause scope, trace retention and recovery remain open.

## X17-24 — Request support handoff

**Source:** [[academy-persona-support-operation-contracts-batch-v0.1|Working or controlled source]]. **Owning boundary:** Support / Auth.

- **Minimum request (logical):** Requested case purpose, limited context reference and applicable learner approval or authorised exception evidence.
- **Authorised response (logical):** Return case or handoff reference and factual accepted/pending state; handoff acceptance is not completed human assistance.
- **Server-side authority and invariants:** Verify current case relationship, permitted scope and consent/exception; no implicit access to chats, assessment evidence or other account data.
- **Conflict, uncertainty and recovery:** A missing approval or unavailable policy blocks the affected disclosure; separate direct human support route remains available under applicable rules.
- **Candidate verification — unexecuted:** A support agent has a case reference but no authority for the learner’s private review: private recording is not disclosed.
- **Remaining interface or policy gate:** Support permissions, approved exceptions, staffing and notification content remain open.

## X17-25 — Request privacy action

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Working or controlled source]]. **Owning boundary:** Privacy operations / relevant data owners.

- **Minimum request (logical):** Authenticated or otherwise verifiable request, asserted account, requested action and scope; keep request content restricted.
- **Authorised response (logical):** Return only an appropriate acknowledgement and case status to an authorised viewer; receipt is not verification, entitlement, legal determination or completed deletion.
- **Server-side authority and invariants:** Verify identity and applicable representation, resolve separate account scope, and obtain qualified legal/privacy decision on rights, exemptions and holds.
- **Conflict, uncertainty and recovery:** Unknown processor outcome or backup treatment remains separately pending/unknown; active legal duties are escalated rather than assumed suspended.
- **Candidate verification — unexecuted:** A deletion request is received while a hold is present: no blanket deletion completion is asserted.
- **Remaining interface or policy gate:** Legal basis, request proof, deadlines, staffing and processor duties remain open.

## Scope and sequencing

These are not 25 implemented endpoints, approved wire schemas, exhaustive requirements or a completion percentage. For D-603, programme expiry is same local date/time next year in Asia/Kolkata, with Feb 29 to Feb 28, and access is strictly before expiry; invitation validity is 168 elapsed hours from issue/queue. D-604 and D-605 apply at their specified scopes. Mandatory legal/privacy duties, independent human assessment, individual actual-denial review and Founder-approved restart after a scoped pause remain. Technology and detailed infrastructure remain to be decided; completed Tech PMO and explicit Founder approval precede development in a separate chat. Frontend/onboarding and release are separate decisions.
