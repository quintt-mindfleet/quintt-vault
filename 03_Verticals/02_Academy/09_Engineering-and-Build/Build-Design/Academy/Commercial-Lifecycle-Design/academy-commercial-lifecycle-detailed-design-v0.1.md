---
title: "Academy — Commercial Lifecycle Connected Detailed Design"
version: "0.1"
status: draft
---

# Commercial lifecycle — connected non-frontend design

**Working design, not an approved implementation.** Eight connected items below cover the handoffs between Payments, Organisations, Entitlements, Learning and Communications. They specify recommended logical contracts and failure handling; they do not change existing decisions, make commercial terms, or define UI/onboarding. Locked authorities take precedence: [[academy-organisation-seat-invitation-lifecycle-v1.5]], [[academy-contract-design-organisation-payment-v1.6]], [[academy-organisation-programme-entitlement-detailed-specification-v2.5]], [[academy-founder-clock-credit-and-exception-decisions-v1.0]], [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]], and [[academy-payment-entitlement-reconciliation-lifecycle-v1.2]]. Earlier inputs: [[academy-build-organisation-invitation-transitions-v0.1]], [[academy-build-entitlement-clocks-credit-detail-v0.1]], [[academy-build-order-payment-external-events-detail-v0.1]], [[academy-transaction-boundaries-batch-v0.1]].

## Shared contract conventions (proposed)

Commands identify an actor or service principal, purpose, target scope, operation identity and request fingerprint. Trusted context comes from server-side authentication and authoritative owning modules, not client-selected roles or email domain. Responses distinguish accepted, completed, rejected, conflict and indeterminate; the actual transport and public error codes remain to be designed. Business events carry a stable event identity, type/version, occurred/recorded times, aggregate identity, minimum scope and correlation; consumers authenticate the producer, deduplicate by producer and event identity and re-read authoritative state when ordering or authority matters. Events do not grant permission. Idempotency is scoped to operation and authorised caller: same key and same intent returns the prior outcome; same key with different intent is a conflict. Retention, protocol and key lifetime are open.

Within one module a proposed transaction commits business state and an outbox intent together. External payment, email and other module commits are not part of this transaction. Consumers persist receipt and effect together where feasible; failures remain observable and retryable. Neither dispatch nor a duplicate callback alone proves successful delivery, payment, access or a human decision. Current authorisation must be checked at the sensitive action, including a delayed worker, rather than inherited from an old message.

## 1. Purchase and evidence — Payments owns

**Inputs:** authorised purchaser and commercial scope, offer/version when defined, programme/pathway, amount/currency and payment or invoice evidence. **Output:** order and attempt references, a verified-payment fact with provenance and evidenced actual purchase timestamp, or a safe pending/review outcome. Do not store raw card credentials. Order intent and a provider redirect are not payment.

Recommended transitions: `intent → awaiting_evidence → verified` or `review_required`; an external failure or contradictory evidence creates a separately recorded exception rather than overwriting a verified fact. Verify callback authenticity, expected merchant/order, amount/currency and applicable payment status against provider evidence; reconcile duplicates and out-of-order information. If evidence cannot establish purchase time, do not invent one from callback receipt: keep the affected clock pending and surface review. A later correction is attributable and downstream effects are reconciled rather than silently rewritten. Refund/chargeback effects and manual-review authority are not specified here.

**Checks, unexecuted:** forged callback; matching duplicate; mismatched amount; late evidence with earlier actual purchase time; contradictory provider reports. **Open:** actual provider, offer/tax/currency, acceptable evidence and correction/refund policy.

## 2. Organisation verification and capacity — Organisations owns

**Inputs:** authenticated applicant, organisation and verification evidence, and a request from an authorised owner/admin or specifically delegated coordinator within approved scope. **Output:** verification status and scoped relationship/capacity facts; pending evidence does not become approval merely because time has passed. Verification has a 24-working-hour target, with calendar and operational measurement still open.

Seat capacity is a controlled quantity, not a permission to read all member data. Model available capacity as purchased/approved capacity less current valid reservations and allocations, according to the controlled contract; distinguish audit history from active capacity. A protected conditional change must stop competing invitation requests from reserving the last seat twice. An organisation relationship never merges a B2B account with B2C history and a reporting line never grants private communications. Payment and programme scope must independently match the invitation.

