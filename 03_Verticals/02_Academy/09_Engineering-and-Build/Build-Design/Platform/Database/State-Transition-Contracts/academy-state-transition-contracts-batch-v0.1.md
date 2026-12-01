---
title: "Academy — State Transition Contracts"
version: "0.1"
status: draft
---

# State transitions — 25 logical contracts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-state-transition-contracts-approval-v1.0|D-630]] approves this batch at its stated working scope; physical schema, implementation and verification remain open.

Following [[academy-domain-event-contracts-approval-v1.0|D-629]], these proposed transition contracts refine the [[academy-lifecycle-flows-batch-v0.1|D-568 lifecycle flows]], [[academy-transaction-invariant-contracts-batch-v0.1|transaction invariants]] and [[academy-domain-event-contracts-batch-v0.1|domain event contracts]]. They make source state, guarded transitions, separate dimensions and race handling explicit without inventing an approved database schema, exhaustive state machine, workflow policy or implemented system. Existing controlled requirements and later decisions prevail.

## Shared transition discipline

State names below are **logical views**, not approved wire enums or a demand for a single column. Separate business state from attempt, provider observation, human review, processing state and unknown knowledge. An unknown response is not evidence that the source moved to success or failure; a correction is attributable history, not silent rewriting. Each owner validates current actor, purpose, scope, current source version and applicable trusted time at commit. For protected actions, unavailable policy or required trace blocks affected work; denial is not the same as unavailable or missing context.

Concurrent transitions on one owned fact must use a separately selected conditional/transactional mechanism or equivalent proven protection; cross-domain and external effects remain independently evidenced and cannot be made atomic merely by naming a transition. Use an authorised scoped operation identity to reconcile retries, and never replay a possibly completed external charge, delivery or tool effect without reconciliation. The required evidence here is a design input, not proof of any existing record or executed test. Product tests, physical constraints, exact authority, exception policies, retention and operator identities remain open.

## S21-01 — Account address association

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Auth.

- **State dimensions:** Candidate dimensions: association lifecycle, per-association proof status and active selection; these are not one combined state.
- **Guarded transitions:** Unassociated → pending only under applicable account/association checks; pending → verified only with that address’s own valid proof and A-first rules; verified address may be selected active under current authority; release follows authorised disassociation.
- **Cross-boundary invariant:** At most two currently associated addresses and at most one active; current association cannot belong to two accounts. A notification is not proof.
- **Race and unknown handling:** Concurrent claims and active-switch attempts must respect capacity/uniqueness; uncertain proof commit is reconciled, not assumed verified. Pending-reservation policy remains open.
- **Required evidence:** Association/version, restricted proof decision and authorised active-switch or release evidence; never general-log the proof.
- **Synthetic probe — unexecuted:** Deliver B notice and submit A proof: B remains unverified; independently valid B proof may verify only under current rules.
- **Remaining gate:** Proof timing, address normalisation, pending reservations, recovery and physical constraints.

## S21-02 — Scoped role assignment

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Auth / authorised human assigner.

- **State dimensions:** Candidate assignment states: absent, active, revoked; template/version, subject and scope are distinct facts.
- **Guarded transitions:** Absent → active only via authorised human assignment of an approved template and exact scope; active → revoked via an authorised scoped transition; corrections retain attributable history.
- **Cross-boundary invariant:** Reporting lines and persona recommendation are not role grants; qualification alone is not an operational assignment.
- **Race and unknown handling:** Assign versus revoke or stale event needs a source-version check; a stored prior result requires current permission before disclosure.
- **Required evidence:** Approved template version, human assigner, subject/scope and revocation evidence.
- **Synthetic probe — unexecuted:** A role is revoked after an operation commits: later result lookup using the old role is not automatically authorised.
- **Remaining gate:** Delegation, correction semantics, session invalidation and physical enforcement.

## S21-03 — Organisation verification

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Organisations / authorised review actor.

