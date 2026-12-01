---
title: "Academy — Domain Event Contracts"
version: "0.1"
status: draft
---

# Cross-domain events — 25 candidate contracts

**Working approval:** [[academy-domain-event-contracts-approval-v1.0|D-629]] approves this batch at its stated working scope; physical routing, schemas and verification remain open.

Following [[academy-implementation-slices-approval-v1.0|D-628]], these logical contracts refine [[academy-cross-domain-handoff-details-batch-v0.1|D-574 cross-domain handoffs]], [[academy-worker-execution-contracts-batch-v0.1|worker execution]] and [[academy-api-interaction-contracts-batch-v0.1|API interactions]]. They specify the *facts that would be communicated*, minimal references, consumer obligations and recovery—not a selected broker, deployed topic, approved wire schema, business event catalogue replacement, new grant or implementation authority. Producers and consumers are logical responsibilities, not separate deployed services. Sources and later controlled decisions prevail.

## Proposed event envelope and processing boundary

- **Candidate envelope:** event type and explicit contract version; opaque occurrence identity; producer/owning domain; source aggregate reference and authoritative revision; occurrence time and separately recorded observation time; approved scope/purpose reference; causation/correlation reference when permitted; minimal payload and classification. IDs are logical concepts, not chosen formats. Do not place email, addresses, tokens, raw assessment evidence, private chat, payment payload or unrestricted human rationale in general events, logs or metric labels. References and correlation data are themselves protected.
- **Commit and truth:** emit only from an actually committed authoritative transition, with its recoverable dispatch intent committed together or an equivalent proven mechanism. The event records a fact *at its source revision*; it is not a command, fresh permission or proof that a consumer, provider, learner or human acted. Event publication, consumer receipt and business effect are distinct evidence. The source remains authoritative. Not all transitions require an external event or a dedicated service.
- **Delivery and authority:** assume duplicates, delay, reordering, failures and unknown delivery; do not claim exactly once or globally ordered delivery. Consumers authenticate producer, validate type/version/scope, independently check current actor, relationship, source state, consent, entitlement and policy at use, and enforce their own boundary. When source truth, mandatory trace or permission is unavailable, affected protected action is held. A source revision helps detect stale records but does not order unrelated aggregates or replace an authoritative lookup.
- **Idempotence and recovery:** retain identity of each real occurrence; distinguish a redelivery of one event from a new attempt or distinct business event. A consumer receipt and its local effect should commit together or use an equivalent proven recoverable boundary. Retry an uncertain remote effect only after reconciliation with the actual provider/tool. A dead-letter or accepted queue message is not a completed payment, delivery, assessment or Founder review. Version compatibility, physical routing, retention, consumer inventory and escalation remain open.
- **Privacy and safety:** disclose minimum references only to independently authorised consumers and satisfy applicable retention, India learner-data storage/AI-processing direction and processor terms. Every actual persona denial remains denied and retains its individual Nex-to-Founder review obligation; missing context or service unavailability is different. Optional external assurance remains deferred without waiving mandatory duties.

## E20-01 — Account relationship revoked

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Producer / source owner:** Organisations / Auth.

- **Committed fact:** A current account-to-organisation relationship has actually been revoked or ended by an authorised transition.
- **Minimal proposed payload:** `relationship_ref`, `account_ref`, `organisation_ref`, resulting `relationship_state`, source revision and effective-time evidence.
- **Intended consumer / handoff:** Auth/session boundary, permission consumers and permitted worker coordination re-evaluate the affected scope.
- **Current check and non-inference:** A past event or cached session does not grant or revoke other accounts; authorisation uses the authoritative current relationship at use.
- **Duplicate, ordering and recovery:** Delayed older relationship events cannot restore a later revocation; consumer deduplicates per occurrence and checks current source state.
- **Synthetic probe — unexecuted:** Revoke sponsored relationship while a queued protected read waits: no new access through the old context.

## E20-02 — Role assignment revoked

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Producer / source owner:** Auth.

- **Committed fact:** An authorised human or applicable controlled process commits revocation of an existing scoped assignment.
- **Minimal proposed payload:** `assignment_ref`, subject reference, template/version reference, scope reference, revocation state and source revision.
- **Intended consumer / handoff:** Policy/session and affected work consumers invalidate or recheck cached decisions for that scoped assignment.
- **Current check and non-inference:** The consumer resolves current approved template, assignment and actor authority; role titles and reporting chains do not prove permission.
- **Duplicate, ordering and recovery:** If revocation lookup is unavailable, hold affected action. An older grant event cannot override a newer revoked source state.
- **Synthetic probe — unexecuted:** A stored API result requested after the role is revoked is not disclosed without current authorisation.

