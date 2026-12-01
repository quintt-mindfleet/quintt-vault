---
title: "Academy — Worker Execution and Recovery Contracts"
version: "0.1"
status: draft
---

# Background work — 25 execution contracts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-worker-execution-contract-approval-v1.0|D-622]] approves this batch at its stated working scope; queue, schedule, staffing and verification gates remain open.

Following [[academy-identity-operation-contract-approval-v1.0|D-621]], these 25 scoped work contracts refine the [[academy-worker-candidates-batch-v0.1|eight D-583 working candidates]] and [[academy-build-workers-dispatch-recovery-v0.1|worker boundary design]]. Workers are a logical Platform `apps/workers` grouping, not a mandate for a separate service per job. Existing controlled authority and later decisions prevail. These are design proposals, not scheduled jobs, selected queues, operational staff, executed tests or development authorisation.

## Shared work envelope and invariants

- **Intent and ownership:** producer commits a factual state change and recoverable intent in its own protected transaction or equivalent proven mechanism; the owning domain remains responsible for business meaning and final state. A work record contains an opaque occurrence, version, scoped purpose, permitted actor/service and minimal references—not raw credentials, private chats, answers or payment payloads. It is not permission by itself.
- **Claim and recheck:** independently authenticate the worker and resolve current initiating-user/organisation relationship where applicable; recheck policy, source version, purpose, entitlement, consent and resource/file/tool authority at actual use. An expired claim or cached API permission does not prove a remote effect did not occur or that privileges remain valid. Explicit restrictions and required trace apply.
- **Evidence and uncertainty:** distinguish pending, claimed, locally committed, external attempt, provider acceptance, confirmed outcome, failed and unknown as appropriate; labels are logical, not an approved schema. Protect concurrent local transitions and deduplicate by actual occurrence. A remote provider, file store or tool is outside the local database transaction. After a possible external side effect, reconcile before unsafe repeat; no exactly-once delivery or charge guarantee follows from a queue, lease or correlation ID.
- **Failure and escalation:** unknown or conflicting facts remain visible and are handled by a suitably authorised human or approved process, without inventing staffing, retry limits, deadlines, severity or SLA. A dead-letter state is not resolution. Required trace/policy outage blocks affected protected work. Every actual persona denial stays denied and retains its individual Nex-to-Founder review obligation.
- **Scope:** source-specific commercial clocks and credits, independent human assessment, privacy, data residency and existing legal duties remain. No worker can create an offer, appoint an assessor, override policy, award a human result, extend a clock or send private data merely because work was queued.

## W13-01 — `DiscoverCommittedIntent`