- **State dimensions:** Candidate states: pending review, approved or not approved; later suspension/correction is separately evidenced rather than assumed.
- **Guarded transitions:** Pending → approved or not approved only on an applicable authoritative decision; any subsequent state correction or restriction requires its own authorised transition.
- **Cross-boundary invariant:** An email domain, submitted document or elapsed time does not establish verified organisation status; sponsor and learner account rights remain separate.
- **Race and unknown handling:** An older approval event cannot override a later restriction. Unknown review evidence blocks affected issue/purchase actions rather than fabricating a rejection.
- **Required evidence:** Decision reference, responsible authority, scope, source version and restricted evidence reference.
- **Synthetic probe — unexecuted:** A pending organisation’s review takes longer than expected: it does not become verified automatically.
- **Remaining gate:** Review workflow, exception authority, notifications and correction policy.

## S21-04 — Seat reservation and allocation

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]]. **Logical owner:** Organisations.

- **State dimensions:** Candidate claim lifecycle: unclaimed capacity → reserved → allocated or released; one seat can support more than one programme entitlement.
- **Guarded transitions:** Unclaimed → reserved only with verified organisation, paid scope, authority and capacity; reserved → allocated on valid acceptance; reserved → released on winning cancellation/expiry; allocated release follows separately authorised lifecycle.
- **Cross-boundary invariant:** Available capacity is not an entitlement or delivery confirmation; seat remains while another valid programme entitlement remains.
- **Race and unknown handling:** Concurrent last-seat reservation must not exceed capacity; losing expiry cannot release an accepted allocation and duplicate release has no second effect.
- **Required evidence:** Pool revision, claim reference, invitation/acceptance transition and actual seat outcome.
- **Synthetic probe — unexecuted:** Two issuers contend for one seat: at most one reservation succeeds.
- **Remaining gate:** Capacity adjustment policy, isolation mechanism and allocated-seat release details.

## S21-05 — Sponsored invitation

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]]. **Logical owner:** Organisations.

- **State dimensions:** Candidate states: pending, accepted, expired, cancelled. Notification status is a separate dimension.
- **Guarded transitions:** Issue commits pending with original Academy issue/queue instant and claim; pending → accepted strictly before 168 elapsed hours when all conditions pass; pending → expired at/after boundary or → cancelled under authority.
- **Cross-boundary invariant:** Exactly one valid terminal outcome for a pending invitation; sponsor prepaid AG starts at actual valid acceptance, not issue, provider acceptance or delivery.
- **Race and unknown handling:** Acceptance/cancel/expiry race on the same invitation and claim; unknown commit is reconciled. Delivery failure never resets time and a fresh issue needs fresh checks.
- **Required evidence:** Issue/queue timestamp, terminal transition and claim plus separate notice attempt evidence.
- **Synthetic probe — unexecuted:** At exact issue plus 168 hours, no new acceptance commits; stale expiry cannot undo an earlier accepted allocation.
- **Remaining gate:** Time source/precision, early reissue and transaction implementation.

## S21-06 — Payment attempt and evidence

**Source:** [[academy-physical-proposal-payment-v0.1|Controlled or working design]]. **Logical owner:** Payments.

- **State dimensions:** Candidate attempt facts: initiated, external outcome uncertain, verified paid, verified not paid or conflicting; order and entitlement are separate.
- **Guarded transitions:** Initiated → verified paid only from authenticated matching provider evidence; initiated → uncertain on timeout/missing evidence; uncertain → verified outcome only on trusted reconciliation. Conflicts route to review.
- **Cross-boundary invariant:** A client claim, order, request acceptance or callback arrival alone is not verified payment; verified paid does not itself prove entitlement activation.
- **Race and unknown handling:** After a possible external charge do not retry unsafely. Duplicate callbacks and out-of-order observations do not create duplicate payments or silently erase conflict.
- **Required evidence:** Order/attempt, protected provider observation, verification decision and separate fulfilment link.
- **Synthetic probe — unexecuted:** Provider charges then connection fails: attempt stays unknown until trusted reconciliation, with no second automatic charge.
- **Remaining gate:** Provider event identity, finance policy, corrections and evidence retention.

## S21-07 — Entitlement fulfilment

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Entitlements / Payments.

