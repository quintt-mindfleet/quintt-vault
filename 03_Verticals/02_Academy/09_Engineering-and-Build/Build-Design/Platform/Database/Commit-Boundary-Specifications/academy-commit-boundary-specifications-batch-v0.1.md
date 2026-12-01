---
title: "Academy — Commit Boundary Specifications"
version: "0.1"
status: draft
---

# Commit boundaries — 25 transaction specifications

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-commit-boundary-specifications-approval-v1.0|D-633]] approves this batch at its stated working scope; SQL, isolation, ownership and verification remain open.

Following [[academy-record-access-enforcement-approval-v1.0|D-632]], these proposed transaction cuts refine [[academy-transaction-boundaries-batch-v0.1|D-572 logical boundaries]], [[academy-transaction-invariant-contracts-batch-v0.1|D-615 invariants]], [[academy-record-integrity-specifications-batch-v0.1|record integrity]] and [[academy-state-transition-contracts-batch-v0.1|state transitions]]. Each names a candidate local commit set, separate effects, current guard, adversarial interleaving, recovery and unexecuted verification. They are working design proposals, not selected SQL, isolation level, broker, provider, staffing, physical schema, executed test or authority to develop. Controlled decisions and later amendments prevail.

## Interpretation of atomicity and concurrent authority

A **local cut** identifies facts that must be coherent for the named outcome. Commit them in an approved shared transaction only when the actual chosen physical ownership permits it; otherwise a separately designed and verified equivalent must preserve the same observable invariants and recoverability. Do not report a whole multi-record operation as confirmed while a required local part is unknown. Remote providers, object stores, model/tool calls and independent domains cannot be made atomic merely by naming them in a cut. Persist factual state and required recoverable intent together or prove an equivalent; consumers independently validate current source, scope and authority. No automatic exactly-once guarantee follows from an outbox or queue.

The authoritative decision point, trusted clock and source revision must be defined for each selected design. Recheck current actor, role, relationship, explicit restriction, consent, entitlement, source state and required trace at the relevant protected use/commit. A preflight check or stored response alone is not authority; a missing required dependency is indeterminate and blocks the affected protected effect, not a fabricated denial. Actual persona denials retain individual Nex-to-Founder review obligations. Where authority/evidence is in another independently committed system, define its consistency and revocation treatment explicitly; a local transaction does not freeze remote state. Resolve uncertain local commits from the owning record and uncertain external effects from reliable provider/tool evidence before unsafe replay. Tests below are synthetic and **unexecuted**.

## T24-01 — Verify a secondary address

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Auth.

- **Candidate local cut:** In a candidate local commit, conditionally bind the exact B-association proof decision, verification state, operation result and required trace to the current account/version; keep approved B2B organisation evidence linked.
- **Separate effects:** Challenge delivery and verification provider effects are outside the commit. A notice accepted or delivered is not proof B is verified.
- **Guard at relevant decision point:** Recheck A-first proof, B’s own proof, current B2B approval, associated-address limits and current authority at the protected transition.
- **Competing interleaving:** An association is released or organisation approval revoked between challenge and commit: a stale verification must not reactivate it.
- **Unknown and recovery:** After lost acknowledgement inspect the exact proof/association outcome; no proof secret is placed in generic logs or replayed blindly.
- **Candidate verification — unexecuted:** V18-02: A proof plus B delivery is not B verification; B’s own valid proof may pass only with current conditions.
- **Remaining gate:** Proof timing, pending reservation, canonicalisation, transaction mechanism and verification provider.

## T24-02 — Switch active address

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Auth.

- **Candidate local cut:** Conditionally change the active selection from current A to eligible verified B and record the account-scoped result and required trace as one protected local transition.
- **Separate effects:** Email delivery and later re-verification are external/separate; a previous message to A is not rewritten.
- **Guard at relevant decision point:** Verify secure current session, exact associations, B verification/unexpired status, B2B approval and any required policy at commit.
- **Competing interleaving:** Two switches or B’s expiry/withdrawal contend on current account and association versions; at most one active selection survives.
- **Unknown and recovery:** On uncertain local commit read authorised actual active state; if eligibility is unknown, do not assert a successful switch.
- **Candidate verification — unexecuted:** Two simultaneous switches cannot leave two active addresses; an expired secondary cannot be selected as verified by stale state.
- **Remaining gate:** Expiry clock/precision, session rules, transaction design and controlled recovery.

