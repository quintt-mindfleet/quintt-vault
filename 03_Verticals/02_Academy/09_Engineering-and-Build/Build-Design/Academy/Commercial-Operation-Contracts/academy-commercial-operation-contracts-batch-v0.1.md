---
title: "Academy — Commercial Lifecycle Operation Contracts"
version: "0.1"
status: draft
---

# Commercial lifecycle — 25 scoped operation contracts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-commercial-operation-contract-approval-v1.0|D-618]] approves this batch at its stated working scope; offers, physical interfaces and verification remain open.

Following [[academy-retrieval-source-family-contract-approval-v1.0|D-617]], this batch refines [[academy-commercial-lifecycle-detailed-design-v0.1|the working commercial lifecycle]] and the existing [[academy-application-operations-batch-v0.1|application operation candidates]] into 25 logically callable operations. Each specifies request facts, trusted guard, factual result, race/recovery behaviour and an unexecuted example. They are proposed contracts, not endpoints, wire formats, schema, new commercial offers, approved monetary values or executed product tests. Controlled decisions and later amendments prevail.

## Shared envelope, authority and outcome semantics

- **Trusted context:** authentication resolves the human/service identity, applicable account and organisation, permitted action, purpose and current scoped grants independently. A client-supplied actor, role, price, status, timestamp or source reference is not proof. Recheck mutable authority and business facts in the owning protected transition. Do not expose another account’s existence through response differences.
- **Logical input:** each command carries an operation reference and the exact target/scope plus the facts stated below. The owner resolves authoritative source facts and trusted time; identifiers and evidence references are not grants. This is a minimum information model, not final field types, mandatory wire keys, chosen protocol or frontend screen design.
- **Outcome:** distinguish authorised success, accepted/pending, denied, conflict, unavailable and unknown as supported by facts; these are conceptual categories, not selected HTTP codes. Payment, entitlement, invitation, delivery, assessment and credit states do not imply one another. External responses may need a less revealing shape than internal records.
- **Consistency:** same operation/scope and request fingerprint may resolve the previous committed result after current-authority checks; a changed request with the same key conflicts. Local fact, reservation and recoverable intent need the owning transaction or an equivalent proven boundary. Provider charges, object storage and messages are outside that transaction. Unknown remote effects require reconciliation before unsafe retry; do not promise exactly-once delivery or charges.
- **Privacy and oversight:** record minimum attributable evidence and decision references, not credentials, private chats or raw provider payload in routine logs. Mandatory legal/privacy obligations, independent human assessment, actual staffing and separate human decisions remain. No support ticket, sponsor role or persona recommendation is a blanket grant.

## C09-01 — `GetOrganisationReviewState`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations.

- **Request facts:** Organisation reference and permitted case reference; authenticated requester and scope come from trusted context.
- **Trusted guard:** Resolve current organisation, requester relationship and verification-case state. Submission, missing information and verified decision are distinct.
- **Result and evidence:** Return only authorised status, decision/version if recorded, and known next step; pending or unknown is not verified.
- **Conflict, failure and recovery:** A missing relationship or policy blocks disclosure; elapsed time alone never changes verification.
- **Synthetic probe — unexecuted:** Incomplete application has waited more than 24 working hours: return actual pending status, not verified.
- **Remaining gate:** Review owner, working calendar, evidence and reporting rules remain open.

## C09-02 — `RecordOrganisationVerificationDecision`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations / authorised human reviewer.

- **Request facts:** Organisation/case, exact evidence-set version, proposed human decision and reason reference; operation identity.
- **Trusted guard:** Verify current reviewer authority, case scope and required evidence. Decision and review evidence must be attributable; no automatically appointed reviewer.
- **Result and evidence:** Conditionally record decision and source evidence under the organisation owner; produce a recoverable event only after the local decision commits.
- **Conflict, failure and recovery:** A stale evidence version or unresolved conflict is held for review; a request or clock target is not a decision.
- **Synthetic probe — unexecuted:** Reviewer tries to approve stale evidence after the case changes: no unreviewed verification decision.
- **Remaining gate:** Evidence rules, review staffing, corrections and legal retention remain open.