- **State dimensions:** Candidate fulfilment dimensions: verified source fact, activation pending/unknown, active or restricted entitlement; each is independently evidenced.
- **Guarded transitions:** Verified paid evidence → eligible activation intent only after scope/eligibility checks; pending → active on authoritative entitlement commit; policy-controlled suspension/removal is separate.
- **Cross-boundary invariant:** Confirmed payment remains confirmed if activation fails. One source fact cannot create duplicate equivalent entitlements, and an entitlement is not a programme start in every bundle component.
- **Race and unknown handling:** Duplicate events or a lost acknowledgement reconcile by source/operation identity; uncertain activation is not proof of failed payment.
- **Required evidence:** Verified payment fact, entitlement reference/version and activation result.
- **Synthetic probe — unexecuted:** Verified payment with temporarily failed activation stays paid and pending rather than requesting payment again.
- **Remaining gate:** Entitlement mapping, concurrency, corrections and approved commercial terms.

## S21-08 — Programme start and expiry

**Source:** [[academy-build-clock-and-credit-lifecycle-matrix-v0.1|Controlled or working design]]. **Logical owner:** Entitlements.

- **State dimensions:** Candidate dimensions: not started or original start recorded, calculated expiry and current access; suspension/removal are independent lifecycle facts.
- **Guarded transitions:** Direct AG records actual evidenced purchase; sponsored prepaid AG records valid invitation acceptance; eligible bundle FDE and paid FQP record deliberate learner initiation. Each start is recorded once with source.
- **Cross-boundary invariant:** D-603 uses Asia/Kolkata same local date/time next year with Feb 29 → Feb 28; access valid strictly before expiry. Invitation 168 hours and D-604 credit duration are separate.
- **Race and unknown handling:** Replay, delayed event or suspension cannot silently restart the year; missing anchor or clock evidence remains unknown and needs authorised review.
- **Required evidence:** Source and original instant, rule version, time-zone conversion, calculated expiry and any controlled correction.
- **Synthetic probe — unexecuted:** Paid FQP started 2028-02-29 10:00 Asia/Kolkata expires 2029-02-28 10:00; duplicate start changes nothing.
- **Remaining gate:** Precision, trusted clock, correction authority and complimentary FQP timing.

## S21-09 — Suspension and formal removal

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Organisations / Entitlements.

- **State dimensions:** Candidate entitlement lifecycle: active, suspended, restored, formally removed; permitted operations and scope are separate from a clock.
- **Guarded transitions:** Active → suspended and suspended → restored only under authorised current conditions; eligible formal removal creates a distinct scoped event. Removal credit is separately determined.
- **Cross-boundary invariant:** Suspension is not formal removal and does not itself create credit, pause a clock or remove other programmes. Seat persists while another valid programme entitlement remains.
- **Race and unknown handling:** Concurrent restoration/removal resolves against current version; stale restoration cannot revive a later removal. An unknown credit determination is not a removal failure.
- **Required evidence:** Transition actor, exact programme scope, original clock and separate removal/credit evidence.
- **Synthetic probe — unexecuted:** Suspend and restore AG while FDE is active: no new clock, no automatic credit and no unrelated FDE removal.
- **Remaining gate:** Grounds, notices, restoration, removal reversal and authority.

## S21-10 — Learning activity and progress