## T24-03 — Revoke scoped role against queued work

**Source:** [[academy-record-access-enforcement-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Auth / affected domain.

- **Candidate local cut:** Commit attributable scoped revocation and a recoverable propagation intent, or a proven equivalent, in the Auth-owned boundary; the later domain mutation is separately guarded.
- **Separate effects:** Cached sessions, message delivery and other domain stores cannot be assumed atomically updated with revocation.
- **Guard at relevant decision point:** A protected action must check current assignment and applicable source authority at its actual commit; identify exact scope and explicit restrictions.
- **Competing interleaving:** Work was queued under a role that is revoked before the protected use: stale queued context must not provide the removed authority.
- **Unknown and recovery:** When current authority cannot be established, hold affected action and reconcile; do not infer absence of revocation from a missing event.
- **Candidate verification — unexecuted:** V18-03: revoked actor cannot use an old result or create a new mutation without separate current permission.
- **Remaining gate:** Revocation propagation, cross-boundary consistency, privileged roles and session controls.

## T24-04 — Reserve the final seat and issue

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]]. **Logical owner:** Organisations.

- **Candidate local cut:** Guard the pool/claim and commit the winning reservation, pending invitation, original issue/queue instant and required notice intent together or with a proven equivalent recovery boundary.
- **Separate effects:** Provider email and delivery cannot participate in the local commit; notification status remains independently evidenced.
- **Guard at relevant decision point:** Verify actor delegation, organisation verification, approved paid scope and unreserved capacity against the relevant current version.
- **Competing interleaving:** Two authorised issuers contend for one seat; a count-before-insert race must not let both commit.
- **Unknown and recovery:** A lost response is resolved from the scoped operation and source state; failed or unknown email never restarts invitation time.
- **Candidate verification — unexecuted:** V18-04: at most one reservation for one capacity unit, no invented delivery.
- **Remaining gate:** Capacity model, isolation/locking, exact issue instant and notification policy.

## T24-05 — Accept invitation and anchor sponsored AG

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]]. **Logical owner:** Organisations / Entitlements.

- **Candidate local cut:** Under the approved shared local boundary, conditionally commit the invitation’s accepted transition, allocation and relevant sponsored AG acceptance/start evidence with required trace/intent; if domains cannot share this boundary, the alternative must prove coherent recoverability before success is claimed.
- **Separate effects:** Email delivery, provider callbacks and unrelated programme starts remain separate; acceptance is not dependent on delivery confirmation.
- **Guard at relevant decision point:** At the authorised acceptance decision point recheck the exact pending invitation, claimant, seat, eligibility and trusted time strictly before issue/queue plus 168 elapsed hours.
- **Competing interleaving:** Acceptance races with expiry/cancellation or relationship revocation; only one terminal transition may win and stale expiry must not release an accepted seat.
- **Unknown and recovery:** If commit is unknown, resolve the invitation, claim and start source consistently; retry cannot issue another seat or reset AG start.
- **Candidate verification — unexecuted:** V18-05 and V18-06: at expiry no acceptance; a valid earlier acceptance survives a later stale expiry.
- **Remaining gate:** Ownership, shared transaction or proven equivalent, source time precision and concurrency strategy.

## T24-06 — Expire or cancel pending invitation

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]]. **Logical owner:** Organisations.

- **Candidate local cut:** Conditionally transition only a still-pending invitation to expired/cancelled, release its unaccepted reservation once, and record the appropriate local evidence/intent.
- **Separate effects:** Notification delivery is separate; no remote mail observation dictates the winning seat transition.
- **Guard at relevant decision point:** Check worker/actor authority, source state and for expiry trusted time at or after original issue/queue plus 168 hours.
- **Competing interleaving:** Acceptance commits while expiry work waits: expiry sees non-pending state and cannot release the allocated claim.
- **Unknown and recovery:** If result is unknown, read the authoritative transition/claim before repeat; a second release is not a new business result.
- **Candidate verification — unexecuted:** V18-06: accept/cancel/expire produce one coherent terminal outcome and no double release.
- **Remaining gate:** Expiry cadence, clock trust, cancellation rights and concurrency.

## T24-07 — Ingest verified provider observation