## E20-03 — Address proof verified

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Producer / source owner:** Auth.

- **Committed fact:** Own-address verification for a specific association actually completes under applicable proof rules.
- **Minimal proposed payload:** `account_ref`, `association_ref`, proof-decision reference, resulting verification state and source revision; no address or proof secret.
- **Intended consumer / handoff:** Identity-dependent flows may request current verified status for that same account/association.
- **Current check and non-inference:** A provider delivery observation or proof for A cannot establish B’s independent verification.
- **Duplicate, ordering and recovery:** Duplicate proof observations do not create multiple verified associations; unavailable current proof or association state stays unknown.
- **Synthetic probe — unexecuted:** A notice is delivered to B but only A’s proof exists: B is not verified.

## E20-04 — Organisation verification decided

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Producer / source owner:** Organisations.

- **Committed fact:** An appropriately authorised human or controlled process records a verification decision for the specific organisation.
- **Minimal proposed payload:** `organisation_ref`, decision reference, resulting state and source revision; restricted evidence remains in its owner.
- **Intended consumer / handoff:** Seat/purchase eligibility consumers may query the current verification state before issuing an invitation.
- **Current check and non-inference:** The event communicates a factual decision at an earlier revision, not perpetual authorisation or a new sponsor grant.
- **Duplicate, ordering and recovery:** Delayed approval cannot override later suspension or correction; missing current source produces an indeterminate eligibility decision.
- **Synthetic probe — unexecuted:** A verification approval is followed by revocation before issuance: the invitation is not issued on stale approval.

## E20-05 — Payment verification confirmed

**Source:** [[academy-handoff-verified-payment-v0.1|Controlled or working design]]. **Producer / source owner:** Payments.

- **Committed fact:** Authenticated provider/order evidence establishes a verified payment under the applicable provider and terms.
- **Minimal proposed payload:** `payment_fact_ref`, `order_ref`, buyer/scope reference, verified purchase-time evidence reference and source revision; no raw provider payload.
- **Intended consumer / handoff:** Entitlements retrieves the authoritative paid fact and evaluates separately eligible fulfilment; Communications may receive separately authorised notice intent.
- **Current check and non-inference:** Verify exact paid scope, current eligibility and prior fulfilment; the event is not an unconditional entitlement or proof of delivery.
- **Duplicate, ordering and recovery:** Deduplicate the same verified source occurrence; a later correction or contradictory provider observation is reconciled rather than silently overwritten.
- **Synthetic probe — unexecuted:** Two verified callbacks for one occurrence cannot create two entitlement effects.

## E20-06 — Payment outcome uncertain

**Source:** [[academy-worker-execution-contracts-batch-v0.1|Controlled or working design]]. **Producer / source owner:** Payments.

- **Committed fact:** An attempted provider action has an unresolved or conflicting external outcome, or trusted verification is unavailable.
- **Minimal proposed payload:** `payment_attempt_ref`, `order_ref`, bounded uncertainty category, evidence reference if available and source revision.
- **Intended consumer / handoff:** Authorised Payments/finance reconciliation obtains trusted provider evidence before unsafe action; other modules see only permitted factual state.
- **Current check and non-inference:** Unknown payment is neither verified paid nor verified failed; attempt correlation is not proof of provider execution.
- **Duplicate, ordering and recovery:** Repeated uncertainty observations may update one protected case but must not hide separate attempts or cause another non-idempotent charge.
- **Synthetic probe — unexecuted:** The provider charged but local response timed out: no automatic retry charge or false failed-payment fact.

## E20-07 — Invitation issued or queued

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]]. **Producer / source owner:** Organisations.

- **Committed fact:** An authorised issue/queue operation commits the invitation and a valid seat reservation under the applicable checks.
- **Minimal proposed payload:** `invitation_ref`, organisation and seat-claim references, programme selection reference, original `issued_at`, expiry evidence and source revision.
- **Intended consumer / handoff:** Communications prepares a separately approved notice; expiry worker resolves the current invitation and reservation.
- **Current check and non-inference:** Expiry is 168 elapsed hours from Academy issue/queue, not from provider acceptance, delivery or learner read.
- **Duplicate, ordering and recovery:** Repeat processing cannot create a new invitation or clock; unknown notice delivery remains separate and is reconciled before unsafe resend.
- **Synthetic probe — unexecuted:** Delivery fails after issue: expiry stays anchored to the original issue/queue instant.