**Source:** [[academy-learning-assessment-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Learning.

- **State dimensions:** Candidate facts: recorded qualifying event, derived progress snapshot and later correction; progress is not assessment decision.
- **Guarded transitions:** An approved qualifying activity with correct learner/programme/version and evidence becomes recorded; snapshot changes from distinct valid facts under the selected calculation; corrections are attributable.
- **Cross-boundary invariant:** Personal and sponsored progress remain separate; activity, progress, formal human outcome and credential are different facts.
- **Race and unknown handling:** A repeated event or response retry cannot double apply. Out-of-order corrections must not overwrite a newer authoritative record.
- **Required evidence:** Activity occurrence, programme/unit versions, evidence, snapshot basis and correction trace.
- **Synthetic probe — unexecuted:** A committed save is replayed after lost acknowledgement: only one qualifying effect remains, with no formal pass.
- **Remaining gate:** Qualifying events, correction policy, exact unit mappings and cutoff.

## S21-11 — Removal-credit determination

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Entitlements / authorised commercial owner.

- **State dimensions:** Candidate determination states: evidence pending, eligible full, eligible half, no credit, or review/correction; credit issuance and redemption are separate.
- **Guarded transitions:** Authorised formal removal plus verified progress supports standard bands ≤20% full, >20–50% half, >50% none; specified D-604 paid sponsored pre-start cases with no paid unit completed use their exception.
- **Cross-boundary invariant:** D-604 covers paid sponsored FDE bundle or paid sponsored FQP only, full same-programme credit one year after removal, with same FQP/original pathway. No fictional start or automatic cash refund.
- **Race and unknown handling:** Unknown progress, material source evidence or exact D-604 expiry calculation remains pending for the affected decision; duplicate processing does not issue multiple credits.
- **Required evidence:** Formal removal, paid-unit basis and rule version, exception evidence, approved determination and separate credit origin.
- **Synthetic probe — unexecuted:** At 17 of 34 qualifying FDE units the standard determination is half credit; D-604 calendar calculation remains open for its exception.
- **Remaining gate:** Progress cutoff, precise D-604 calendar calculation, valuation and correction.

## S21-12 — Credit fraction and redemption

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlled or working design]]. **Logical owner:** Entitlements.

- **State dimensions:** Candidate fraction states: available, consumed, expired; reservation if introduced is a separate unresolved mechanism and each half retains its own expiry.
- **Guarded transitions:** Available → consumed only on an authorised committed same-programme redemption while every contributing fraction is valid strictly before its own expiry; available → expired at its expiry boundary.
- **Cross-boundary invariant:** Two valid eligible halves may combine; FQP must match the original programme and faculty/assessor/combined pathway; an unused later half survives the earlier half’s expiry.
- **Race and unknown handling:** Two concurrent redemptions cannot consume the same fraction twice; a pre-expiry request or reservation does not prove valid committed redemption.
- **Required evidence:** Origin, programme/pathway, each individual expiry, actual commit instant and contributor/consumption evidence.
- **Synthetic probe — unexecuted:** Half A expires at 10:00 and B at 11:00; at 10:00 combined redemption cannot commit and unused B survives.
- **Remaining gate:** Value, reservation, external payment coupling, isolation and timestamp precision.

## S21-13 — Curriculum version and publication

**Source:** [[academy-physical-proposal-content-v0.1|Controlled or working design]]. **Logical owner:** Curriculum / authorised source owner.

- **State dimensions:** Candidate dimensions: source version, review decision and publication/withdrawal; draft and a previously published version may coexist.
- **Guarded transitions:** A specific candidate version is reviewed; that same version may be published under authorised policy; published → withdrawn only through an authorised scoped decision.
- **Cross-boundary invariant:** V1 review never approves edited V2; database lesson text is authoritative and a derivative or object key is not a publication decision.
- **Race and unknown handling:** A delayed publication or stale index cannot override later withdrawal; unknown rights, source version or review holds affected use.
- **Required evidence:** Source/version, exact review, publication/withdrawal decision and derivative references.
- **Synthetic probe — unexecuted:** After V1 approval edit content to V2: V2 cannot be published using V1 approval.
- **Remaining gate:** Version transition, source rights, asset access and review assignment.

## S21-14 — Protected artifact staging

