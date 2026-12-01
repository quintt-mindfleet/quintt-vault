---
title: "Academy — Transaction and Record Invariant Contracts"
version: "0.1"
status: draft
---

# Transaction and record invariants — 25 scoped design items

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-transaction-invariant-contract-approval-v1.0|D-615]] approves this batch at its stated working scope; physical schema, isolation, legal and verification gates remain open.

Following [[academy-operational-recovery-case-approval-v1.0|D-614]], these 25 proposed invariants refine the [[academy-record-contract-batch-v0.1|working logical record contracts]] and [[academy-physical-design-proposal-batch-v0.1|PostgreSQL proposal batch]] into module-owned facts, protected commit boundaries, conflicts and synthetic probes. Existing controlled decisions prevail. This is a proposal for the approved single PostgreSQL database direction, **not** approved SQL, final schema, physical role or isolation-level selection, implementation, new policy or proof of coverage. No product test has run.

## Shared constraints and evidence model

Each item below identifies minimum **logical** data, not final fields, keys or nullable/type choices. The owning domain independently checks authenticated actor, service, purpose, relationship and scope at every protected boundary, including database, workers, files, search and tools as applicable. Opaque identifiers and foreign-key-like references are not permissions. A result must not be returned from a replay to an actor who no longer has permission.

Local atomicity applies only to facts actually protected by the same selected local transaction. A remote provider, message, object store or model/tool effect is a separate consistency boundary. Persist recoverable intentions, use guarded states and reconcile uncertain outcomes; do not claim exactly-once external execution or that an expired lease proves no effect. Proposed consistency guarantees require a later physical enforcement design and negative/concurrency evidence; a narrative rule alone is not a database constraint. Preserve audit and corrections according to authorised policy, and minimise private information in operational records. Retention, lawful basis and deletion remain separate qualified decisions.

## I06-01 — Operation identity and changed retries