## E20-08 — Invitation accepted

**Source:** [[academy-handoff-invitation-accept-v0.1|Controlled or working design]]. **Producer / source owner:** Organisations.

- **Committed fact:** A pending invitation and associated claim transition to accepted after all current checks, strictly before expiry.
- **Minimal proposed payload:** `invitation_ref`, accepted account and seat-claim references, programme scope, authoritative `accepted_at` evidence and source revision.
- **Intended consumer / handoff:** Entitlements evaluates eligible sponsored prepaid AG start; seat and notification consumers resolve current source state.
- **Current check and non-inference:** Acceptance is distinct from issue and delivery; AG start anchor is the actual valid acceptance, not event arrival.
- **Duplicate, ordering and recovery:** Race with cancellation/expiry has one valid terminal winner; duplicates do not restart AG, and a stale expiry event cannot release accepted allocation.
- **Synthetic probe — unexecuted:** Acceptance commits before expiry, then an older expiry work item arrives: accepted seat and original AG start survive.

## E20-09 — Invitation expired or cancelled

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]]. **Producer / source owner:** Organisations.

- **Committed fact:** A pending invitation transitions to expired at/after its 168-hour boundary or is cancelled by an authorised actor.
- **Minimal proposed payload:** `invitation_ref`, claim reference, terminal state, transition-time evidence and source revision.
- **Intended consumer / handoff:** Seat and communications consumers reconcile only the affected unaccepted reservation and any permissible notification.
- **Current check and non-inference:** Terminal event is not proof a previously accepted seat is free; resolve actual committed winner and applicable policy.
- **Duplicate, ordering and recovery:** Repeated or late delivery cannot release the same claim twice; a conflict or unavailable source remains a reconciliation case.
- **Synthetic probe — unexecuted:** An accepted invitation followed by a delayed stale expiration cannot free its seat.

## E20-10 — Eligible entitlement recorded

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Producer / source owner:** Entitlements.

- **Committed fact:** The owning module has committed an entitlement for exact account/programme scope based on independently verified eligibility.
- **Minimal proposed payload:** `entitlement_ref`, account/organisation scope reference, programme/version, factual state, source revision and supporting fact reference.
- **Intended consumer / handoff:** Learning, eligibility, communications and other permitted consumers fetch current entitlement for the particular requested action.
- **Current check and non-inference:** The existence of an entitlement is not a fresh permission, a programme start for every bundle component or formal completion.
- **Duplicate, ordering and recovery:** A stale grant cannot supersede later removal or suspension; duplicate source events do not produce duplicate entitlements.
- **Synthetic probe — unexecuted:** One confirmed payment with two callbacks produces at most one eligible entitlement, and an FDE start is not invented.

## E20-11 — Programme start recorded

**Source:** [[academy-build-contract-programme-clock-v0.1|Controlled or working design]]. **Producer / source owner:** Entitlements.

- **Committed fact:** The applicable evidenced purchase, sponsored AG acceptance or deliberate eligible FDE/FQP initiation establishes a committed original start.
- **Minimal proposed payload:** `entitlement_ref`, programme/pathway reference, actual start and source type/reference, calculated expiry when determined, rule version and source revision.
- **Intended consumer / handoff:** Learning/access, reminder and reporting consumers obtain current scope and independently calculate/use the approved expiry facts.
- **Current check and non-inference:** D-603 programme-year anniversary uses Asia/Kolkata and validity strictly before expiry; event receipt time is not the anchor.
- **Duplicate, ordering and recovery:** Duplicate or delayed publication must not restart the year. Missing source time or corrected evidence requires controlled reconciliation.
- **Synthetic probe — unexecuted:** A paid FQP starts on 2028-02-29 10:00 Asia/Kolkata: duplicate event retains 2029-02-28 10:00 expiry.

## E20-12 — Access suspended or formally removed

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Producer / source owner:** Entitlements / Organisations.