**Source:** [[academy-transaction-payment-reconcile-v0.1|Controlled or working design]]. **Logical owner:** Payments.

- **Candidate local cut:** After authenticating and correlating provider evidence, commit the observation/dedup identity, verified payment fact if warranted, and required fulfilment intent/evidence in one local boundary or proven equivalent.
- **Separate effects:** Provider charge and entitlement activation are external or separately owned effects, not part of the local observation transaction.
- **Guard at relevant decision point:** Check provider/merchant, actual attempt/order, amount/currency, authenticity and current state; an unverified or conflicting event cannot establish payment.
- **Competing interleaving:** Duplicate or out-of-order callbacks race on a provider-scoped occurrence; one verified occurrence must not create duplicate local payment facts.
- **Unknown and recovery:** If provider or local result is uncertain, reconcile actual facts before unsafe retry; contradictory evidence requires authorised review.
- **Candidate verification — unexecuted:** V18-07: external charge with lost response stays unknown and duplicate verified callback does not multiply payment.
- **Remaining gate:** Provider event uniqueness/authentication, evidence retention and transaction mechanism.

## T24-08 — Apply verified payment to entitlement

**Source:** [[academy-handoff-verified-payment-v0.1|Controlled or working design]]. **Logical owner:** Entitlements / Payments.

- **Candidate local cut:** Consumer conditionally commits eligible entitlement effect, source/fulfilment link and consumer receipt or equivalent recoverable record in the entitlement-owned local boundary.
- **Separate effects:** Verified payment fact was committed separately; no entitlement rollback may silently change provider charge or payment history.
- **Guard at relevant decision point:** Read trusted current payment fact, exact buyer/programme, applicable offer and existing fulfilment; independently check worker/service scope.
- **Competing interleaving:** Two deliveries of the same verified fact contend for the same fulfilment; a newer revocation or conflict is not overwritten by stale grant.
- **Unknown and recovery:** Activation failure leaves verified payment intact. Reconcile existing activation before retry; do not charge again solely for delay.
- **Candidate verification — unexecuted:** V18-08: confirmed payment plus activation outage yields paid/pending, then one eligible entitlement after recovery.
- **Remaining gate:** Fulfilment uniqueness, source version semantics, activation corrections and monitoring.

## T24-09 — Record direct AG purchase start

**Source:** [[academy-transaction-programme-start-v0.1|Controlled or working design]]. **Logical owner:** Entitlements.

- **Candidate local cut:** Commit one original AG start fact with evidenced purchase anchor, calculation rule, scope and required local evidence/intent; where payment source is separately owned validate its authoritative fact.
- **Separate effects:** Payment verification and provider charge remain independent; event receipt, migration or first lesson time is not purchase time.
- **Guard at relevant decision point:** Check exact verified direct purchase, account/entitlement and trusted source time; apply D-603 programme-year calculation.
- **Competing interleaving:** Duplicate or out-of-order payment notifications cannot create a second anchor or extend access; an unverified event cannot establish a start.
- **Unknown and recovery:** Unknown purchase instant or conflicting fact leaves the affected start pending for authorised reconciliation; never substitute callback arrival.
- **Candidate verification — unexecuted:** V18-09: direct AG begins at evidenced purchase, while bundle FDE has no start yet.
- **Remaining gate:** Purchase-time evidence, time precision, correction authority and integration semantics.

## T24-10 — Deliberately start FDE or paid FQP

**Source:** [[academy-transaction-programme-start-v0.1|Controlled or working design]]. **Logical owner:** Entitlements / Assessment.

- **Candidate local cut:** Commit a unique original start, source evidence, programme/pathway and attribution in the Entitlements boundary with any required trace/intent.
- **Separate effects:** Full AG completion or pathway eligibility may be owned by other domains; certificate issuance and provider effects remain separate.
- **Guard at relevant decision point:** For bundle FDE verify full AG completion (certificate pending alone not a blocker); for paid FQP verify applicable eligibility. Require deliberate learner initiation and current entitlement.
- **Competing interleaving:** Two starts contend for the same entitlement; source completion revoked/corrected before commit or unavailable must not yield a fabricated start.
- **Unknown and recovery:** Resolve unknown commit from the original anchor; replay cannot restart the clock. Current cross-domain evidence is checked under an approved consistency approach.
- **Candidate verification — unexecuted:** V18-09 and V18-10: FDE waits for deliberate start; FQP leap-day duplicate retains one anniversary.
- **Remaining gate:** Eligibility source consistency, precise time, correction, FQP pre-check and physical isolation.