**Checks, unexecuted:** unverified organisation; unsupported delegate; simultaneous requests for last seat; duplicate capacity adjustment. **Open:** capacity adjustments, calendar and verification evidence handling.

## 3. Invitation issuance, acceptance and expiry — Organisations owns

**Issue command:** authorised issuer, verified organisation, proposed recipient, programme selection and available applicable paid seat. Within a single conditional local transition reserve the seat and persist a new invitation plus notification intent at Academy issue/queue time `t0`; expires at `t0 + 168 elapsed hours`. Sending or delivering email is a separate event. Failure or delay in delivery does not reset the clock.

**Accept command:** invited learner, eligible separate B2B account, invitation identity and trusted current time. Under a conditional transition, accept only while pending and strictly before expiry, subject to current account, organisation and programme conditions; convert the reservation to allocation once, record acceptance time and produce an entitlement handoff. At or after expiry, expire and release the pending reservation once. Cancellation, expiry and acceptance race for the same pending state; a retry must return the existing result rather than creating a second allocation. A fresh invitation has a new identity and timestamp and repeats checks; do not assume early replacement policy.

**Checks, unexecuted:** immediately before and exactly at 168 hours; acceptance versus expiry/cancellation; duplicate accept; last-seat competition; queued but undelivered invitation. **Open:** early replacement/cancellation and safe recipient error wording.

## 4. Activation and annual clocks — Entitlements owns

**Input facts:** verified payment with actual evidenced purchase time; or sponsored invitation acceptance; programme/pathway and scope; where applicable verified full AG completion and deliberate eligible start. **Output:** programme-specific entitlement with original start anchor, annual expiry, provenance and access state. Replayed facts must not create multiple active entitlements or replace an original clock without an authorised correction.

| Case | Start evidence | Gate before access |
|---|---|---|
| Direct AG, including bundle AG | Actual purchase time, once evidenced | Other applicable account/access checks |
| Sponsored prepaid AG | Learner invitation acceptance | Current scoped allocation and account checks |
| Bundle FDE | Learner's deliberate eligible initiation | Verified full AG completion including formal requirements; certificate issuance may be pending |
| Paid AG/FDE FQP, direct or sponsored | Deliberate initiation of that FQP after eligibility | Applicable entry prerequisites and selected faculty/assessor/combined pathway |

Each paid year expires at the same date/time in the following year; 29 February maps to 28 February in a non-leap year. Free preview is not deliberate FDE start. Complimentary FQP timing, the actual FQP offer and trustworthy evidence of initiation remain open; do not borrow a paid clock. Recording a start does not by itself override suspension, revocation or other access conditions. D-603 sets `Asia/Kolkata` as the programme business calendar and access ends at its expiry instant. Timestamp precision and trusted-clock mechanics remain open.

**Checks, unexecuted:** late purchase proof, sponsored accept replay, absent formal AG completion, preview without initiation, February 29, ineligible FQP start. **Open:** initiation evidence, clock precision, source-clock trust and complimentary timing.

## 5. Suspension, formal removal and credit — Entitlements owns

**Inputs:** authorised formal removal, original entitlement, the applicable original programme expiry or D-604 pre-start exception evidence, programme paid-unit weighting version and trustworthy completion snapshot from Learning, and applicable FQP pathway. **Output:** one attributable determination and zero, half or full eligible credit; suspension alone neither constitutes removal nor produces credit. Apply approved bands: completion ≤20% gives full, >20% through 50% gives half, >50% gives none. Preserve numerator, denominator, weight version, evidence references and calculation time so a decision can be reconstructed; avoid rounding an imprecise percentage across a boundary.

Issue standard eligible credit automatically as part of the traceable removal determination, without requiring a discretionary extension approval. Ordinary credit for a started programme retains the removed learner's original same-programme expiry; D-604 defines a specified pre-start exception. Only Founder or Platform Super Admin may approve a case-by-case access extension; extension is separate from ordinary credit. For the specified paid sponsored FDE bundle programme or paid sponsored FQP, formal removal before programme start with no completed paid unit yields a full same-programme credit expiring one year after removal (D-604); FQP remains on the original pathway. Do not invent a programme start. Other missing-expiry cases remain open; precise calendar calculation for the exception and the actual paid FQP offer remain to be resolved.