- **Committed fact:** An authorised state transition records suspension, restoration or formal removal of a specific programme entitlement.
- **Minimal proposed payload:** `entitlement_ref`, account and programme scope, factual transition, authoritative transition-time evidence and source revision.
- **Intended consumer / handoff:** Access and affected workers recheck current state; a formally removed programme may trigger a separate credit determination.
- **Current check and non-inference:** Suspension is not removal, creates no automatic credit and does not pause/reset the original year; other entitlements remain independently scoped.
- **Duplicate, ordering and recovery:** A stale restoration event cannot override later removal; removal duplicate cannot produce duplicate credit determination.
- **Synthetic probe — unexecuted:** Suspend and restore AG while FDE remains: no new year, no automatic credit and no unrelated removal.

## E20-13 — Qualifying learning activity recorded

**Source:** [[academy-handoff-progress-removal-v0.1|Controlled or working design]]. **Producer / source owner:** Learning.

- **Committed fact:** A qualifying activity or unit-completion fact is committed for a specific learner account, programme and approved version.
- **Minimal proposed payload:** `activity_ref`, account/programme and unit/version references, qualifying evidence reference and source revision.
- **Intended consumer / handoff:** Progress projection and authorised removal calculation use current verified activity and applicable weights/cutoff.
- **Current check and non-inference:** A client event or duplicate delivery is not a qualifying fact; progress is not a formal human pass.
- **Duplicate, ordering and recovery:** Consumer deduplicates by occurrence and handles out-of-order corrections without overwriting later authoritative status.
- **Synthetic probe — unexecuted:** A saved activity is delivered twice: one qualifying progress effect, no automatic assessment outcome.

## E20-14 — Content version published

**Source:** [[academy-retrieval-design-propagation-v0.1|Controlled or working design]]. **Producer / source owner:** Curriculum.

- **Committed fact:** An authorised publication decision commits for the exact reviewed source version and applicable rights/classification.
- **Minimal proposed payload:** `source_ref`, exact `version_ref`, publication decision reference, classification/purpose reference and source revision.
- **Intended consumer / handoff:** Learning and permitted derivative builders query the current source and applicable audience before exposing or indexing.
- **Current check and non-inference:** Approval for V1 does not approve V2; event text or an index reference is not permission to read or ingest.
- **Duplicate, ordering and recovery:** A delayed publish event must not override a later withdrawal; unavailable admission or rights holds derivative creation.
- **Synthetic probe — unexecuted:** Reviewed V1 changes to V2 before publish: V2 cannot inherit V1’s decision.

## E20-15 — Content version withdrawn

**Source:** [[academy-retrieval-design-propagation-v0.1|Controlled or working design]]. **Producer / source owner:** Curriculum / source owner.

- **Committed fact:** An authorised withdrawal of a specified source/version and scope is committed.
- **Minimal proposed payload:** `source_ref`, `version_ref`, withdrawal decision/scope reference and source revision.
- **Intended consumer / handoff:** Retrieval, content delivery, cache and derivative owners block new affected use and track authorised cleanup.
- **Current check and non-inference:** Current source state and access checks must prevent new disclosure even if cleanup or index propagation is delayed.
- **Duplicate, ordering and recovery:** Late stale publish cannot republish withdrawn source. Derivative deletion and processor acknowledgement are separate factual outcomes.
- **Synthetic probe — unexecuted:** A withdrawn fragment still exists in an index: it is not returned to a new requester.

## E20-16 — Assessment submission finalised

**Source:** [[academy-human-assessment-intake-v0.1|Controlled or working design]]. **Producer / source owner:** Assessment.

- **Committed fact:** A learner’s actual finalisation of the specified attempt and evidence versions commits under applicable submission rules.
- **Minimal proposed payload:** `submission_ref`, attempt/account reference, programme/standard version, evidence-version references, receipt-time evidence and source revision.
- **Intended consumer / handoff:** Assessment review coordination may assess readiness and assignment; permitted notifications remain separate.
- **Current check and non-inference:** Staged upload or AI conversation is not a committed submission; receipt time must come from actual authoritative evidence.
- **Duplicate, ordering and recovery:** Replay does not create a second submission. An unknown finalisation outcome is reconciled rather than assigned a fabricated acceptance time.
- **Synthetic probe — unexecuted:** File upload succeeds but finalisation response is lost: no confirmed receipt unless the source commit is evidenced.

## E20-17 — Independent reviewer assigned

**Source:** [[academy-human-assessment-assignment-v0.1|Controlled or working design]]. **Producer / source owner:** Assessment / authorised human assignment owner.