## T24-11 — Persist a qualifying progress event

**Source:** [[academy-physical-proposal-content-v0.1|Controlled or working design]]. **Logical owner:** Learning.

- **Candidate local cut:** Commit one authenticated qualifying occurrence with programme/unit version and evidence, plus any local projection/intent under the selected recoverable boundary.
- **Separate effects:** Curriculum versions, assessment decision and external content delivery remain separate facts; progress event is not formal completion.
- **Guard at relevant decision point:** Verify account, entitlement/preview as applicable, exact unit version and qualifying event source; protect operation identity.
- **Competing interleaving:** A response is lost after commit and the same event is retried while another progress event commits: duplicate occurrence must not double-apply or overwrite newer state.
- **Unknown and recovery:** Compare authoritative occurrence and current snapshot before retry; retain correction lineage instead of silently replacing progress.
- **Candidate verification — unexecuted:** V18-17: one committed event plus retry produces one qualifying effect and no assessment pass.
- **Remaining gate:** Qualifying event semantics, ordering/projection, correction and transaction design.

## T24-12 — Formally remove a programme

**Source:** [[academy-transaction-removal-credit-v0.1|Controlled or working design]]. **Logical owner:** Organisations / Entitlements / Learning.

- **Candidate local cut:** Where approved source authority and cutoff are available, protect scoped formal removal with its progress/version basis and determination or a provably recoverable linked determination; record corresponding evidence and intent.
- **Separate effects:** The Learning source may be independently owned, and any later redemption or provider payment is a separate boundary. Suspension is not removal.
- **Guard at relevant decision point:** Recheck authorised remover, exact programme, current seat/entitlement and authoritative progress basis at the applicable cutoff.
- **Competing interleaving:** Removal contends with progress update or another removal: the selected cutoff/order must give one attributable basis and must not remove other programme entitlements.
- **Unknown and recovery:** If the cutoff or material evidence is unresolved, keep the affected determination pending and escalate, rather than fabricate credit. Duplicate removal must not reissue it.
- **Candidate verification — unexecuted:** V18-11: remove AG but preserve a remaining valid FDE entitlement and the seat while credit is independently determined.
- **Remaining gate:** Progress cutoff and coordination, authority, reversal, exact physical boundary.

## T24-13 — Determine removal credit

**Source:** [[academy-transaction-invariant-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Entitlements.

- **Candidate local cut:** Conditionally commit an attributable determination against exact removal/progress and rule version, and a credit origin only where required expiry evidence is established; preserve pending calculation separately.
- **Separate effects:** Credit valuation, issuance conditions and eventual payment/consumption are separate; no provider refund is part of this boundary.
- **Guard at relevant decision point:** Apply standard ≤20% full, >20–50% half, >50% none or D-604 only for specified paid sponsored FDE bundle/paid FQP pre-start removal with no paid unit completed and original FQP pathway.
- **Competing interleaving:** Determination retries or progress corrections cannot silently create two current credits; same factual removal is reconciled by scoped identity.
- **Unknown and recovery:** D-604 specifies one year after removal, while precise calendar/leap calculation remains open; record supported determination and hold affected expiry/issuance rather than invent a start or cash value.
- **Candidate verification — unexecuted:** V18-12 and V18-13: 17/34 is half for standard FDE; specified pre-start exception is full with precise expiry calculation pending.
- **Remaining gate:** Expiry calculation, valuation, issuance, progress cutoff and authorised correction.

## T24-14 — Commit credit redemption

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlled or working design]]. **Logical owner:** Entitlements.

- **Candidate local cut:** At one guarded commit, validate and consume all selected eligible contributors or none, bind each original fraction and commit time, and record one redemption/result.
- **Separate effects:** A purchase charge, reservation and any external settlement are separate boundaries; no assumed cross-provider atomic commit.
- **Guard at relevant decision point:** At commit check same programme, original FQP pathway where applicable, unconsumed status and strict validity before each contributor’s own expiry.
- **Competing interleaving:** Two simultaneous redemptions contend on a shared fraction; request before expiry but commit exactly at expiry must not consume that fraction.
- **Unknown and recovery:** Unknown commit is looked up before retry; later unused half survives earlier expiry, and external payment uncertainty is separately reconciled.
- **Candidate verification — unexecuted:** V18-14 and V18-15: exact-expiry commit fails and concurrent uses result in at most one consumption.
- **Remaining gate:** Isolation, trusted clock precision, valuation, reservation and settlement design.