**Checks, unexecuted:** exactly 20%, just above 20%, exactly 50%, just above 50%, suspension and later removal, removal replay, unstarted programme. **Open:** other pre-start cases, exact D-604 calendar calculation and evidence correction procedure.

## 6. Credit reservation and redemption — Entitlements owns

A redemption request identifies programme, buyer/organisation scope as permitted, each candidate credit, target FQP pathway where applicable and one operation identity. In one protected change, verify every contributing fraction is available, unexpired and eligible, then consume exactly once and record each contributing credit and its own original expiry. Same-programme halves combine only while **both** remain valid. If one expires unused, the later-expiring half survives until its own expiry; it must not be silently extended or consumed as a full credit. FQP credit additionally matches the original FQP and original faculty, assessor or combined pathway.

On competing uses, only one can consume a particular fraction; a timeout after commit is reconciled by operation identity before retry. A reservation model, if later adopted, must not extend a credit's validity without an approved decision. Under D-605 each contributing credit must be valid strictly before its own expiry at committed redemption. Reservation, value/pricing and use of mixed monetary payments remain unresolved and cannot override that boundary by assumption.

**Checks, unexecuted:** two valid same-programme halves; earlier expired half and surviving later half; programme and FQP pathway mismatch; concurrent double use; timeout after commit; boundary instant. **Open:** technical concurrency mechanism, valuation and reservation policy.

## 7. Communications and recovery — Communications owns delivery facts

An owning module persists a minimal intent for an applicable approved business event; Communications resolves the currently authorised recipient/channel and approved template once those choices exist. Track intent, attempted dispatch and evidenced delivery/failure separately. Preserve correlation to the originating event and relevant policy without exposing payment, organisation or learner details to an unauthorised recipient. The 49 business-event requirements are not approved message wording, channel/provider selection or proof of delivery.

Retries must not issue a second invitation, reset its 168-hour clock, repeat an entitlement grant or claim a charge. Recheck recipient and permission for delayed sends; if uncertain, hold or escalate rather than send sensitive content. Operational review of undelivered invitation can lead to a new invitation only through the existing authorised new-issue process. There is no distributed atomic commit between mail/provider and database; reconciliation after ambiguous external responses precedes repeat effects.

**Checks, unexecuted:** bounce, ambiguous dispatch, recipient approval revoked during queue, duplicate business event and delayed invitation delivery. **Open:** provider, templates/channels, retry periods and escalation ownership.

## 8. Cross-domain reconciliation and acceptance evidence

The proposed reconciliation queue lists mismatches by opaque identifiers and authorised scope: verified payment without appropriate entitlement; accepted invitation without corresponding allocation; allocation with missing entitlement; recorded credit determination without expected credit; notification intent with unknown external outcome. Each case preserves source evidence and current status. A reviewer may inspect only authorised minimum facts. A repair command rechecks current source facts, actor authority and prior effects; it records the outcome and does not grant an override to support or a persona. Contradictory evidence stays in review. Retention, escalation owner and privileged emergency process require approval.

Before this package can be submitted as a completed design, produce a requirement-by-requirement trace to the controlled source, concrete operation/record/permission and candidate tests; resolve business exceptions above with authorised decision-makers; choose and validate technical mechanisms; specify accessibility and operational controls; and reconcile module, data, security, legal and infrastructure dependencies. The scenario checks in this file are proposals, not executed tests. This document is **not** comprehensive atomic coverage, a final physical schema, a provider selection, or a development/release authorisation. The separate frontend discussion and completed Tech PMO approval still precede development; independent release decisions and mandatory duties remain.

## Further operation-level design

[[academy-commercial-operation-contracts-batch-v0.1|25 commercial operation contracts]], approved at working scope (D-618), expand the lifecycle into proposed request facts, trusted guards, scoped outcomes and recovery cases. These are working logical interfaces, not new offers, selected protocol, implemented controls or executed tests. Controlled source decisions continue to govern.