- **Committed fact:** An eligible human has been independently and explicitly assigned to the specific review under applicable programme rules.
- **Minimal proposed payload:** `assignment_ref`, review/submission reference, reviewer reference, applicable standard/version, assignment state and source revision.
- **Intended consumer / handoff:** Assessment handoff and protected-file service recheck assignment, independence and exact permitted evidence before disclosure.
- **Current check and non-inference:** A qualification, faculty role, AI output or assignment event alone is not authority to review unrelated evidence.
- **Duplicate, ordering and recovery:** Revocation or reassignment wins over a delayed old assignment; stale queue message cannot open protected files.
- **Synthetic probe — unexecuted:** Reviewer assignment is revoked while handoff waits: no new evidence is disclosed via the old assignment.

## E20-18 — Human assessment decision recorded

**Source:** [[academy-human-assessment-decision-v0.1|Controlled or working design]]. **Producer / source owner:** Assessment.

- **Committed fact:** An authorised independent human commits a factual decision against the applicable standard and exact evidence versions.
- **Minimal proposed payload:** `decision_ref`, assessment/assignment reference, standard version, bounded outcome, protected reasoning/evidence references and source revision.
- **Intended consumer / handoff:** Completion evaluation and permitted notices fetch current decision and apply their own programme rules.
- **Current check and non-inference:** FDE human considers ZIP and recorded Professional Review together across FC1–FC8 with relevant actual run/test evidence; AI recommendation is not a pass.
- **Duplicate, ordering and recovery:** Corrections retain attribution and version. Duplicate decision event cannot create duplicate completion or expose private evidence to sponsors.
- **Synthetic probe — unexecuted:** A persona recommendation says pass without human decision: completion consumer cannot infer a formal pass.

## E20-19 — Verified programme completion

**Source:** [[academy-handoff-completion-eligibility-v0.1|Controlled or working design]]. **Producer / source owner:** Assessment / Learning.

- **Committed fact:** The appropriate programme completion evaluation commits based on all required factual study and formal human outcomes.
- **Minimal proposed payload:** `completion_ref`, account/programme/version, formal outcome references and source revision; no raw assessment evidence.
- **Intended consumer / handoff:** Entitlements checks FDE eligibility; Qualifications independently evaluates credential issuance and Communications handles separate notices.
- **Current check and non-inference:** For bundle FDE, verified full AG completion is required; certificate pending after full completion alone is not a blocker and completion does not itself start FDE.
- **Duplicate, ordering and recovery:** Duplicate or out-of-order completion updates do not start a programme or issue duplicate credential; corrections are checked against current source.
- **Synthetic probe — unexecuted:** Full AG completion with certificate pending supports eligibility, but FDE clock waits for deliberate eligible initiation.

## E20-20 — Credential issuance recorded

**Source:** [[academy-human-assessment-credential-v0.1|Controlled or working design]]. **Producer / source owner:** Qualifications.

- **Committed fact:** An appropriately authorised credential is actually issued for a verified completion or qualification.
- **Minimal proposed payload:** `credential_ref`, subject/account reference, source completion/qualification reference, issuance state and source revision.
- **Intended consumer / handoff:** Communications may plan a permitted delivery; verification consumers return only separately authorised credential details.
- **Current check and non-inference:** Credential issue is separate from delivery and does not confer a role or access to private evidence.
- **Duplicate, ordering and recovery:** A timeout or failed send does not undo issue or justify a second credential; consumer verifies current issuance and delivery state.
- **Synthetic probe — unexecuted:** One issued credential with uncertain delivery remains one credential and no claim of receipt.

## E20-21 — Persona action denied

**Source:** [[academy-persona-denial-review-lifecycle-v1.0|Controlled or working design]]. **Producer / source owner:** Persona / Governance.

- **Committed fact:** A protected persona request receives an actual policy denial, distinct from missing context or an unavailable check.
- **Minimal proposed payload:** `denial_ref`, task/action/resource scope references, bounded decision category, protected evidence reference and source revision.
- **Intended consumer / handoff:** Nex routes each actual denial to Founder for request-specific review; related retries may be grouped for presentation only.
- **Current check and non-inference:** The event is not permission to execute; protect evidence and preserve each individual review obligation even after withdrawal.
- **Duplicate, ordering and recovery:** Routing failure leaves denial and review pending, not permitted; duplicate publication of one occurrence does not erase or duplicate its underlying event.
- **Synthetic probe — unexecuted:** Three related and one unrelated actual denial remain four review obligations even if grouped for display.

## E20-22 — Founder denial review decided