## T24-15 — Publish approved curriculum version

**Source:** [[academy-transaction-content-publication-v0.1|Controlled or working design]]. **Logical owner:** Curriculum.

- **Candidate local cut:** Guard the exact reviewed source version and locally commit authorised publication, decision evidence and recoverable derivative/notice intent.
- **Separate effects:** File storage, search indexing and subsequent delivery are separately owned effects; no SQL transaction makes them atomic.
- **Guard at relevant decision point:** Check publisher authority, review of that exact version, source rights/classification and any required asset readiness at commit.
- **Competing interleaving:** V1 is reviewed while the author edits V2: a stale V1 approval must not publish V2.
- **Unknown and recovery:** If local publication outcome is unknown, read the version decision before retry; propagation stays separately pending/unknown.
- **Candidate verification — unexecuted:** A V1 review followed by V2 edit does not authorise V2 publication.
- **Remaining gate:** Review authority, version immutability, assets, source rights and publication protocol.

## T24-16 — Withdraw current source

**Source:** [[academy-transaction-content-publication-v0.1|Controlled or working design]]. **Logical owner:** Curriculum / source owner.

- **Candidate local cut:** Conditionally commit the exact version/scope withdrawal and evidence with a recoverable cleanup intent in the owning boundary.
- **Separate effects:** Index/cache/object deletion and third-party processors are separate effects; already disclosed data cannot be recalled.
- **Guard at relevant decision point:** Recheck authorised withdrawer, current source version and affected scope; new access must independently check current source state.
- **Competing interleaving:** A stale publish or index update arrives after withdrawal: it cannot make the withdrawn version newly accessible.
- **Unknown and recovery:** Track each derivative/processor cleanup and unknown acknowledgement separately; if current state cannot be checked, hold affected retrieval.
- **Candidate verification — unexecuted:** Withdrawn fragment still exists in index: new retrieval is blocked while cleanup remains pending.
- **Remaining gate:** Source checks, cache strategy, derivative inventory, processors and retention.

## T24-17 — Stage and link protected evidence