**Working or controlled source:** [[academy-build-workers-dispatch-recovery-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Producing domain / worker.

- **Trigger and minimum inputs:** Committed local domain change with eligible recoverable intent reference, source version and purpose.
- **Current guard:** Worker may inspect only its permitted scope; resolve the owning source and commit state, not a pre-commit client request.
- **Permitted effect and evidence:** Expose an eligible work reference for later claim, retaining originating fact and version; no external effect or human decision is asserted.
- **Retry, race and recovery:** Rolled-back source produces no eligible work. Repeated discovery must not create distinct logical effects for the same occurrence.
- **Synthetic probe — unexecuted:** Crash after a local commit but before discovery: committed intent remains recoverably discoverable.
- **Remaining gate:** Transaction mechanism, discovery cadence and evidence retention remain open.

## W13-02 — `ClaimWorkWithCurrentAuthority`

**Working or controlled source:** [[academy-enforcement-worker-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Worker / Auth / owning domain.

- **Trigger and minimum inputs:** Work identity, permitted purpose and scope, attempted claim identity and current source state.
- **Current guard:** Check worker identity, current policy and any relevant initiating user relationship before protected action; lease ownership is not a privilege grant.
- **Permitted effect and evidence:** Record a conditional claim/attempt with a version or equivalent fencing evidence appropriate to the later selected mechanism.
- **Retry, race and recovery:** A stale worker must not commit a conflicting local outcome after losing its claim; lease expiry alone cannot prove a remote effect did not occur.
- **Synthetic probe — unexecuted:** Two workers claim the same local work concurrently: at most one valid claim commits.
- **Remaining gate:** Queue/lease mechanism, duration, fencing and operational identity remain open.

## W13-03 — `ApplyIdempotentDomainEvent`

**Working or controlled source:** [[academy-physical-proposal-shared-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Consuming module.

- **Trigger and minimum inputs:** Producer occurrence ID/version, consumer, relevant scope and existing local applied-result reference.
- **Current guard:** Authenticate producer, verify event type/version and current authoritative state; worker cannot assert user permissions from payload alone.
- **Permitted effect and evidence:** Commit the permitted local effect and consumer receipt together or through an equivalent proven recoverable boundary.
- **Retry, race and recovery:** Duplicate delivery must not double-apply; a delayed older event must not overwrite a later authoritative state. Unknown source stays pending.
- **Synthetic probe — unexecuted:** A newer revocation is processed before an older grant event: the older event cannot re-grant authority.
- **Remaining gate:** Event ordering, compatibility, idempotency horizon and transaction design remain open.

## W13-04 — `HoldOrEscalateUnresolvedWork`

**Working or controlled source:** [[academy-build-workers-dispatch-recovery-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Owning domain / authorised operations.

- **Trigger and minimum inputs:** Work and attempt reference, failure category, current state and minimum safe reason/evidence.
- **Current guard:** Distinguish retryable local failure, unavailable policy, business conflict and unknown external effect under approved handling; do not expose raw private payloads.
- **Permitted effect and evidence:** Hold or route a bounded case to an authorised owner with visible factual status and separately tracked obligations.
- **Retry, race and recovery:** A dead-letter, retry budget or operator alert is not a completed business action or Founder denial review; unknown external effects are reconciled before unsafe retry.
- **Synthetic probe — unexecuted:** A provider timeout goes to review as unknown, not a fabricated failure or automatic duplicate charge.
- **Remaining gate:** Retry limits, alert thresholds, human coverage and escalation channels remain open.

## W13-05 — `DispatchEligibleCommunication`

**Working or controlled source:** [[academy-worker-candidate-dispatch-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Communications / source domain.

- **Trigger and minimum inputs:** Committed eligible event, notice intent/version, recipient-purpose reference and attempt identity.
- **Current guard:** Recheck current recipient authority, destination, approved content/channel and event-specific current state immediately before dispatch.
- **Permitted effect and evidence:** Record not attempted, attempted, provider accepted, delivered, failed or unknown only when supported by evidence; source event stays separate.
- **Retry, race and recovery:** A revoked recipient or stale notice is held/suppressed. Unknown send is reconciled before a potentially duplicate external send; no exactly-once claim.
- **Synthetic probe — unexecuted:** Recipient loses case access while queued: no restricted notice is sent to that recipient.
- **Remaining gate:** Provider/channel, callback, template, retry policy and legal basis remain open.

## W13-06 — `CorrelateDeliveryObservation`

**Working or controlled source:** [[academy-communication-delivery-contract-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Communications.

- **Trigger and minimum inputs:** Provider callback/observation, notice attempt reference and protected authenticity evidence.
- **Current guard:** Verify provider authenticity and correlate the exact attempt under selected provider rules; provider acceptance is not delivery or reading.
- **Permitted effect and evidence:** Record an independently evidenced delivery, failure or pending/unknown status with attributable observation reference.
- **Retry, race and recovery:** Deduplicate callbacks and reconcile contradictions; a delayed observation cannot rewrite authoritative business facts or restart invitation time.
- **Synthetic probe — unexecuted:** Provider accepts an invitation email: invitation remains issued, not learner-accepted.
- **Remaining gate:** Provider contracts, event ordering, authentication and retention remain open.

## W13-07 — `ExpirePendingInvitation`

**Working or controlled source:** [[academy-worker-candidate-invitation-expiry-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Organisations.

- **Trigger and minimum inputs:** Issued invitation, current pending state, reservation, original Academy issue/queue instant and trusted decision time.
- **Current guard:** Independently check worker authority and current invitation state; expiry is at or after issue/queue plus 168 elapsed hours.
- **Permitted effect and evidence:** Request the owning guarded transition to expire and release an unaccepted reservation once, preserving the actual winner.
- **Retry, race and recovery:** Acceptance, cancellation and expiry race on the same state; a stale worker must not release an accepted seat or reset the clock.
- **Synthetic probe — unexecuted:** Acceptance commits before expiry; a delayed expiry job cannot release the allocated seat.
- **Remaining gate:** Clock trust, precision, schedule and concurrency mechanism remain open.

## W13-08 — `ReconcileInvitationDelivery`

**Working or controlled source:** [[academy-communication-delivery-invitations-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Organisations / Communications.

- **Trigger and minimum inputs:** Invitation and notice-attempt references, factual delivery evidence and original issue/queue time.
- **Current guard:** Check the invitation’s current state, permitted recipient, source event and current delivery evidence.
- **Permitted effect and evidence:** Report or remediate the actual delivery state separately from invitation validity; an independently authorised new issue has fresh checks and identity.
- **Retry, race and recovery:** Failed or unknown delivery never resets the 168-hour clock; do not blindly resend an uncertain external effect or assume early replacement policy.
- **Synthetic probe — unexecuted:** Email bounces after issue: invitation expiry stays tied to the original issue/queue time.
- **Remaining gate:** Provider retry, reissue policy and recipient communication remain open.

## W13-09 — `ApplyVerifiedPaymentObservation`

**Working or controlled source:** [[academy-worker-candidate-payment-reconciliation-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Payments.

- **Trigger and minimum inputs:** Order/attempt, authenticated provider occurrence and validated transaction evidence reference.
- **Current guard:** Check selected provider authentication, correct order/merchant, applicable amount/currency and current observation state.
- **Permitted effect and evidence:** Record verified, unverified, conflicting or unknown payment evidence; only verified facts can support separately eligible fulfilment.
- **Retry, race and recovery:** Duplicate callbacks cannot duplicate local fulfilment; contradictory or forged observations go to safe review without exposing payloads.
- **Synthetic probe — unexecuted:** One verified callback delivered twice produces one effect for the same occurrence.
- **Remaining gate:** Provider, event uniqueness scope, finance policy and evidence retention remain open.

## W13-10 — `ReconcileUnknownPayment`

**Working or controlled source:** [[academy-worker-candidate-payment-reconciliation-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Payments / authorised finance.

- **Trigger and minimum inputs:** Original payment attempt, provider reference when known, local factual state and reconciliation case.
- **Current guard:** Verify current worker/human authority and query trusted provider evidence under the eventually approved provider contract.
- **Permitted effect and evidence:** Record supported verified paid, verified not paid or still unknown outcome and permitted case reference.
- **Retry, race and recovery:** A timeout after a possible charge remains unknown; do not initiate another potentially non-idempotent charge merely because local status is uncertain.
- **Synthetic probe — unexecuted:** Provider remains unavailable after timeout: do not mark payment failed or charge again.
- **Remaining gate:** Provider evidence, manual reviewer, idempotency guarantees and escalation remain open.

## W13-11 — `ApplyVerifiedPaymentToEntitlement`

**Working or controlled source:** [[academy-commercial-operation-contracts-batch-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Entitlements / Payments.

- **Trigger and minimum inputs:** Verified payment source event/version, purchaser/organisation, target entitlement scope and fulfilment identity.
- **Current guard:** Recheck verified payment, current eligibility, exact buyer/programme and existing effect; service identity and permissions remain scoped.
- **Permitted effect and evidence:** Record an eligible entitlement effect once or factual activation-pending/unknown status, linked to original payment evidence.
- **Retry, race and recovery:** Reprocessing cannot duplicate entitlement; if activation fails, confirmed payment remains separate and no repeat payment is demanded solely for delay.
- **Synthetic probe — unexecuted:** Payment is confirmed while fulfilment fails: payment stays confirmed and access is pending.
- **Remaining gate:** Fulfilment mapping, policy, correction and operational ownership remain open.

## W13-12 — `ApplySponsoredAGAcceptance`

**Working or controlled source:** [[academy-calculation-ag-start-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Organisations / Entitlements.

- **Trigger and minimum inputs:** Valid sponsored prepaid AG acceptance event, learner/account, seat and actual acceptance time.
- **Current guard:** Verify committed acceptance, correct entitlement/organisation and current source; dispatch or invitation issue is not acceptance.
- **Permitted effect and evidence:** Establish attributable sponsored AG start once from valid acceptance and calculate programme expiry under D-603.
- **Retry, race and recovery:** Duplicate or delayed event cannot restart a year; if acceptance evidence or source time is unknown, keep clock reconciliation pending.
- **Synthetic probe — unexecuted:** Same accepted invitation event is delivered twice: one original AG start is retained.
- **Remaining gate:** Time trust, precision, event versioning and corrections remain open.

## W13-13 — `ReconcileDeliberateProgrammeStart`

**Working or controlled source:** [[academy-calculation-fde-fqp-start-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Entitlements / Qualifications.

- **Trigger and minimum inputs:** Original eligible deliberate FDE bundle or paid FQP initiation event, pathway and independently owned eligibility facts.
- **Current guard:** Verify event authenticity, learner account, programme/pathway, current source and eligibility; FDE bundle requires verified full AG completion.
- **Permitted effect and evidence:** Record or reconcile the start anchored to the original deliberate eligible action, not the worker processing time; apply D-603 for the programme year.
- **Retry, race and recovery:** A queued eligibility result, purchase, preview or worker wake-up is not deliberate initiation. Complimentary FQP timing remains open.
- **Synthetic probe — unexecuted:** Bundle purchase exists but no deliberate eligible FDE start: worker creates no FDE clock.
- **Remaining gate:** Initiation evidence, provider/offer applicability and time precision remain open.

## W13-14 — `RefreshSecondaryReminder`

**Working or controlled source:** [[academy-auth-detail-address-lifecycle-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Auth / Communications.

- **Trigger and minimum inputs:** Secondary verification version, last qualifying use and permitted authenticated display context.
- **Current guard:** Apply approved five-day in-app reminder direction using current verification and applicable time evidence; exact clock/qualifying events remain open.
- **Permitted effect and evidence:** Make an appropriate reminder visible while relevant and until re-verification; current status is rechecked at each display.
- **Retry, race and recovery:** A reverified or no-longer-relevant secondary must not receive an obsolete reminder; missing source/time means no invented expiry.
- **Synthetic probe — unexecuted:** Secondary is reverified after reminder enqueue: no stale expiry reminder is shown.
- **Remaining gate:** Timing precision, implementation and accessible presentation remain open.

## W13-15 — `DetermineEligibleRemovalCredit`

**Working or controlled source:** [[academy-worker-candidate-credit-review-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Entitlements / Learning / Organisations.

- **Trigger and minimum inputs:** Formal removal identity, exact programme/version, progress basis, applicable expiry/rule and original FQP pathway.
- **Current guard:** Verify authoritative removal, exact weighted facts and policy; suspension is not removal and standard eligible credit is automatic when prerequisites are established.
- **Permitted effect and evidence:** Calculate the applicable exact full/half/none result and preserve origin once. D-604 gives the specified paid sponsored pre-start case full same-programme credit one year after removal.
- **Retry, race and recovery:** Missing facts or unresolved exact D-604 calendar keep the affected portion pending; no fictional start or duplicate credit. Other cases are not silently included.
- **Synthetic probe — unexecuted:** A duplicate removal event cannot issue a second credit for the same determination.
- **Remaining gate:** Cutoff, D-604 calendar, actual FQP offer and corrections remain open.

## W13-16 — `ReconcileCreditRedemption`

**Working or controlled source:** [[academy-calculation-halves-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Entitlements.

- **Trigger and minimum inputs:** Redemption identity, target programme/pathway, contributor fractions, source expiries and committed outcome evidence.
- **Current guard:** Check current state and permissions and verify all contributors were eligible and strictly before their individual expiry at actual committed redemption (D-605).
- **Permitted effect and evidence:** Record or return the authoritative committed outcome and preserve each contributing origin; an unused later half retains its own expiry.
- **Retry, race and recovery:** A request or reservation before expiry is not commitment; unknown outcome is reconciled without double consumption or retroactive unauthorised reversal.
- **Synthetic probe — unexecuted:** At the expiry instant the earlier unused half cannot be committed; the later unused half remains available until its own expiry.
- **Remaining gate:** Transaction isolation, reservation, pricing and time precision remain open.

## W13-17 — `PropagateApprovedContent`

**Working or controlled source:** [[academy-worker-candidate-content-propagation-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Curriculum / representation owner.

- **Trigger and minimum inputs:** Approved published source/version, applicable human decision, approved representation/destination and current source state.
- **Current guard:** Check exact version and admission/purpose before any transformation; new draft or old review does not approve a changed version.
- **Permitted effect and evidence:** Update only independently approved representation with provenance and separately recorded factual outcome.
- **Retry, race and recovery:** A delayed worker cannot make an older or withdrawn version current; remote object/index operations are reconciled separately.
- **Synthetic probe — unexecuted:** V1 indexing job runs after V1 withdrawal: it cannot activate V1 as current.
- **Remaining gate:** Conversion, destination/provider, index choice and enrolled-version continuity remain open.

## W13-18 — `RetireWithdrawnDerivatives`

**Working or controlled source:** [[academy-retrieval-design-propagation-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Source owner / retrieval operations.

- **Trigger and minimum inputs:** Authorised withdrawal and affected source/version, derived destination references and current lifecycle evidence.
- **Current guard:** Current source-status checks block affected retrieval before asynchronous cleanup; independently verify worker and destination permissions.
- **Permitted effect and evidence:** Track each permitted invalidation/delete action and verified, pending or unknown result, including lawful hold or backup treatment where applicable.
- **Retry, race and recovery:** Unknown external deletion is not confirmed erasure. Delayed publish or restore cannot resurrect the withdrawn version.
- **Synthetic probe — unexecuted:** Deletion request to a processor times out: future permitted use is restricted and processor outcome stays unknown.
- **Remaining gate:** Destination inventory, processor terms, retention, holds and acknowledgements remain open.

## W13-19 — `ReconcileSubmissionEvidence`

**Working or controlled source:** [[academy-human-assessment-intake-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Assessment / protected-file owner.

- **Trigger and minimum inputs:** Submission operation, permitted learner/assessment scope, evidence object/version references and actual commit/receipt state.
- **Current guard:** Check current submission, object integrity, relevant time and rules under independently authorised access; an upload is not a final submission.
- **Permitted effect and evidence:** Resolve accepted, incomplete, pending or unknown only from authoritative evidence and retain eligible pre-expiry submissions for later human review.
- **Retry, race and recovery:** Do not duplicate a submission after lost acknowledgement, invent an acceptance time or make a missing recording an automatic failure.
- **Synthetic probe — unexecuted:** Object upload succeeded but finalisation outcome is unknown: no fabricated accepted receipt.
- **Remaining gate:** Acceptance cutoff, object storage, scanning and reassessment rules remain open.

## W13-20 — `HandoffAssessmentForHumanReview`

**Working or controlled source:** [[academy-worker-candidate-assessment-followup-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Assessment / authorised Quintuple assignment actor.

- **Trigger and minimum inputs:** Valid submission/version, applicable standard, reviewer assignment and required evidence references.
- **Current guard:** Recheck current assigned independent human and protected file scope; FDE requires ZIP, recorded Professional Review and relevant actual run/test evidence.
- **Permitted effect and evidence:** Record factual handoff/readiness for the human; the human independently considers applicable evidence and records the formal outcome.
- **Retry, race and recovery:** Missing or revoked reviewer/evidence stays pending or escalated, not AI decision or automatic fail. Timely submission may be reviewed after programme expiry without general study extension.
- **Synthetic probe — unexecuted:** Reviewer assignment is revoked while handoff waits: no new protected evidence is disclosed through the old assignment.
- **Remaining gate:** Reviewer capacity, secure execution, scheduling and retention remain open.

## W13-21 — `DeliverIssuedCredential`

**Working or controlled source:** [[academy-human-assessment-credential-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Qualifications / Communications.

- **Trigger and minimum inputs:** Authorised issued credential/version, eligible learner identity and permitted delivery intent.
- **Current guard:** Check actual issuance, verified recipient and current independently authorised delivery channel; credential ID is not a grant to private assessment records.
- **Permitted effect and evidence:** Record issuance separately from delivery attempt and actual known delivery status; a former sponsored learner needs independent identity verification.
- **Retry, race and recovery:** Delivery timeout or failure does not undo issuance or justify creating another credential. Reconcile unknown send before unsafe retry.
- **Synthetic probe — unexecuted:** Credential was issued but delivery is unknown: do not issue a second credential or claim receipt.
- **Remaining gate:** Delivery provider, credential verification fields and identity recovery remain open.

## W13-22 — `RouteIndividualPersonaDenial`

**Working or controlled source:** [[academy-worker-candidate-denial-review-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Persona / Nex / Founder.

- **Trigger and minimum inputs:** Unique actual denied persona request/event, bounded context, policy outcome and permissible review reference.
- **Current guard:** Keep actual denial distinct from check failure; verify routing scope and minimise evidence. Related retries may group but every event persists.
- **Permitted effect and evidence:** Route each actual denial via Nex to Founder and record factual routing status; Founder’s decision remains request-specific and separate from execution.
- **Retry, race and recovery:** A queue outage leaves the action denied and review obligation pending; withdrawal stops the underlying action but not its required review.
- **Synthetic probe — unexecuted:** Three related and one unrelated denial retain four events; a failed queue does not turn any into a permit.
- **Remaining gate:** Durability, human review capacity, retention and fallback remain open.

## W13-23 — `ReconcilePausedPersonaWork`

**Working or controlled source:** [[academy-persona-pause-restart-safety-lifecycle-v1.0|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Persona / authorised incident responder.

- **Trigger and minimum inputs:** Authorised pause scope and related action/attempt references, with permitted remote evidence.
- **Current guard:** Check current pause, worker and case scope; stop safely stoppable work without claiming completed or unknown effects were undone.
- **Permitted effect and evidence:** Record unstarted, stopped, completed, unstoppable or unknown outcomes and preserve independent incident/review cases.
- **Retry, race and recovery:** Do not automatically restart or replay denied/withdrawn work. Founder approval and fresh checks are required for restart; unknown external effects need reconciliation.
- **Synthetic probe — unexecuted:** Remote tool outcome remains unknown after pause: no claim of rollback or automatic repeat.
- **Remaining gate:** Pause implementation, provider cancellation and authorised operations remain open.

## W13-24 — `ReconcileApprovedPrivacyDisposition`

**Working or controlled source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Data owner / authorised privacy operations.

- **Trigger and minimum inputs:** Authorised record-specific disposition, exact source/version, hold status and known destination actions.
- **Current guard:** Verify identity, scope, current legal/authorised decision, hold and independently permitted processor action; a request alone is not blanket deletion authority.
- **Permitted effect and evidence:** Track restricted, source removed, derivative cleaned, external pending and backup treatment separately with minimum evidence.
- **Retry, race and recovery:** Unknown processor effect cannot be called deletion complete; hold conflict blocks affected disposal and statutory duties require active human escalation.
- **Synthetic probe — unexecuted:** Local restriction succeeds but external deletion acknowledgement is absent: report external outcome pending/unknown.
- **Remaining gate:** Legal basis, retention, holds, provider terms and staffing remain open.

## W13-25 — `ReconcileQuarantinedRestore`

**Working or controlled source:** [[academy-runbook-backup-restore-and-service-recovery-v1.1|Source design]]; [[academy-worker-candidates-batch-v0.1|worker candidates]]. **Logical owner:** Data owner / authorised recovery operations.

- **Trigger and minimum inputs:** Separately authorised restore/source/target, protected current policy/withdrawal/hold records and reconciliation scope.
- **Current guard:** Keep restore isolated until current source status, revoked grants, holds, deletion decisions and post-backup business effects are independently verified.
- **Permitted effect and evidence:** Record verified scoped reconciliation and unresolved data gaps; service return requires applicable human and safety approvals.
- **Retry, race and recovery:** If current controls or lineage are unavailable, affected restore remains quarantined; never replay old queued charges or resurrect withdrawn content automatically.
- **Synthetic probe — unexecuted:** Restore contains revoked grant and withdrawn fragment: neither becomes usable just because restoration completed.
- **Remaining gate:** Backup plan, key custody, region, RPO/RTO, restore process and actual drills remain open.

## Delivery and completion boundary

The 25 work contracts refine existing requirements; they are not new business rules, a complete workload inventory, an approved job schedule, a selected provider or proof of system operation. D-603 programme-year rules do not alter 168-hour invitation validity or silently settle D-604 credit-duration calculation. D-604’s specified exception and D-605 validity at committed redemption apply at their stated scopes. Optional external review is deferred under D-550, without waiving mandatory duties or independent human assessment. [[academy-tech-pmo-authoring-and-delivery-register-v0.1|The provisional Tech PMO register]] remains the status source; Founder-led frontend/onboarding and approval of the completed Tech PMO precede development in another chat, with separate release decisions.