**Working evidence:** [[academy-physical-proposal-shared-v0.1|Shared transaction proposal]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Owning module.

- **Logical facts:** Scope operation key to authenticated actor or service, action, account/organisation, relevant resource and a canonical request fingerprint; retain an outcome/evidence reference under approved retention.
- **Required invariant:** Same eligible operation and same fingerprint return the committed outcome; a changed request under the same key is a conflict, not a new effect.
- **Proposed protected transition:** Atomically establish or resolve the key with the owning local mutation; check current permission before revealing a previously committed response. Distinct valid operations need distinct keys.
- **Conflict and recovery:** If outcome is unknown, look up the owning record before repeating. A key or correlation ID alone cannot establish that an external effect did not happen.
- **Synthetic probe — unexecuted:** Retry with same key but a different programme: reject as conflict; no second mutation.
- **Remaining gate:** Key lifetime, canonicalisation, storage and safe error format remain open.

## I06-02 — Committed fact and dispatch intent

**Working evidence:** [[academy-physical-proposal-shared-v0.1|Shared transaction proposal]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Producing domain / Communications.

- **Logical facts:** Fact identity and version, target scope, occurrence, event type/version and minimal notice/event reference; keep raw sensitive content out of general work records.
- **Required invariant:** A rolled-back domain fact cannot produce an externally visible authorised notice; a committed eligible fact must remain recoverably discoverable for dispatch.
- **Proposed protected transition:** Propose the owning fact and its durable intent commit together in the local database transaction or use an equivalent provably recoverable mechanism; remote delivery is outside that transaction.
- **Conflict and recovery:** Dispatcher crash leaves pending intent; provider timeout means unknown external result, not safe blind resend or exactly-once delivery.
- **Synthetic probe — unexecuted:** Failure after local commit but before dispatch does not lose the intent; rollback produces no eligible event.
- **Remaining gate:** Outbox mechanism, retention, provider contract and actual consistency tests remain open.

## I06-03 — Cross-module event consumption

**Working evidence:** [[academy-physical-proposal-shared-v0.1|Shared transaction proposal]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Producing and consuming modules.

- **Logical facts:** Producer event occurrence and source version, consumer identity, local applied outcome and operation reference, with actor/tenant scope as required.
- **Required invariant:** Duplicate delivery cannot create a duplicate local effect; delayed older events cannot overwrite a later authoritative state.
- **Proposed protected transition:** In the consuming owner’s local transaction, compare event/version against recorded processing and authoritative source, then persist the permitted effect and application evidence together.
- **Conflict and recovery:** A missing source, unsupported version or contradictory event stays pending/quarantined for authorised reconciliation; do not silently mark it applied.
- **Synthetic probe — unexecuted:** Deliver event version 2 before version 1: version 1 cannot roll the consumer back.
- **Remaining gate:** Event ordering, inbox design, schema compatibility and authoritative correction rules remain open.

## I06-04 — Address association capacity

**Working evidence:** [[academy-record-contract-identity-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Auth.

- **Logical facts:** Account reference, address reference, association state and proof/approval references; pending claim and verified association are distinct states.
- **Required invariant:** An account has at most two associated addresses and an associated address belongs to at most one Academy account subject to controlled release; do not invent the unresolved pending reservation rule.
- **Proposed protected transition:** An authorised association command checks applicable A proof and B2B approval and enforces capacity and established-association uniqueness despite concurrent requests.
- **Conflict and recovery:** On collision or uncertain pending-claim policy, produce a safe non-disclosing result or hold; do not reveal another account or grant verification from sending a challenge.
- **Synthetic probe — unexecuted:** Two concurrent associations of one address to different accounts cannot both become established.
- **Remaining gate:** Address normalisation, pending reservations, release and physical constraint mechanism remain open.

## I06-05 — Single active delivery address

**Working evidence:** [[academy-record-contract-identity-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Auth.

- **Logical facts:** Account, associated address identities, current active/default status and attributable change/version.
- **Required invariant:** At most one associated address is active/default at a time; changing it does not verify an unverified address or merge accounts.
- **Proposed protected transition:** Check required proof and scope, then change the old and new active state as a single protected account-scoped transition; competing changes resolve against current version.
- **Conflict and recovery:** A failed transition must not leave two defaults or silently activate an ineligible address. Return a conflict for stale account state.
- **Synthetic probe — unexecuted:** Concurrent switches to two different associated addresses leave at most one active result.
- **Remaining gate:** Exact eligibility, address-change rules, recovery and constraint choice remain open.

## I06-06 — Challenge proof binding

**Working evidence:** [[academy-record-contract-identity-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Auth.

- **Logical facts:** Challenge identity/version, specific address association, expiry, proof status and restricted evidence reference; token stays outside general logs.
- **Required invariant:** Only current, eligible proof for the intended association can establish that association’s verification; dispatch is not proof.
- **Proposed protected transition:** Conditionally consume the current challenge against the correct association and proof, applying applicable A/B and organisation conditions; superseding creates a separate version.
- **Conflict and recovery:** Repeated or late proof returns a factual safe outcome without re-verifying another association; uncertain eligibility is held.
- **Synthetic probe — unexecuted:** Challenge A is superseded by B: A cannot verify after B becomes current.
- **Remaining gate:** Expiry precision, retry limits, provider and precise secondary renewal boundary remain open.

## I06-07 — Scoped role template assignment

**Working evidence:** [[academy-record-contract-identity-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Auth / authorised human assigner.

- **Logical facts:** Subject, approved template/version, scope, assigner, authority-decision reference and effective/revoked evidence.
- **Required invariant:** An approved assignment supplies its standard policies within scope; reporting relationship and persona recommendation do not confer additional private data access.
- **Proposed protected transition:** Recheck assigner’s current delegation and exact target scope before committing assignment plus attributable audit intent; preserve template version and revocation history.
- **Conflict and recovery:** Revoked assigner or unavailable required policy causes no grant; stale retries must not reintroduce an already revoked assignment.
- **Synthetic probe — unexecuted:** Manager reports over another user but cannot read that user’s private chat solely because of the reporting line.
- **Remaining gate:** Template catalogue, delegation, protected evidence and policy enforcement mechanisms remain open.

## I06-08 — Worker claim and re-authorisation

**Working evidence:** [[academy-physical-proposal-shared-v0.1|Shared transaction proposal]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Task owner / Auth.

- **Logical facts:** Work reference, producer version, task purpose, initiating actor, scope, lease/attempt reference and separate external-effect state.
- **Required invariant:** Claiming or holding a lease does not grant the original actor’s privileges or prove another worker produced no remote effect.
- **Proposed protected transition:** A worker claims work conditionally, verifies current actor/service authority and source state before each protected action, and records local outcome under its owner.
- **Conflict and recovery:** Expired lease permits recovery investigation but is not evidence that a remote payment, send or tool action failed; reconcile before a non-idempotent retry.
- **Synthetic probe — unexecuted:** Actor loses cohort scope while export waits: worker cannot produce a new protected export.
- **Remaining gate:** Lease duration, claim implementation, current-policy propagation and operator process remain open.

## I06-09 — Seat capacity reservation

**Working evidence:** [[academy-record-contract-organisation-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Organisations.

- **Logical facts:** Organisation, verified purchasing/capacity reference, seat or unit, programme selection, reservation state and invitation reference.
- **Required invariant:** Reservations plus allocations cannot exceed verified eligible capacity; a seat may carry multiple programme entitlements.
- **Proposed protected transition:** Within the owning transaction check current organisation authority and eligible capacity, conditionally claim one available unit and link it to a distinct invitation.
- **Conflict and recovery:** A capacity race yields at most the permitted reservations; failed issue or rolled-back reservation cannot leave a fictitious invitation.
- **Synthetic probe — unexecuted:** Two issues compete for the last available seat: at most one reservation commits.
- **Remaining gate:** Capacity modelling, payment evidence, released-seat treatment and transaction isolation remain open.

## I06-10 — Issue, queue anchor and dispatch

**Working evidence:** [[academy-record-contract-organisation-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Organisations / Communications.

- **Logical facts:** Invitation identity, recipient reference, scoped seat/reservation, issue/queue event and trusted instant, plus separate notice intent.
- **Required invariant:** Invitation validity is 168 elapsed hours from Academy issue/queue; provider send, delivery or bounce does not set or reset that anchor.
- **Proposed protected transition:** Persist reservation, invitation and issue/queue evidence and recoverable dispatch intent in the same owning transaction or equivalent proven boundary; send externally only after commit.
- **Conflict and recovery:** Unknown issue evidence means hold validity/acceptance for reconciliation; a replacement is a distinct invitation with fresh checks, not an implicit reset.
- **Synthetic probe — unexecuted:** Provider delivery occurs a day late: original expiry remains issue/queue plus 168 hours.
- **Remaining gate:** Precise event definition, trusted clock, early replacement and provider mechanism remain open.

## I06-11 — Invitation decision and allocation

**Working evidence:** [[academy-record-contract-organisation-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Organisations / Entitlements.

- **Logical facts:** Invitation, pending version, decision instant, permitted learner identity, reservation and winning acceptance/cancellation/expiry outcome.
- **Required invariant:** Acceptance is valid only strictly before issue/queue plus 168 hours; only one competing terminal outcome may win for the invitation.
- **Proposed protected transition:** A conditional pending-state transition and reservation/allocation update commit together; persist the resulting acceptance evidence for any independently applicable sponsored AG start.
- **Conflict and recovery:** A stale expiry worker cannot release an accepted seat; unknown committed outcome is reconciled before retry or communication.
- **Synthetic probe — unexecuted:** Acceptance commits just before expiry while expiry races: one coherent accepted state and no duplicate release.
- **Remaining gate:** Decision-time precision, isolation, concurrency strategy and verification remain open.

## I06-12 — Remove programme without losing seat

**Working evidence:** [[academy-record-contract-organisation-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Organisations / Entitlements.

- **Logical facts:** Formal removal identity, learner seat, exact programme entitlement, other current entitlements and release decision reference.
- **Required invariant:** Suspension is not removal; removing one entitlement does not release a seat that still has another eligible entitlement.
- **Proposed protected transition:** Guard on current seat and entitlement versions; record formal scoped removal and calculate whether it was the last remaining entitlement within the owning boundary.
- **Conflict and recovery:** An unavailable credit/progress basis leaves credit determination pending, not a fabricated value; duplicate removal cannot release the seat twice.
- **Synthetic probe — unexecuted:** AG is removed while FDE remains: AG is removed, FDE and its seat remain.
- **Remaining gate:** Cross-module consistency, credit cutoff and attributable reversal policy remain open.

## I06-13 — Authenticated payment observation

**Working evidence:** [[academy-record-contract-payment-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Payments.

- **Logical facts:** Order, provider/merchant scope, attempt, provider occurrence ID, authenticity and matching result, observed evidence reference and processing state.
- **Required invariant:** An untrusted client success or forged callback is not verified payment; duplicate provider observations do not duplicate a verified effect.
- **Proposed protected transition:** Verify the selected provider’s authenticity and match the actual order, merchant, amount and currency before local verification; namespace event identity according to that provider’s contract.
- **Conflict and recovery:** Unknown/contradictory outcome remains pending reconciliation; a timeout after possible charge cannot trigger an unguarded second charge.
- **Synthetic probe — unexecuted:** Same authentic callback delivered twice yields one applied observation/effect for that occurrence; a forged callback yields none.
- **Remaining gate:** Provider protocol, event uniqueness scope, payment terms and evidence retention remain open.

## I06-14 — Verified payment to entitlement

**Working evidence:** [[academy-record-contract-payment-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Payments / Entitlements.

- **Logical facts:** Verified payment fact/version, buyer, applicable purchase/programme scope, fulfilment operation and entitlement outcome reference.
- **Required invariant:** Verified payment and activated entitlement are separate facts; a delayed activation must not request payment again or imply qualification.
- **Proposed protected transition:** Publish a recoverable fulfilment intent after verified payment; Entitlements independently checks correct buyer, programme, eligibility and current source, then commits its own effect idempotently.
- **Conflict and recovery:** Remote provider/local entitlement are not one transaction. If activation or payment status is unknown, reconcile the relevant original identity before retrying.
- **Synthetic probe — unexecuted:** Payment is verified while activation fails: payment stays confirmed and access is pending, with no duplicate charge.
- **Remaining gate:** Terms, activation rules, source/version handling and provider selection remain open.

## I06-15 — Programme start and anniversary

**Working evidence:** [[academy-record-contract-entitlement-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Entitlements.

- **Logical facts:** Programme/pathway, learner account, start type, source event, accepted start instant and calculated expiry/version.
- **Required invariant:** Direct AG purchase, sponsored prepaid AG acceptance, deliberate eligible bundled FDE initiation and deliberate eligible paid FQP start use distinct evidence.
- **Proposed protected transition:** Conditionally record the attributable start against the exact entitlement and source; D-603 calculates programme-year anniversaries in Asia/Kolkata, with Feb 29 to Feb 28 and validity strictly before expiry.
- **Conflict and recovery:** Absent or inconsistent source means no fictional start; corrections are attributable and must not silently rewrite downstream decisions. D-603 is not automatically applied to D-604 credit duration.
- **Synthetic probe — unexecuted:** FDE bundle purchase exists but no eligible deliberate FDE start: no FDE start or expiry is fabricated.
- **Remaining gate:** Trustworthy time, precision, correction process and other programme cases remain open.

## I06-16 — Authorised programme extension

**Working evidence:** [[academy-record-contract-entitlement-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Entitlements / authorised Founder or Platform Super Admin.

- **Logical facts:** Exact learner/programme, previous expiry, proposed expiry, human authority, decision reason and evidence references.
- **Required invariant:** Only Founder or Platform Super Admin may approve the case-specific access extension under existing decisions; request or support title alone is not approval.
- **Proposed protected transition:** Recheck human authority and the targeted entitlement/version, then record a linked extension decision without rewriting the original start evidence.
- **Conflict and recovery:** A stale or conflicting extension goes for authorised reconciliation; no automatic credit expiry extension or blanket coverage of other programmes.
- **Synthetic probe — unexecuted:** A support user submits an extension request: expiry remains unchanged until an authorised decision commits.
- **Remaining gate:** Permitted duration, entitlement interaction, notice and credit consequences remain open.

## I06-17 — Removal progress snapshot and exact bands

**Working evidence:** [[academy-record-contract-credit-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Learning / Organisations / Entitlements.

- **Logical facts:** Removal event, learner/programme/version, qualifying completed paid units, weight version, exact numerator/denominator and source evidence.
- **Required invariant:** For applicable standard formal removals, ≤20% is full, >20%–50% half and >50% none; rounded display must not decide a boundary.
- **Proposed protected transition:** Bind the determination to a verified formal removal and exact versioned progress basis, then create the applicable eligible outcome once under the removal identity.
- **Conflict and recovery:** Unavailable or disputed snapshot means pending/review rather than an invented fraction. Source correction requires an attributable downstream impact process, not a silent duplicate.
- **Synthetic probe — unexecuted:** Exactly 1/5 is full; a fraction strictly above 1/5 but not above 1/2 is half.
- **Remaining gate:** Progress cutoff, released-version unit mapping, correction policy and legal terms remain open.

## I06-18 — Specified pre-start sponsored credit

**Working evidence:** [[academy-record-contract-credit-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Organisations / Entitlements.

- **Logical facts:** Formal removal, paid sponsored programme/pathway, no-paid-unit-completed evidence, programme-start state and decision rule version.
- **Required invariant:** D-604 gives full same-programme credit expiring one year after removal only for the specified paid sponsored FDE bundle programme or paid sponsored FQP removed before start with no paid unit completed. FQP preserves original pathway.
- **Proposed protected transition:** Determine the specific exception from authoritative evidence and record removal as credit origin; do not create a fictitious start or a cash refund.
- **Conflict and recovery:** If scope, offer or paid-unit evidence is unresolved, hold the affected determination for review. Where the D-604 conditions are established but exact expiry calculation is unresolved, record the full-credit rule and keep the expiry/issuance outcome pending rather than inventing a date; do not generalise to direct, complimentary or suspension cases.
- **Synthetic probe — unexecuted:** An eligible paid sponsored FQP is removed before start with zero paid units: full same-FQP/same-pathway credit, subject to resolved expiry calculation.
- **Remaining gate:** Precise calendar/leap-day calculation, actual offer, corrections and other cases remain open.

## I06-19 — Atomic credit contribution and expiry

**Working evidence:** [[academy-record-contract-credit-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Entitlements.

- **Logical facts:** Redemption identity, target programme/pathway, one full or two distinct half-credit contributors, original expiry for each and committed decision instant.
- **Required invariant:** Each contributor must be unused, eligible and valid strictly before its own expiry at redemption commit; an unused later half survives the earlier half’s expiry.
- **Proposed protected transition:** Propose a single local transaction to validate and claim every contributor together or none, protecting against concurrent use and preserving origin references.
- **Conflict and recovery:** A request or reservation before expiry is not commit. An unknown commit outcome is reconciled before retry; valuation and remote payment remain separate.
- **Synthetic probe — unexecuted:** Half A expires at 10:00; a commit at 10:00 cannot consume A or pair it with B, and unused B keeps its own expiry.
- **Remaining gate:** Isolation mechanism, reservation, valuation, clock and storage precision remain open.

## I06-20 — Publication bound to reviewed version

**Working evidence:** [[academy-record-contract-content-progress-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Curriculum.

- **Logical facts:** Content identity, exact candidate version, review and publication decision, authorised publisher, effective status and protected asset references.
- **Required invariant:** Review of one version cannot approve a changed version; draft or withdrawn material is not the current approved published version.
- **Proposed protected transition:** Conditionally publish the exact reviewed version with its decision and local change intent; stale authoring changes require a new applicable review.
- **Conflict and recovery:** Index and object propagation are separate effects; current source/admission and independent access checks block withdrawn content even while stale derivatives remain.
- **Synthetic probe — unexecuted:** Review V1 then edit V2: publication of V2 cannot use V1’s review evidence as its approval.
- **Remaining gate:** Review policy, enrolment continuity, derivative propagation and physical storage remain open.

## I06-21 — Versioned progress without duplicate completion

**Working evidence:** [[academy-record-contract-content-progress-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Learning.

- **Logical facts:** Learner account, programme/enrolled version, activity or unit, source event, permitted completion evidence and correction/version reference.
- **Required invariant:** A client flag or repeated event is not by itself a qualifying completion; same-account free progress continuity does not merge personal and sponsored accounts.
- **Proposed protected transition:** Validate applicable unit criteria and store a factual progress event idempotently against the owning account/version; authorised correction is separately attributable.
- **Conflict and recovery:** If save acknowledgement is lost, reconcile the same operation before retry. A correction to progress does not silently rewrite prior assessment or credit determinations.
- **Synthetic probe — unexecuted:** One completion event delivered twice contributes one qualifying completion; a different account does not inherit it.
- **Remaining gate:** Completion evidence, version migration, correction effects and exact uniqueness rules remain open.

## I06-22 — Assessment submission and protected objects

**Working evidence:** [[academy-record-contract-assessment-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Assessment / protected-file owner.

- **Logical facts:** Submission/version, learner and programme, protected object/version reference, source acceptance time, durable evidence status and receipt reference.
- **Required invariant:** Uploaded bytes, durable authorised submission, review and result are distinct; object identity or possession is not an access grant.
- **Proposed protected transition:** Bind an accepted submission to confirmed required object versions and a protected assessment record. Any remote storage effect is reconciled separately from local state.
- **Conflict and recovery:** If object or local commit outcome is unknown, keep receipt pending/unknown and reconcile; do not invent timely acceptance or destroy eligible pre-expiry evidence.
- **Synthetic probe — unexecuted:** Object exists but local submission outcome is unknown: no confirmed accepted receipt until the owning record is reconciled.
- **Remaining gate:** Storage, cutoffs, malware handling, version policy and actual human review remain open.

## I06-23 — Independent human decision and evidence

**Working evidence:** [[academy-record-contract-assessment-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Assessment / authorised independent reviewer.

- **Logical facts:** Assessment scope, assigned human reviewer, independence evidence, required evidence versions, relevant standard, decision and attributable rationale reference.
- **Required invariant:** Human assessment is independent; AI output, progress or assignment alone is not a formal pass. FDE FC1–FC8 requires ZIP and recorded Professional Review together and actual relevant run/test.
- **Proposed protected transition:** At decision commit recheck reviewer assignment, independence and exact required evidence; preserve an attributable decision version and any separate correction/challenge record.
- **Conflict and recovery:** Missing evidence, unassigned/conflicted reviewer or unknown run/test means no invented result; resolve through human process.
- **Synthetic probe — unexecuted:** FDE submission has ZIP but no recorded Professional Review: no compliant formal outcome is recorded.
- **Remaining gate:** Reviewer capacity, evidence adequacy, appeal and physical object controls remain open.

## I06-24 — Credential issuance versus completion

**Working evidence:** [[academy-record-contract-assessment-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Qualifications / Assessment.

- **Logical facts:** Verified completion/assessment reference, candidate credential identity/version, authorised issuer, issuance event and delivery state.
- **Required invariant:** Completion, qualification, issuance, delivery and role assignment are distinct; a credential identifier is not a grant to private assessment evidence.
- **Proposed protected transition:** Check required authoritative facts and issuer authority, then conditionally record the same authorised issuance once; delivery is an independent external effect.
- **Conflict and recovery:** When issuance acknowledgement is lost, reconcile original issuance before retry. Delivery failure does not erase completion or prove no credential was issued.
- **Synthetic probe — unexecuted:** Credential issuance commits but response is lost: retry resolves the existing issuance rather than duplicating it.
- **Remaining gate:** Issuance format, uniqueness scope, correction/appeal and retention remain open.

## I06-25 — Every actual persona denial and review

**Working evidence:** [[academy-record-contract-persona-support-v0.1|Logical record/transaction contract]]; [[academy-physical-design-proposal-batch-v0.1|physical proposal batch]]. **Proposed owning responsibility:** Persona / Governance / Nex oversight.

- **Logical facts:** Unique denial occurrence, persona/action, scope, minimal policy decision reference, routed review state and Founder decision reference.
- **Required invariant:** Each actual denial remains attributable and goes via Nex to Founder; related retries may group for review but cannot collapse separate denials or merge unrelated events.
- **Proposed protected transition:** Persist the actual denial and recoverable oversight intent under an appropriate local boundary; a failed/indeterminate check is not fabricated as an actual denial.
- **Conflict and recovery:** Oversight outage leaves the action denied and review pending; Founder review alone does not bypass consent or authorise execution.
- **Synthetic probe — unexecuted:** Three related denials and one unrelated denial yield four retained occurrences, including a distinct unrelated review.
- **Remaining gate:** Trace durability, review capacity, retention and escalation implementation remain open.

## Decision and delivery boundaries

[[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] and [[academy-credit-redemption-boundary-decision-v1.0|D-605]] govern their stated scopes. Other cases, FQP offer, exact credit-calendar calculation, reservation, valuation and time precision remain open. Independent human assessment, mandatory duties and privacy controls remain; no optional external assurance is added as a pre-development gate. [[academy-tech-pmo-authoring-and-delivery-register-v0.1|The 34 provisional items]] remain in progress until completion evidence and final approval. Frontend/onboarding and Founder approval of the completed Tech PMO precede development in a separate chat; release is independently decided.