## C09-03 — `ClassifySeatRequest`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations / commercial owner.

- **Request facts:** Verified organisation reference, one request’s learner-seat quantity and proposed programme selections; current requester authority.
- **Trusted guard:** Evaluate the quantity for this request independently of previous requests. Up to 25 uses standard rates; more than 25 requires a custom quote.
- **Result and evidence:** Return standard-rate route or quote-required route, with scope and available terms reference only if actually approved.
- **Conflict, failure and recovery:** Do not accumulate historical requests to cross the threshold or invent a price, discount, tax or confirmed offer.
- **Synthetic probe — unexecuted:** A verified organisation previously bought 20 and now requests 10: classify this request as up to 25, not 30.
- **Remaining gate:** Actual rates, quote terms, quantity validation and commercial approval remain open.

## C09-04 — `CreatePurchaseIntent`

**Working source:** [[academy-application-operations-payment-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Payments / authorised buyer.

- **Request facts:** Buyer/account or organisation scope, approved programme or seat selection, applicable offer/terms version and operation identity.
- **Trusted guard:** Check buyer authority and actual available offer; validate the request against approved terms without accepting price or entitlement solely from the client.
- **Result and evidence:** Record an order/purchase intent and pending status with an attributable scope; no charge, verified payment or qualification is implied.
- **Conflict, failure and recovery:** Missing offer or conflicting terms keeps the intent unavailable/pending; repeated same operation resolves prior intent rather than silently changing items.
- **Synthetic probe — unexecuted:** Purchase intent created but no payment attempt exists: status is pending, not paid.
- **Remaining gate:** Actual offers, amounts, tax, protocol and order cancellation remain open.

## C09-05 — `SubmitInvoiceEvidence`

**Working source:** [[academy-application-operations-payment-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations / Payments.

- **Request facts:** Organisation, order or accepted quote reference, permitted evidence-object reference/version and operation identity.
- **Trusted guard:** Check current organisation representative and scope; protect file separately and associate it with the correct review case.
- **Result and evidence:** Record evidence received or factual unknown/pending, then hand off to authorised verification. Upload is not verified settlement or permission to invite.
- **Conflict, failure and recovery:** Unknown upload/commit outcome is reconciled before a repeat; do not distribute the invoice to an unapproved recipient.
- **Synthetic probe — unexecuted:** Invoice image received with no authorised review: payment remains unverified.
- **Remaining gate:** Evidence requirements, secure storage, human review and retention remain open.

## C09-06 — `VerifyInvoiceReceipt`

**Working source:** [[academy-application-operations-payment-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Payments / authorised finance reviewer.

- **Request facts:** Organisation, invoice case, relevant evidence/version and attributable reviewer decision with operation identity.
- **Trusted guard:** Verify independently authorised finance reviewer, actual evidence, correct order and applicable approved review rules; do not infer verification from the submitter role.
- **Result and evidence:** Record verified, rejected or unresolved factual decision and source evidence; permitted capacity or invitation processing remains a separate check.
- **Conflict, failure and recovery:** Missing/conflicting evidence is held, not auto-approved. A review outcome cannot invent quote value or a payment that did not occur.
- **Synthetic probe — unexecuted:** A sponsor uploads a document but no finance reviewer has decided: invitation eligibility is not established by upload.
- **Remaining gate:** Reviewer authority, invoice evidence and financial policy remain open.

## C09-07 — `InitiatePaymentAttempt`

**Working source:** [[academy-application-operations-payment-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Payments.

- **Request facts:** Authorised order reference, selected permitted payment method and operation identity; trusted price/terms are resolved from the owner.
- **Trusted guard:** Verify order state, buyer scope, approved offer and provider prerequisites; the provider and payment method remain unselected.
- **Result and evidence:** Record a distinct attempt and, if applicable, submit a remote request; status is attempted/pending until independently verified.
- **Conflict, failure and recovery:** A timeout after sending is unknown; correlate the original attempt and reconcile before any potentially non-idempotent repeat.
- **Synthetic probe — unexecuted:** Provider request times out after a possible charge: no automatic second charge.
- **Remaining gate:** Provider contract, attempt idempotency, cancellation and operational review remain open.

## C09-08 — `RecordProviderObservation`

**Working source:** [[academy-application-operations-payment-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Payments.

- **Request facts:** Provider occurrence/transaction reference and protected verification evidence received through the eventual secured provider boundary.
- **Trusted guard:** Authenticate source using the selected provider’s rules, correlate merchant/order and validate applicable amount/currency/status. Client assertions are not trusted verification.
- **Result and evidence:** Record a verified, unverified, conflicting or unresolved observation separately from entitlement activation; preserve event identity and evidence reference.
- **Conflict, failure and recovery:** Deduplicate matching provider occurrences; contradictory and out-of-order evidence requires reconciliation, not last-arrival-wins.
- **Synthetic probe — unexecuted:** Same authenticated success callback repeats: one local business effect for that occurrence.
- **Remaining gate:** Provider authentication, event identity scope, retention and charge semantics remain open.

## C09-09 — `ReconcilePaymentAttempt`

**Working source:** [[academy-application-operations-payment-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Payments / authorised finance.

- **Request facts:** Exact order and attempt/case reference, available provider evidence and attributable reviewer or permitted service identity.
- **Trusted guard:** Check actor authority and query trusted provider evidence or the authorised manual process; preserve observed facts and uncertainty.
- **Result and evidence:** Record verified paid, verified not paid or still unknown only when supported by evidence; expose only a permitted minimal case status.
- **Conflict, failure and recovery:** Never claim failure from a timeout or repeat a potentially charged operation without confirmed safe retry conditions.
- **Synthetic probe — unexecuted:** Provider evidence remains ambiguous: payment stays unknown and no second charge is initiated.
- **Remaining gate:** Provider review mechanism, staffing, escalation and refund policy remain open.

## C09-10 — `ActivateVerifiedEntitlement`

**Working source:** [[academy-application-operations-payment-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Entitlements / Payments.

- **Request facts:** Verified payment fact reference, purchaser or organisation scope, exact programme/seat entitlement and fulfilment operation reference.
- **Trusted guard:** Recheck verified source, buyer, programme, terms and current eligibility; independently check authorisation and prior fulfilment.
- **Result and evidence:** Persist the permitted entitlement/seat effect or a separate activation-pending outcome linked to the same payment.
- **Conflict, failure and recovery:** Payment and entitlement are distinct states; duplicate source events cannot duplicate fulfilment, and activation delay alone does not require another payment.
- **Synthetic probe — unexecuted:** Payment verified but activation worker fails: payment is confirmed while access remains pending.
- **Remaining gate:** Purchase/fulfilment correlation, reconciliation and actual commercial terms remain open.

## C09-11 — `GetSeatAvailability`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations.

- **Request facts:** Organisation and requested programme/seat selection; scope derived from authenticated representative.
- **Trusted guard:** Check verified organisation, current capacity, applicable paid entitlements and current actor authority; reservations and allocations are distinct.
- **Result and evidence:** Return only permitted count or pending/unavailable status with its applicable version, not another organisation’s membership details.
- **Conflict, failure and recovery:** A stale availability read is not a reservation; issuance must recheck capacity atomically.
- **Synthetic probe — unexecuted:** Two users both see one available seat: neither read alone reserves it.
- **Remaining gate:** Capacity adjustment, count semantics and reporting permissions remain open.

## C09-12 — `IssueSponsoredInvitation`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations.

- **Request facts:** Organisation, intended address reference, programme selections and operation identity; issuer derived from trusted context.
- **Trusted guard:** Verify Owner/Admin or specifically delegated Coordinator, organisation verification, applicable payment, address eligibility and available seat at commit.
- **Result and evidence:** Conditionally reserve one seat, persist a distinct invitation, issue/queue time and recoverable dispatch intent; expiry is issue/queue plus 168 elapsed hours.
- **Conflict, failure and recovery:** Address collisions get privacy-safe messaging; a rollback cannot yield an issued invite. Provider send/delivery is separate and does not start or reset the clock.
- **Synthetic probe — unexecuted:** Two issues compete for the last seat: at most one issue/reservation commits.
- **Remaining gate:** Pending address policy, trusted time, early replacement and transport remain open.

## C09-13 — `GetInvitationState`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations / Communications.

- **Request facts:** Invitation reference and permissible requester context; no raw token in logs.
- **Trusted guard:** Resolve current invitation and reservation state, issuer/learner relationship, issue evidence and separately recorded delivery state.
- **Result and evidence:** Return only the authorised scoped state; distinguish issued, accepted, expired/cancelled and dispatch/delivery uncertainty.
- **Conflict, failure and recovery:** An invitation identifier is not a bearer grant to private account data; unknown issue timestamp must not become an invented expiry.
- **Synthetic probe — unexecuted:** Provider accepted a message while learner has not accepted invitation: show delivery and invitation as separate facts.
- **Remaining gate:** Recipient policy, state representation and external error wording remain open.

## C09-14 — `AcceptSponsoredInvitation`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations / Entitlements.

- **Request facts:** Invitation reference, authenticated intended learner/account and operation identity; authoritative time and relationship are server-derived.
- **Trusted guard:** Confirm recipient, separate eligible B2B account, pending invitation, current conditions and time strictly before issue/queue plus 168 hours.
- **Result and evidence:** Conditionally commit one acceptance and seat allocation; produce attributable acceptance evidence for any applicable sponsored prepaid AG clock.
- **Conflict, failure and recovery:** At or after expiry, acceptance is invalid. Cancellation/expiry/acceptance share one guarded pending state; retry reconciles prior outcome without double allocation.
- **Synthetic probe — unexecuted:** An acceptance at exactly 168 hours does not commit and does not start AG.
- **Remaining gate:** Trusted time precision, transaction isolation and acceptance proof remain open.

## C09-15 — `CancelOrExpireInvitation`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations.

- **Request facts:** Invitation reference; cancellation request by an authorised actor or expiry evaluation with trusted time and operation identity.
- **Trusted guard:** Check current invitation state, actor/scheduler authority and applicable cancellation rules; expiry is tested against original issue/queue instant.
- **Result and evidence:** Conditionally cancel or expire a pending invitation and release its reservation once; communicate the actual winning result.
- **Conflict, failure and recovery:** A stale job cannot release an already accepted allocation. Early cancellation/replacement cannot be invented beyond applicable authority and policy.
- **Synthetic probe — unexecuted:** Acceptance commits before an expiry worker: worker does not release that learner’s seat.
- **Remaining gate:** Early cancellation rules, concurrency mechanism and recovery remain open.

## C09-16 — `ReissueSponsoredInvitation`

**Working source:** [[academy-application-operations-invitation-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations.

- **Request facts:** Prior invitation reference, intended address and fresh organisation/programme selection; authorised issuer and new operation identity.
- **Trusted guard:** Resolve prior state and any required cancellation; repeat organisation, payment, address and available-capacity checks for a distinct issue.
- **Result and evidence:** Create a new invitation with new issue/queue instant and fresh 168-hour validity only when independently eligible.
- **Conflict, failure and recovery:** Delivery failure does not reset the original. Do not presume early replacement or reuse an unavailable reservation without a governed transition.
- **Synthetic probe — unexecuted:** Expired invite reissued after fresh checks gets a new identity; original expiry remains unchanged.
- **Remaining gate:** Early replacement, reservation reuse and provider recovery remain open.

## C09-17 — `EvaluateEntryEligibility`

**Working source:** [[academy-application-operations-programme-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Entitlements / Assessment / Qualifications.

- **Request facts:** Authenticated account, selected programme, route and FQP role pathway where applicable.
- **Trusted guard:** Query authoritative current prerequisites and entitlement/offer state; distinguish FDE learner bundle from experienced FDE FQP pre-check route.
- **Result and evidence:** Return supported eligible, unmet prerequisite, pending evidence or unavailable status with permissible source references.
- **Conflict, failure and recovery:** Missing or stale evidence is not automatic eligibility. Pending certificate alone does not negate verified full AG completion.
- **Synthetic probe — unexecuted:** FDE learner bundle applicant has no verified full AG completion: no eligible beyond-preview start.
- **Remaining gate:** Actual FQP offer, experienced-entry pre-check evidence and approved pathway terms remain open.

## C09-18 — `RecordAGStart`

**Working source:** [[academy-application-operations-programme-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Entitlements.

- **Request facts:** Programme entitlement, verified direct purchase fact or valid sponsored prepaid AG invitation acceptance, source identity and actual event time.
- **Trusted guard:** Confirm route, purchaser/learner scope and source authenticity; a direct bundle purchase and sponsored acceptance have distinct anchors.
- **Result and evidence:** Record the applicable AG start once and its D-603 programme anniversary in Asia/Kolkata, with access valid strictly before expiry.
- **Conflict, failure and recovery:** A duplicated event cannot restart an established clock; unknown actual source time is reconciled rather than replaced by notification delivery time.
- **Synthetic probe — unexecuted:** Sponsored prepaid AG acceptance replays: the same original start remains.
- **Remaining gate:** Time precision, source trust and correction authority remain open.

## C09-19 — `StartBundleFDE`

**Working source:** [[academy-application-operations-programme-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Entitlements / Learning.

- **Request facts:** Exact learner, FDE bundle entitlement and deliberate initiation request/operation reference.
- **Trusted guard:** Check current actor, valid entitlement and verified full AG completion including formal requirements; a pending certificate is not itself missing completion.
- **Result and evidence:** Record one deliberate eligible FDE start and D-603 programme expiry with evidence; free preview or bundle purchase is not a start.
- **Conflict, failure and recovery:** If eligibility or completion source is unavailable, no start is fabricated. A retry reconciles existing start rather than restarting the year.
- **Synthetic probe — unexecuted:** Learner previews FDE before full AG completion: no FDE clock starts.
- **Remaining gate:** Initiation evidence, trusted clock and correction policy remain open.

## C09-20 — `StartPaidFQP`

**Working source:** [[academy-application-operations-programme-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Qualifications / Entitlements.

- **Request facts:** Candidate, exact paid FQP, faculty/assessor/combined pathway, deliberate start action and entitlement/eligibility references.
- **Trusted guard:** Verify actual applicable paid offer and route-specific eligibility before start; experienced FDE entry has its own pre-check, not a requirement to purchase FDE learner study.
- **Result and evidence:** Record one deliberate eligible paid FQP start and programme anniversary for the original role pathway.
- **Conflict, failure and recovery:** No complimentary FQP timing, offer or eligibility is inferred from the paid rule; an ineligible or unknown request cannot start a clock.
- **Synthetic probe — unexecuted:** An eligible paid candidate purchases FQP but has not deliberately initiated it: no FQP clock start is recorded.
- **Remaining gate:** Actual offers, complimentary timing, pathway evidence and calendar precision remain open.

## C09-21 — `SuspendOrRestoreAccess`

**Working source:** [[academy-application-operations-programme-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations / Entitlements.

- **Request facts:** Learner, exact sponsored programme/seat scope, action and attributable authorised decision reference.
- **Trusted guard:** Check the appropriate scoped organisation Owner/Admin or controlled Quintuple support authority and current state; preserve separate programme entitlements.
- **Result and evidence:** Record suspension or restoration and its actual scope; show the factual access state without altering the original programme clock.
- **Conflict, failure and recovery:** Suspension alone is not formal removal and creates no credit or automatic clock pause; uncertainty or unauthorised actor cannot mutate state.
- **Synthetic probe — unexecuted:** Suspend then restore within original year: no new start and no credit arise from suspension.
- **Remaining gate:** Grounds, notice, restoration conditions and support authority remain open.

## C09-22 — `FormallyRemoveProgramme`

**Working source:** [[academy-application-operations-credit-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Organisations / Entitlements.

- **Request facts:** Organisation, learner seat and exact programme, authorised formal removal decision and operation identity.
- **Trusted guard:** Check current Owner/Admin authority, scope and current seat/entitlement version; suspension or a general request is not formal removal.
- **Result and evidence:** Record the scoped removal once and initiate determination with relevant evidence; retain the seat while another entitlement remains, release it only when the last entitlement ends.
- **Conflict, failure and recovery:** Unknown progress/credit evidence remains pending; no fabricated credit, automatic cash refund or unrelated programme removal.
- **Synthetic probe — unexecuted:** AG alone removed from AG+FDE seat: FDE and the seat remain while AG credit is assessed.
- **Remaining gate:** Progress cutoff, reversal, legal terms and race handling remain open.

## C09-23 — `GetRemovalProgressBasis`

**Working source:** [[academy-application-operations-credit-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Learning / Entitlements.

- **Request facts:** Removal reference, learner, programme/version, relevant approved paid-unit weight version and authorised purpose.
- **Trusted guard:** Resolve qualifying completed paid units and their evidence at the applicable cutoff; require current entitlement and authorised scope.
- **Result and evidence:** Return exact numerator/denominator or equivalent weight basis, version/evidence references and factual ready/pending status; no rounded threshold decision.
- **Conflict, failure and recovery:** Missing cutoff, unit mapping or conflicting evidence yields pending/review rather than a guessed percentage or formal assessment result.
- **Synthetic probe — unexecuted:** For the approved FDE denominator, 17 of 34 paid units is exactly 50%; preserve 17/34 so the later determination applies the half-credit boundary.
- **Remaining gate:** Cutoff ordering, weight mapping, correction and evidence storage remain open.

## C09-24 — `DetermineRemovalCredit`

**Working source:** [[academy-application-operations-credit-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Entitlements.

- **Request facts:** Authorised formal removal, applicable programme/pathway, exact progress basis, source expiry or D-604 pre-start evidence, and operation identity.
- **Trusted guard:** For standard applicable cases use ≤20% full, >20–50% half, >50% none. Check D-604 only for its specified paid sponsored pre-start case with no paid unit completed.
- **Result and evidence:** Record one attributable automatic eligible determination and credit origin; D-604 full same-programme credit expires one year after removal, with FQP restricted to its original pathway.
- **Conflict, failure and recovery:** If material evidence or D-604’s exact calendar calculation is unresolved, preserve supported outcome and track expiry/issuance as pending; do not fabricate a programme start or cash amount.
- **Synthetic probe — unexecuted:** Specified paid sponsored FQP removed before start with no paid units: full same-FQP/same-pathway rule applies, precise expiry calculation remains open.
- **Remaining gate:** Other pre-start cases, actual paid offers, calendar calculation and correction procedure remain open.

## C09-25 — `InspectAndRedeemCredits`

**Working source:** [[academy-application-operations-credit-v0.1|Operation candidates]]; [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]. **Logical owner:** Entitlements.

- **Request facts:** Authorised organisation, target programme/pathway, selected full credit or two distinct halves, and operation identity for a proposed redemption.
- **Trusted guard:** Read each credit’s origin, status and individual expiry; require same programme and for FQP the same FQP/original role pathway. Recheck all contributors at committed redemption.
- **Result and evidence:** Provide permitted availability separately from redemption; on a valid committed redemption claim all contributors together or none and preserve their provenance.
- **Conflict, failure and recovery:** D-605 requires each contributor valid strictly before its own expiry at commit. A pre-expiry request or reservation is not enough; an unused later half survives earlier unused expiry. Unknown commit is reconciled before retry.
- **Synthetic probe — unexecuted:** Half A expires at 10:00 and redemption commits at 10:00: A cannot be consumed and unused B retains its own expiry.
- **Remaining gate:** Reservation, value, mixed payment, physical transaction and timestamp precision remain open.

## Decision and implementation boundary

[[academy-programme-calendar-boundary-decision-v1.0|D-603]] covers the specified programme-year anniversary, not the 168-hour invitation clock or automatically the D-604 credit duration. [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] and [[academy-credit-redemption-boundary-decision-v1.0|D-605]] control only their stated scopes. The technical and financial mechanisms, provider, actual prices/offer, reservation, exact D-604 calendar calculation and qualified legal review remain open. These 25 operation contracts refine existing requirements; they are not an exhaustive business inventory, completion percentage, live operation or development authority. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|provisional Tech PMO register]] remains the status authority. Separate Founder-led frontend/onboarding and explicit approval of the completed Tech PMO precede development in another chat; release is separate.