**Source:** [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Domain owner / file service.

- **State dimensions:** Candidate object dimensions: intended, staged, checking, available to authorised domain, quarantined/rejected, disposition separately tracked.
- **Guarded transitions:** Authorised intent permits bounded staging; staged → usable only after required selected validations and separately authorised domain linkage; restrictions or disposal use independent lifecycle controls.
- **Cross-boundary invariant:** Uploaded bytes, scan success, assessment submission and publication are separate facts; link or object ID is not an access grant.
- **Race and unknown handling:** Partial upload, unavailable scan or unknown storage commit cannot be marked ready; current authority is rechecked at read and the bearer-link revocation limit is explicit.
- **Required evidence:** Intent, exact object version/integrity, required validation outcomes and domain reference; no sensitive contents in ordinary logs.
- **Synthetic probe — unexecuted:** Upload succeeds but finalisation never commits: there is no accepted assessment submission.
- **Remaining gate:** Scanning policy, content limits, signed-link requirements, provider and retention.

## S21-15 — Assessment submission

**Source:** [[academy-human-assessment-intake-v0.1|Controlled or working design]]. **Logical owner:** Assessment.

- **State dimensions:** Candidate attempt facts: draft evidence, finalisation pending/unknown, committed submission and separately authorised correction or resubmission.
- **Guarded transitions:** A permitted learner finalises exact ready evidence versions under applicable rules; only an actual committed finalisation establishes a submission and receipt.
- **Cross-boundary invariant:** Upload time is not submission acceptance, and timely evidence may be reviewed after expiry without extending general study access.
- **Race and unknown handling:** Uncertain commit is reconciled before retry; missing evidence or recording is not automatically a formal fail, and correction cannot silently replace a reviewed version.
- **Required evidence:** Assessment/attempt, evidence versions, actual receipt evidence, source version and correction history.
- **Synthetic probe — unexecuted:** Upload completes before cutoff but commit status is unknown: do not assert timely acceptance based on upload alone.
- **Remaining gate:** Cutoff/precision, correction, resubmission, integrity and secure evidence access.

## S21-16 — Independent reviewer assignment

**Source:** [[academy-human-assessment-assignment-v0.1|Controlled or working design]]. **Logical owner:** Assessment / authorised assignment actor.

- **State dimensions:** Candidate states: assignment absent, active, revoked or completed; qualification and human role are independent facts.
- **Guarded transitions:** Absent → active only for an eligible independent human explicitly assigned under applicable assessment rules; active → revoked or completed by an authorised factual transition.
- **Cross-boundary invariant:** A reviewer cannot assess their own work, and a faculty qualification or persona suggestion alone is not a current assignment.
- **Race and unknown handling:** Reassignment/revocation versus handoff requires fresh assignment and file checks; stale events cannot open evidence to an old reviewer.
- **Required evidence:** Assignment, human eligibility/independence, scope, applicable standard and revocation history.
- **Synthetic probe — unexecuted:** Assignment is revoked while evidence handoff waits: old reviewer cannot receive new protected evidence.
- **Remaining gate:** Assignment authority, reviewer capacity, conflict resolution and reassignment.

## S21-17 — Human assessment decision

**Source:** [[academy-human-assessment-decision-v0.1|Controlled or working design]]. **Logical owner:** Assessment / assigned independent human.

- **State dimensions:** Candidate states: evidence ready or incomplete, human decision recorded, correction/review under separate policy. Automated advice is not a decision state.
- **Guarded transitions:** Only a currently authorised independent human records the formal outcome against the applicable standard and exact evidence; later correction retains attribution and prior history.
- **Cross-boundary invariant:** For FDE, project ZIP and recorded Professional Review are considered together across FC1–FC8, including relevant actual run/test evidence; no automatic average or mandatory live demo.
- **Race and unknown handling:** Concurrent corrections and stale assignment must not rewrite a newer outcome; missing evidence stays pending for authorised resolution, not fabricated pass/fail.
- **Required evidence:** Human assignment, standard/version, exact evidence versions, actual run/test provenance and protected decision reference.
- **Synthetic probe — unexecuted:** A model recommends pass but no independent human decision exists: no formal outcome is asserted.
- **Remaining gate:** Review workflow, correction/appeal, execution isolation and human staffing.

## S21-18 — Programme completion evaluation

**Source:** [[academy-handoff-completion-eligibility-v0.1|Controlled or working design]]. **Logical owner:** Assessment / Learning.

- **State dimensions:** Candidate states: required facts incomplete, completion verified or correction pending; credential issuance and FDE initiation remain separate.
- **Guarded transitions:** A programme becomes verified complete only after all applicable learning and formal human assessment evidence is verified for the same learner and programme/version.
- **Cross-boundary invariant:** Verified full AG completion supports eligible bundle FDE even if its certificate is pending; completion alone does not initiate FDE or assign a role.
- **Race and unknown handling:** Stale progress or out-of-order human decision cannot overwrite a later correction; an unknown component leaves evaluation pending.
- **Required evidence:** Qualifying learning facts, independent formal outcome, programme/version and authorised evaluation reference.
- **Synthetic probe — unexecuted:** Full AG completion and pending certificate: eligibility may pass but no FDE start exists until deliberate initiation.
- **Remaining gate:** Rule versioning, correction impact and detailed completion calculation.

## S21-19 — Credential issuance and delivery

**Source:** [[academy-human-assessment-credential-v0.1|Controlled or working design]]. **Logical owner:** Qualifications / Communications.

- **State dimensions:** Candidate dimensions: completion/qualification, issuance state and delivery attempts/observations; they must not be collapsed.
- **Guarded transitions:** Eligible verified outcome → issued credential by authorised action; delivery → attempted/accepted/delivered/failed/unknown only as independently evidenced.
- **Cross-boundary invariant:** Issuance is not delivery or proof of reading. Qualification does not automatically assign a role, and verification must not reveal raw assessment evidence.
- **Race and unknown handling:** Unknown delivery cannot trigger duplicate issuance. Conflicting delivery observations are reconciled without rewriting original credential issue.
- **Required evidence:** Completion/qualification reference, credential ID/version, issue evidence and separate provider observations.
- **Synthetic probe — unexecuted:** Credential issued and provider timeout: one issued credential, delivery unknown.
- **Remaining gate:** Recipient verification, public disclosure fields, corrections, provider and revocation policy.

## S21-20 — Persona task and external action

**Source:** [[academy-persona-support-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Persona coordination / relevant tool owner.

- **State dimensions:** Candidate task facts: requested, authorised/pending, stopped, completed, failed or unknown; external tool effect has its own factual status.
- **Guarded transitions:** Request → permitted task only after current actor/persona/source/tool/consent checks and required trace; completion requires actual evidence of the relevant effect.
- **Cross-boundary invariant:** Proposal, queued task or model response is not proof of an external action. Distinguish actual denial from unavailable policy and missing context.
- **Race and unknown handling:** On withdrawal stop safely stoppable work while preserving independent denial review; possible remote effects are reconciled before unsafe repeat.
- **Required evidence:** Task/actor/purpose, authorised boundary, protected trace, external attempt and factual result references.
- **Synthetic probe — unexecuted:** Remote action times out after possible execution: outcome remains unknown, not falsely failed or automatically repeated.
- **Remaining gate:** Model/tool selection, trace durability, cancellation and operating ownership.

## S21-21 — Individual denial review

**Source:** [[academy-persona-denial-review-lifecycle-v1.0|Controlled or working design]]. **Logical owner:** Persona / Nex / Founder.

- **State dimensions:** Candidate dimensions: actual denial, routing pending/accepted/unknown, request-specific Founder decision, separately rechecked action.
- **Guarded transitions:** Each actual denial creates an individual durable review obligation and stays denied; Nex routes to Founder; decision is recorded by Founder for that request; later action needs independent checks.
- **Cross-boundary invariant:** Grouped related retries retain every underlying event. Withdrawal stops the underlying task but does not erase review; policy outage or missing context is not an actual denial.
- **Race and unknown handling:** Route retries cannot duplicate or drop original obligations; unavailable queue leaves review pending. Founder approval cannot override privacy or current consent.
- **Required evidence:** Distinct denial, route attempts, Founder decision, current checks and actual action evidence.
- **Synthetic probe — unexecuted:** Three related and one unrelated actual denial produce four review obligations; a service timeout is not a fifth denial.
- **Remaining gate:** Grouping, review capacity, fallback, evidence retention and exact implementation.

## S21-22 — Scoped safety pause and restart

**Source:** [[academy-persona-pause-restart-safety-lifecycle-v1.0|Controlled or working design]]. **Logical owner:** Authorised safety control owner / Founder.

- **State dimensions:** Candidate control states: active, paused, restart authorised; per-action states remain independently tracked.
- **Guarded transitions:** Applicable authority can pause an identified scope; paused → active only after Founder approval and fresh required checks under the controlled lifecycle.
- **Cross-boundary invariant:** Pause blocks affected new work but cannot retroactively undo completed or unstoppable external actions; restart is not automatic after a timeout.
- **Race and unknown handling:** Unknown in-flight effect is reconciled before replay; unavailable control state blocks affected action and a stale restart cannot override newer pause.
- **Required evidence:** Pause scope/decision, in-flight action outcomes, Founder restart approval and fresh policy evidence.
- **Synthetic probe — unexecuted:** Tool outcome is unknown during pause: it is neither reported rolled back nor replayed automatically.
- **Remaining gate:** Control implementation, cancellation, approval identity and operational coverage.

## S21-23 — Privacy disposition by destination

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Controlled or working design]]. **Logical owner:** Data owner / authorised privacy operations.

- **State dimensions:** Candidate per-destination states: not decided, authorised/pending, restricted or removed where evidenced, held, unknown; primary, derived, processor and backup states are separate.
- **Guarded transitions:** A verified request is evaluated by qualified/authorised humans for exact record scope, obligations and holds; only an approved action proceeds against each destination.
- **Cross-boundary invariant:** A request is not blanket deletion authority. Personalisation withdrawal does not erase separately governed progress, assessment or audit.
- **Race and unknown handling:** A newly applicable hold blocks the affected destructive action; an unacknowledged external disposition remains unknown and statutory obligations are actively escalated.
- **Required evidence:** Case decision, identity/representation verification, exact source version, hold and independently evidenced destination outcomes.
- **Synthetic probe — unexecuted:** Source removed but processor acknowledgement absent: external action remains pending/unknown; no total deletion claim.
- **Remaining gate:** Applicable law, legal basis, retention, deadlines, holds, processor duties and staffing.

## S21-24 — Notice delivery observations

**Source:** [[academy-communication-delivery-contract-v0.1|Controlled or working design]]. **Logical owner:** Communications.

- **State dimensions:** Candidate dimensions: notice intent, provider attempt and independently evidenced observations such as accepted, delivered, failed or unknown; these may be successive facts, not one exclusive business state.
- **Guarded transitions:** Committed permitted event may create notice intent; authorised dispatch creates attempt; authenticated and correlated provider observation updates factual delivery evidence.
- **Cross-boundary invariant:** Provider acceptance is not delivery/read, invitation acceptance or payment; message status cannot restart an invitation clock.
- **Race and unknown handling:** Duplicate or conflicting callbacks are reconciled by attempt/observation identity; unknown external send is not blindly repeated.
- **Required evidence:** Source event, allowed recipient/purpose, attempt and authenticated observation reference, without raw message content in general logs.
- **Synthetic probe — unexecuted:** Provider accepts an invitation email with no later evidence: do not assert delivery or learner acceptance.
- **Remaining gate:** Provider contracts, correlation, retention, templates, retry and channels.

## S21-25 — Restore quarantine and release

**Source:** [[academy-runbook-backup-restore-and-service-recovery-v1.1|Controlled or working design]]. **Logical owner:** Data owner / authorised recovery operations.

- **State dimensions:** Candidate restore states: authorised, isolated/restored, reconciling, release approved or held; current policies, holds and side effects remain separate source facts.
- **Guarded transitions:** Only separately authorised recovery restores into isolated scope; reconcile current source lineage, restrictions, holds and post-backup effects before applicable human approval for service return.
- **Cross-boundary invariant:** Restored bytes are not current authorisation, a completed deletion or permission to replay old work; backup existence does not prove recoverability.
- **Race and unknown handling:** Missing current controls or unknown external effect keeps affected scope quarantined; a rollback cannot undo remote charges or sent notices.
- **Required evidence:** Approved source/target, restoration evidence, reconciliation results, unresolved gaps and release decision.
- **Synthetic probe — unexecuted:** Backup contains a revoked grant and withdrawn source: neither is usable merely because restore completes.
- **Remaining gate:** Backup plan, keys, RPO/RTO, reconciliation method, authorities and actual drills.

## Scope and authority

The 25 proposed contracts are not an exhaustive inventory, final state schema, implemented controls or a project-completion percentage. D-603 programme-year calculation, the invitation’s 168-hour elapsed boundary, the specified D-604 pre-start exception and D-605 validity at committed redemption must not be conflated. Privacy/legal duties, independent human assessment, each actual persona-denial review and Founder-approved restart remain. Technology and detailed infrastructure still require decisions. Explicit Founder approval of completed Tech PMO and the separate frontend/onboarding discussion precede development in another chat; release is separately decided.