**Source:** [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** File service / owning domain.

- **Candidate local cut:** After independently verified staging/validation, conditionally commit the exact object-version reference and domain linkage with required local evidence. This is not the submission commit.
- **Separate effects:** Uploading bytes, scanning and external object storage cannot be assumed atomic with a database/domain reference.
- **Guard at relevant decision point:** Check current actor, account/attempt purpose, object version/integrity and selected required validation before linking.
- **Competing interleaving:** Orphan cleanup races a valid link or object replacement; referenced valid evidence must not be deleted by stale orphan state.
- **Unknown and recovery:** Uncertain object or link outcome stays pending; reconcile actual storage and owner state before disposal, replacement or retry.
- **Candidate verification — unexecuted:** V18-18: staged object is not a finalised assessment; cleanup cannot erase a newly linked valid version.
- **Remaining gate:** Upload protocol, scan policy, checksum, storage and orphan/hold policy.

## T24-18 — Finalise assessment submission

**Source:** [[academy-human-assessment-intake-v0.1|Controlled or working design]]. **Logical owner:** Assessment.

- **Candidate local cut:** Commit exact submission version, evidence references, authoritative receipt and operation result/trace within the selected local boundary after permitted finalisation.
- **Separate effects:** Actual object bytes and scans are independently evidenced; reviewer assignment, human decision and credential issuance happen separately.
- **Guard at relevant decision point:** Recheck learner/account, assessment/attempt state, applicable cutoff, ready evidence versions and authority at commit.
- **Competing interleaving:** Finalisation races with replacement, duplicate request or cutoff; a commit winner must bind the exact supported version and actual receipt time.
- **Unknown and recovery:** A lost acknowledgement is reconciled by the original operation/submission; uploaded-before-cutoff alone cannot prove accepted-before-cutoff.
- **Candidate verification — unexecuted:** V18-18: uploaded file plus unknown commit is not a confirmed submission or fabricated timely receipt.
- **Remaining gate:** Cutoff meaning/precision, correction policy, object-readiness evidence and concurrency.

## T24-19 — Assign or revoke reviewer

**Source:** [[academy-human-assessment-assignment-v0.1|Controlled or working design]]. **Logical owner:** Assessment / authorised Quintuple assignment actor.

- **Candidate local cut:** Commit an attributable assignment or revocation against the exact review, authorised human and standard, with source revision and required trace.
- **Separate effects:** File access and reviewer notification are separate checks/effects; a reviewer role or notification is not a current assignment.
- **Guard at relevant decision point:** Verify authorised assigner, qualified independent human, non-self-assessment, relevant work and current assignment state.
- **Competing interleaving:** Revocation/reassignment races with an evidence read or outcome: both file read and formal decision must recheck assignment at their actual use/commit.
- **Unknown and recovery:** An uncertain assignment change is resolved from authoritative state; do not deliver evidence using a stale queued handoff.
- **Candidate verification — unexecuted:** V18-19 plus revoked-reviewer case: stale assignment cannot expose files or authorise a formal decision.
- **Remaining gate:** Appointment authority, independence evidence, concurrent revocation semantics and staffing.

## T24-20 — Record independent human decision

**Source:** [[academy-transaction-assessment-decision-v0.1|Controlled or working design]]. **Logical owner:** Assessment.

- **Candidate local cut:** Commit the human outcome, authorised assignment, standard/evidence versions, attribution and decision trace as one coherent local outcome; corrections retain history.
- **Separate effects:** Actual ZIP/recording storage, run/test execution, later completion evaluation and credential delivery are separate boundaries.
- **Guard at relevant decision point:** Check current independent human authority and exact evidence. FDE FC1–FC8 considers project ZIP and recorded Professional Review together plus actual relevant run/test evidence.
- **Competing interleaving:** Reviewer is revoked or evidence version changes as a decision commits: only a still-authorised decision against its bound evidence may be recorded.
- **Unknown and recovery:** Unknown decision commit is looked up before retry; no AI recommendation or missing evidence becomes a fabricated human result.
- **Candidate verification — unexecuted:** V18-19: missing recorded review or human decision cannot yield confirmed FDE pass.
- **Remaining gate:** Evidence integrity, correction/appeal, execution isolation, assignment concurrency and human capacity.

## T24-21 — Issue credential

**Source:** [[academy-human-assessment-credential-v0.1|Controlled or working design]]. **Logical owner:** Qualifications.

- **Candidate local cut:** Conditionally commit the eligible issuance identity, verified completion/qualification source and issuance evidence in the Qualifications boundary; keep correction/reissue separately governed.
- **Separate effects:** Rendering a file, delivery and public verification are separate effects. Role assignment is not part of credential issuance.
- **Guard at relevant decision point:** Check authorised issuer, current source outcome, programme completion and existing issuance identity; disclose only approved recipient details.
- **Competing interleaving:** Two requests or a timeout while issuing contend on the same intended credential; a lost delivery response cannot imply no issuance.
- **Unknown and recovery:** Inspect original issuance before retry; leave delivery unknown if provider evidence is missing and do not create another credential merely to resend.
- **Candidate verification — unexecuted:** V18-20: one issued credential survives uncertain delivery without duplicate issuance.
- **Remaining gate:** Issuance/reissue identity, provider, public verification fields and correction authority.

## T24-22 — Record each persona denial and review intent

**Source:** [[academy-transaction-persona-denial-v0.1|Controlled or working design]]. **Logical owner:** Persona / Governance.

- **Candidate local cut:** Preserve each actual denied event and its required recoverable Nex-to-Founder review-routing intent together, or through an equivalent proven boundary, while preventing the denied action.
- **Separate effects:** Nex routing, Founder decision and any independently authorised later tool execution are separate facts and potentially separate systems.
- **Guard at relevant decision point:** Determine actual denial versus needs-context/unavailable, preserve event identity and required trace; never infer permission from a queued review.
- **Competing interleaving:** Four distinct denials arrive while routing is down; related presentation grouping cannot erase any underlying event or review obligation.
- **Unknown and recovery:** If persistence/routing is unavailable, fail the protected action safely and follow an authorised recovery procedure; withdrawal stops work but does not remove review.
- **Candidate verification — unexecuted:** V18-21: three related and one unrelated actual denials retain four obligations; timeout is not another actual denial.
- **Remaining gate:** Durability, fallback, grouping, retention and actual Founder review capacity.

## T24-23 — Pause persona and reconcile in-flight effects

**Source:** [[academy-persona-pause-restart-safety-lifecycle-v1.0|Controlled or working design]]. **Logical owner:** Persona safety / authorised control owner.

- **Candidate local cut:** Commit scoped pause control and attributable evidence in the control owner’s boundary; each in-flight task records its own factual stopped/completed/unknown outcome separately.
- **Separate effects:** An external tool may already have acted and cannot be rolled back by a database pause; restart approval is a later distinct human decision.
- **Guard at relevant decision point:** Check scope and pause authority; before new action read current control state, and for restart require Founder approval and fresh checks.
- **Competing interleaving:** A remote action crosses the pause boundary while its response is lost; no system may assert it was stopped or undo it without evidence.
- **Unknown and recovery:** Hold new affected work and reconcile provider/tool evidence before unsafe replay; unknown control state is not active/healthy.
- **Candidate verification — unexecuted:** V18-23: a timed-out remote action remains unknown and restart without Founder approval fails.
- **Remaining gate:** Provider cancellation, control freshness, actual authority, staffing and trace.

## T24-24 — Execute approved privacy disposition

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Controlled or working design]]. **Logical owner:** Relevant data owner / authorised privacy operations.