**Source:** [[academy-persona-denial-review-lifecycle-v1.0|Controlled or working design]]. **Producer / source owner:** Governance / Founder.

- **Committed fact:** The Founder records a request-specific decision on a real persona denial under the controlled process.
- **Minimal proposed payload:** `review_ref`, `denial_ref`, decision reference and scope, decision state and source revision; protected rationale stays restricted.
- **Intended consumer / handoff:** Persona coordination may evaluate a proposed follow-up only after independent current authority, consent and task-state checks.
- **Current check and non-inference:** Founder decision is not an external effect, blanket grant or override of privacy; a non-Founder Super Admin cannot replace the Founder for this decision.
- **Duplicate, ordering and recovery:** A withdrawn task remains stopped. A stale decision does not override newer revocation; duplicate event cannot cause an unsafe remote repeat.
- **Synthetic probe — unexecuted:** Consent is withdrawn after review approval: no protected action executes on the old decision alone.

## E20-23 — Persona pause state changed

**Source:** [[academy-persona-pause-restart-safety-lifecycle-v1.0|Controlled or working design]]. **Producer / source owner:** Persona safety / authorised control owner.

- **Committed fact:** An authorised scoped pause or separately Founder-approved restart transition is committed with current required checks.
- **Minimal proposed payload:** `control_ref`, bounded affected scope, paused/restarted state, approval/decision reference and source revision.
- **Intended consumer / handoff:** Task, worker and tool boundaries read current pause state; authorised safety responders reconcile in-flight actions.
- **Current check and non-inference:** Pause blocks affected new work but cannot promise a completed or unstoppable remote action was undone; restart requires Founder approval and fresh checks.
- **Duplicate, ordering and recovery:** Unavailable pause state blocks affected work; delayed restart cannot override a later pause; unknown external effect is reconciled before retry.
- **Synthetic probe — unexecuted:** A tool times out during pause: mark effect unknown and do not replay it automatically.

## E20-24 — Privacy disposition decided

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Controlled or working design]]. **Producer / source owner:** Data owner / authorised privacy operations.

- **Committed fact:** An authorised record-specific disposition decision has been made after identity, scope, applicable legal obligations and hold checks.
- **Minimal proposed payload:** `case_ref`, authorised action and exact record/version reference, permitted destination category, decision/hold reference and source revision.
- **Intended consumer / handoff:** Each owning data store, derivative owner or processor coordination component independently rechecks authority and current holds before its scoped action.
- **Current check and non-inference:** The event is not proof of deletion, a blanket erasure authority, legal deadline extension or permission to export protected case content.
- **Duplicate, ordering and recovery:** Track primary, derived, processor and backup outcomes separately. Unknown external acknowledgement cannot become completed deletion; hold conflicts escalate.
- **Synthetic probe — unexecuted:** Primary record is removed but processor acknowledgement is absent: processor action remains pending or unknown.

## E20-25 — Delivery observation recorded

**Source:** [[academy-communication-delivery-contract-v0.1|Controlled or working design]]. **Producer / source owner:** Communications.

- **Committed fact:** A provider observation for an existing notice attempt is authenticated and correlated under the selected provider contract.
- **Minimal proposed payload:** `notice_ref`, `attempt_ref`, provider-observation reference, bounded observed state and observation-time evidence; no raw provider payload.
- **Intended consumer / handoff:** Permitted source domain can show delivery status separately from its business state; authorised operations reconcile contradictory observations.
- **Current check and non-inference:** Provider acceptance is not delivery, reading, learner acceptance or a programme clock anchor.
- **Duplicate, ordering and recovery:** Deduplicate provider observation by verified scope/identity; delayed or conflicting observations cannot rewrite source business facts or reset invitation expiry.
- **Synthetic probe — unexecuted:** Provider accepts invitation email with no delivery evidence: invitation remains issued and acceptance remains unconfirmed.

## Scope and verification

The 25 contracts are not an exhaustive event inventory, implementation, selected schema or project-completion percentage. The [[academy-cross-domain-acceptance-scenarios-batch-v0.1|cross-domain scenario specifications]] and [[academy-operational-evidence-signals-batch-v0.1|operational signals]] remain unexecuted. D-603 governs programme-year anniversary, not the 168-hour invitation clock; D-604/605 apply only within their specified scopes. Independent human assessment and privacy duties remain. Technology and detailed infrastructure are still to be decided; explicit Founder approval of completed Tech PMO and a separate frontend/onboarding discussion precede development in another chat. Release is independently decided.