- **Candidate local cut:** For each exact record/version and destination, commit attributable action state and hold/decision evidence locally where possible; do not combine all destinations into a single assumed atomic delete.
- **Separate effects:** Primary records, search derivatives, processors and immutable backups are independently governed effects with separately evidenced states.
- **Guard at relevant decision point:** Recheck qualified decision, requester/representation, exact scope, current hold and applicable legal basis before each destructive step.
- **Competing interleaving:** A hold is added or source version changes while disposition waits; a stale worker must not dispose of held or wrong material.
- **Unknown and recovery:** Unknown processor acknowledgement or backup treatment stays pending/unknown. Escalate applicable statutory duties and preserve honest status rather than indefinite silent waiting.
- **Candidate verification — unexecuted:** V18-24: primary removed but external acknowledgement absent cannot be reported as complete external deletion.
- **Remaining gate:** Legal basis, hold coordination, processor duties, retention, deadlines and staff.

## T24-25 — Consume a domain event once locally

**Source:** [[academy-physical-proposal-shared-v0.1|Controlled or working design]]. **Logical owner:** Consuming domain.

- **Candidate local cut:** For a validated producer occurrence, commit the consumer receipt and its eligible local effect together or through a proven equivalent recoverable boundary; receipt scope includes actual consumer and occurrence.
- **Separate effects:** Queue delivery and provider/tool side effects remain separate; local idempotency is not an exactly-once remote guarantee.
- **Guard at relevant decision point:** Authenticate producer, type/version, permitted consumer/scope and current source, policy, consent and recipient authority before applying effect.
- **Competing interleaving:** Duplicate event arrives concurrently or an older grant arrives after a newer revocation; no duplicate effect or stale privilege may commit.
- **Unknown and recovery:** After lost acknowledgement reconcile receipt and effect before local retry. A remote attempt with unknown effect requires independent provider/tool reconciliation.
- **Candidate verification — unexecuted:** A duplicate payment event yields one local fulfilment, while distinct persona denial events retain distinct review obligations.
- **Remaining gate:** Receipt identity scope, event versioning, fencing, retention and recovery.

## Decision and sequencing boundary

These 25 cuts are not exhaustive atomic coverage, an implemented database or an approved final transaction protocol. D-603 programme-year expiry uses Asia/Kolkata, while invitation validity uses 168 elapsed hours from Academy issue/queue. D-604 applies only to the specified paid sponsored pre-start removal exception; its exact credit-duration calendar remains open. D-605 requires each credit valid strictly before its own expiry at committed redemption. Mandatory privacy/legal duties, independent human assessment, actual persona-denial review and Founder-approved restart remain. Complete non-frontend design, stable technology/version review and detailed infrastructure; explicit Founder approval of completed Tech PMO and the separate frontend/onboarding discussion precede development in another chat. Release remains separately decided.
