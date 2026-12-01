---
title: "Academy — Operational Recovery Case Batch"
version: "0.1"
status: draft
---

# Operational recovery — 25 scoped case contracts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-operational-recovery-case-approval-v1.0|D-614]] approves this batch at its stated working scope; staffing, operating choices and unexecuted drills remain open.

Following [[academy-privacy-lifecycle-contract-approval-v1.0|D-613]], these 25 proposed case-specific recovery flows expand the four Founder-approved [[academy-runbook-access-telemetry-failure-v1.1|access/trace]], [[academy-runbook-learning-payment-disruption-v1.1|learning/payment]], [[academy-runbook-persona-pause-and-recovery-v1.1|persona safety]] and [[academy-runbook-backup-restore-and-service-recovery-v1.1|backup/restore]] runbooks at their stated D-467 scope. Existing rules and later controlled amendments prevail. The named responders are logical responsibilities, **not appointed personnel**. This batch selects no provider, implementation, incident severity, deadline, response promise, RPO/RTO or physical infrastructure. Its 25 cases are not new business requirements, comprehensive operational coverage, executed drills or release authorisation.

## Shared proposed case record and escalation

An authorised responder records a restricted incident/case reference, affected capability and scope, detection source, factual state, evidence/version references, responsible owner, containment, required decisions, action attempts and verified or unknown outcomes. Avoid private chats, answers, tokens, unnecessary personal information and raw provider payloads in alerts. A business record, remote provider effect, notification and response are distinct; a client timeout, queue lease or correlation ID does not prove no effect or exactly-once execution. Do not use undocumented privileged bypasses. Check current authorisation before reading evidence and before every remediation; preserve each actual persona-denial review route independently.

If evidence, a required control, staffing or external outcome is missing, keep the affected operation safe and escalate to an authorised human; track unknowns and applicable duties actively rather than inventing an SLA or promising indefinite delay. A local technical incident can be resolved while individual learner, payment, assessment, privacy or oversight cases remain open and assigned for follow-up. Close each case only against its actual evidence and applicable policy. The proposed steps are not permission to contact providers, inspect production, restore data, change settings or run tests now.

## R05-01 — Authorisation policy unavailable

**Source:** [[academy-runbook-access-telemetry-failure-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-enforcement-api-v0.1|Domain-specific design]]. **Proposed owner:** Auth / incident responder.

- **Trigger:** Policy evaluation is unavailable or returns an indeterminate result for a protected interaction.
- **Contain and evidence:** Record the affected capability, actor/scope reference and policy lookup status, not credentials or resource contents. Block affected access; a missing response is not an actual policy denial.
- **Reconcile and recover:** Inspect current policy/version and trusted context under authorised access. Restore evaluation, then recheck the original actor, action, scope and resource; never bypass the policy engine.
- **Exit / handoff:** Resume only the affected interaction after a fresh check and required trace; separately handle actual persona denials through Nex and Founder.
- **Synthetic probe — unexecuted:** Policy store times out: protected operation does not execute and no invented denial event is reported.
- **Remaining gate:** Policy availability, manual escalation and actual operators remain open.

## R05-02 — Required trace versus telemetry outage

**Source:** [[academy-runbook-access-telemetry-failure-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-enforcement-support-audit-v0.1|Domain-specific design]]. **Proposed owner:** Governance / observability owner.

- **Trigger:** A required protected trace write fails, or an operational metric/collector becomes unavailable.
- **Contain and evidence:** Classify whether a mandatory trace is missing or merely a metric is missing; collect safe references and timestamps. Block affected interaction if required trace cannot be made; do not equate the two faults.
- **Reconcile and recover:** Compare authorised source-write evidence, trace sink and collector status. Preserve any genuine gap; an aggregate metric cannot reconstruct an absent protected event.
- **Exit / handoff:** Resume the affected interaction only when required trace and permission checks work; do not mark missing historical records as recovered without evidence.
- **Synthetic probe — unexecuted:** Metrics are absent but required trace commits: investigate observability without falsely claiming a missing audit record.
- **Remaining gate:** Trace durability, telemetry design, escalation coverage and recovery mechanism remain open.

## R05-03 — Suspected cross-organisation disclosure

**Source:** [[academy-runbook-access-telemetry-failure-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-enforcement-database-v0.1|Domain-specific design]]. **Proposed owner:** Security / Governance / privacy reviewer.

- **Trigger:** A credible report suggests one organisation may have received another organisation’s protected data.
- **Contain and evidence:** Contain the affected capability within existing authority, preserve access decision and scope references, and restrict case evidence; do not post records in an alert.
- **Reconcile and recover:** Identify the actual affected paths and time window from authorised evidence, including database, object and tool access; classify unknown separately from confirmed exposure.
- **Exit / handoff:** Qualified incident and legal review determine obligations and notices; repair and independently verify isolation before affected functionality returns.
- **Synthetic probe — unexecuted:** A report contains only a shared identifier: record suspected exposure without falsely claiming a confirmed breach or complete affected list.
- **Remaining gate:** Incident authority, statutory obligations, staffing and thresholds remain open.

## R05-04 — Authority revoked during queued work

**Source:** [[academy-runbook-access-telemetry-failure-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-enforcement-worker-v0.1|Domain-specific design]]. **Proposed owner:** Auth / work owner.

- **Trigger:** A role or organisation relationship is revoked after a task was queued but before it acts.
- **Contain and evidence:** Find the task identity and latest authoritative grant/revocation; stop unstarted restricted effects and preserve the actual prior result separately.
- **Reconcile and recover:** Re-evaluate initiating actor, service identity, purpose and current scope at the protected boundary. If a remote action may already have completed, reconcile it rather than assuming cancellation.
- **Exit / handoff:** Suppress or cancel unauthorised pending work; no automatic replay or regrant after a role is later restored.
- **Synthetic probe — unexecuted:** A coordinator’s cohort scope is revoked while export waits: no new protected cohort export is produced.
- **Remaining gate:** Queue cancellation, revocation propagation and remote-effect reconciliation are open.

## R05-05 — Verification challenge superseded

**Source:** [[academy-runbook-access-telemetry-failure-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-auth-detail-recovery-v0.1|Domain-specific design]]. **Proposed owner:** Auth / support.

- **Trigger:** A user reports that a verification link fails after another challenge was requested.
- **Contain and evidence:** Identify the challenge version and current expiry via the owner; do not log the token or reveal account existence to an unverified claimant.
- **Reconcile and recover:** If a newer challenge superseded it, the older one stays invalid. Use the approved verification/recovery route; do not extend its lifetime because delivery was delayed.
- **Exit / handoff:** Resolve only after identity and current challenge state are checked; unresolved proof goes to authorised recovery, not manual account activation.
- **Synthetic probe — unexecuted:** Challenge A arrives after B is issued: A cannot verify the account.
- **Remaining gate:** Challenge policy, rate limits, provider behaviour and recovery staffing remain open.

## R05-06 — Payment timeout after potential charge

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-worker-candidate-payment-reconciliation-v0.1|Domain-specific design]]. **Proposed owner:** Payments / authorised finance.

- **Trigger:** A payment attempt times out after a request may have reached the provider.
- **Contain and evidence:** Preserve attempt, order, provider reference and outcome as unknown; do not store secrets or full provider payload in a general incident.
- **Reconcile and recover:** Query trusted provider evidence or use authorised reconciliation. Do not initiate a new non-idempotent charge solely because the local response was lost; provider idempotency is conditional on its verified contract.
- **Exit / handoff:** Record verified paid, verified not paid or still unknown separately; activation and any refund require their own authorised decisions.
- **Synthetic probe — unexecuted:** Remote charge succeeds while local response is lost: no duplicate charge or false failure message.
- **Remaining gate:** Provider selection, reconciliation access, evidence and staffed escalation remain open.

## R05-07 — Duplicate or contradictory payment callbacks

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-worker-candidate-payment-reconciliation-v0.1|Domain-specific design]]. **Proposed owner:** Payments / authorised finance.

- **Trigger:** A callback repeats, arrives out of order or conflicts with a verified payment record.
- **Contain and evidence:** Authenticate provenance and correlate to the exact provider transaction and order; a raw callback or client claim is not verified payment.
- **Reconcile and recover:** Deduplicate the same provider occurrence. Compare conflicting or late evidence to authoritative provider state and authorised reconciliation; do not simply let arrival order overwrite a settled fact.
- **Exit / handoff:** Only one permitted local payment/entitlement effect may follow the same verified occurrence; unresolved conflict remains under review.
- **Synthetic probe — unexecuted:** A delayed duplicate success arrives after an earlier success: no second entitlement or second charge.
- **Remaining gate:** Callback verification, provider semantics, conflict policy and evidence retention remain open.

## R05-08 — Paid order but activation missing

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-lifecycle-payment-invitation-v0.1|Domain-specific design]]. **Proposed owner:** Payments / Entitlements / support.

- **Trigger:** A trusted payment is verified but the expected programme entitlement is pending or absent.
- **Contain and evidence:** Establish payment and entitlement as independent states, with authorised buyer and programme references; do not expose payment payload to support by default.
- **Reconcile and recover:** Reconcile the original activation intent and current eligibility using the same purchase identity. Correct only through an authorised domain operation and preserve an unknown result until confirmed.
- **Exit / handoff:** Communicate confirmed payment and actual access separately. Do not ask for repeat payment solely to resolve an activation delay.
- **Synthetic probe — unexecuted:** A paid purchase has no access record: payment stays confirmed, activation remains pending until a safe reconciliation succeeds.
- **Remaining gate:** Activation contract, terms, case ownership and provider details remain open.

## R05-09 — Invoice awaiting verification

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-lifecycle-payment-invitation-v0.1|Domain-specific design]]. **Proposed owner:** Organisations / authorised finance.

- **Trigger:** An organisation has submitted invoice payment evidence but no authorised verification decision is recorded.
- **Contain and evidence:** Record quote, payment review and organisation scope separately; submitting evidence is not verified settlement or permission to invite.
- **Reconcile and recover:** An authorised reviewer checks actual evidence and records the decision; unclear proof remains pending rather than being converted to a paid status by elapsed time.
- **Exit / handoff:** Approve invitations only after applicable verification and independent capacity/authority checks; do not infer a discount or price.
- **Synthetic probe — unexecuted:** Invoice image uploaded without finance verification: no invitation approval follows automatically.
- **Remaining gate:** Reviewer staffing, evidence standard and actual commercial terms remain open.

## R05-10 — Invitation issue evidence uncertain

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-calculation-invitation-v0.1|Domain-specific design]]. **Proposed owner:** Organisations / Entitlements.

- **Trigger:** A seat reservation or message intent exists, but the Academy issue/queue time for an invitation cannot be established.
- **Contain and evidence:** Separate preparation, committed invitation issue, reservation and provider delivery evidence. Do not guess a 168-hour anchor from a delivered email.
- **Reconcile and recover:** Reconcile the authoritative invitation and issue/queue record. If absent or contradictory, hold the affected acceptance and capacity outcome for authorised review; do not create a duplicate invitation.
- **Exit / handoff:** Once the committed fact is established, apply its elapsed validity; any new invitation is a distinct occurrence with fresh checks.
- **Synthetic probe — unexecuted:** Delivery exists but issue/queue evidence is unknown: no fictional expiry or automatic new invite is created.
- **Remaining gate:** Trusted time, atomicity, evidence retention and manual resolution remain open.

## R05-11 — Invitation acceptance versus expiry race

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-calculation-invitation-v0.1|Domain-specific design]]. **Proposed owner:** Organisations / Entitlements.

- **Trigger:** Acceptance, cancellation or expiry competes for one pending invitation or reserved seat.
- **Contain and evidence:** Compare the committed state and trusted decision time with issue/queue plus 168 elapsed hours; do not infer outcome from client click order.
- **Reconcile and recover:** The owner resolves a single coherent winner and reservation consequence. At or after expiry acceptance is invalid; a stale expiry worker must not release a seat accepted in time.
- **Exit / handoff:** Reconcile seat and sponsored AG start evidence against the committed outcome; rerun only a safe, guarded transition.
- **Synthetic probe — unexecuted:** Valid acceptance commits just before expiry, then an old expiry job runs: the accepted seat is not released.
- **Remaining gate:** Concurrency mechanism, trusted clock, precision and release evidence remain open.

## R05-12 — Invitation delivery fails

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-communication-delivery-invitations-v0.1|Domain-specific design]]. **Proposed owner:** Organisations / Communications.

- **Trigger:** Provider delivery fails or delivery outcome is unknown for an issued invitation.
- **Contain and evidence:** Read invitation state and the Academy issue/queue anchor, plus separately recorded delivery attempt state; neither failure nor provider acceptance changes validity.
- **Reconcile and recover:** Reconcile unknown sends before any potentially duplicate external effect. Suppress unusable stale notices; a new invitation requires authorised fresh checks, not a silent clock reset.
- **Exit / handoff:** Report only actual delivery and invitation states to permitted recipients; preserve capacity consequences separately.
- **Synthetic probe — unexecuted:** A notification fails for an active invite: its original expiry is unchanged and delivery is not represented as accepted.
- **Remaining gate:** Provider retries, early replacement rules and recipient policy remain open.

## R05-13 — Programme clock source is uncertain

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-calculation-annual-v0.1|Domain-specific design]]. **Proposed owner:** Entitlements / authorised support.

- **Trigger:** A programme start or expiry disagrees with evidence, or its trusted clock/source is unavailable.
- **Contain and evidence:** Identify programme, route, applicable start fact and source version. Direct AG purchase, sponsored AG acceptance, eligible bundled FDE start and paid FQP start are distinct.
- **Reconcile and recover:** Reconcile the original fact under the proper source; do not fabricate a start from a notice or a different programme. For programme-year expiry apply D-603 only where it applies, with strict-before access.
- **Exit / handoff:** Authorised correction is attributable and preserves earlier evidence. Where the decision instant or precision is unknown, hold the affected outcome for review.
- **Synthetic probe — unexecuted:** Bundle FDE has no deliberate eligible start: do not invent a started clock merely because AG was purchased.
- **Remaining gate:** Time source, precision, corrections and disputed evidence remain open.

## R05-14 — Suspension confused with formal removal

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-lifecycle-removal-credit-v0.1|Domain-specific design]]. **Proposed owner:** Organisations / Entitlements.

- **Trigger:** A request or status change uses ambiguous language about a learner leaving a sponsored programme.
- **Contain and evidence:** Confirm actor authority, exact programme, seat and whether a formal removal actually committed. Suspension and removal have different consequences.
- **Reconcile and recover:** If action is only suspension, do not issue credit or pause programme validity; if formal removal is confirmed, assess the applicable rules and other remaining entitlements separately.
- **Exit / handoff:** Correct erroneous status through authorised, attributable process; never undo another programme or release a remaining seat on assumption.
- **Synthetic probe — unexecuted:** A suspended AG learner still has FDE on the same seat: no automatic credit, clock pause or final-seat release.
- **Remaining gate:** Action proof, reversal, contractual impacts and dispute procedure remain open.

## R05-15 — Removal with missing progress evidence

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-calculation-removal-v0.1|Domain-specific design]]. **Proposed owner:** Organisations / Learning / Entitlements.

- **Trigger:** Formal removal is recorded but the applicable paid-unit progress snapshot or programme version is unavailable.
- **Contain and evidence:** Preserve the removal decision and progress/credit status separately. Identify programme, pathway, cutoff evidence and version without inventing a percentage.
- **Reconcile and recover:** Obtain the authoritative snapshot and approved weights, compare exact fractions to bands, and reconcile the same removal identity; check D-604 for its specified pre-start case rather than inventing a start.
- **Exit / handoff:** Once facts and authority are established, apply the standard eligible automatic rule without duplicating credit; uncertain scope goes to authorised review.
- **Synthetic probe — unexecuted:** Removal is confirmed but the progress read times out: credit remains undetermined, not automatically full or zero.
- **Remaining gate:** Progress cutoff, correction mechanics and D-604 precise credit-calendar calculation remain open.

## R05-16 — Two half credits at expiry

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-calculation-halves-v0.1|Domain-specific design]]. **Proposed owner:** Entitlements / authorised organisation support.

- **Trigger:** A proposed redemption uses two eligible halves and one expiry is imminent or just reached.
- **Contain and evidence:** Identify both unused fractions, their own expiries, programme/pathway and actual committed redemption time. A request or tentative reservation is not the commit.
- **Reconcile and recover:** Under D-605, both fractions must be valid strictly before their own expiry at commit. If one is expired, do not consume either as a pair; retain the other unused half if still valid.
- **Exit / handoff:** Notify only the authorised actor of the factual outcome; do not extend expiry, invent a cash value or assume a reservation changes the decision.
- **Synthetic probe — unexecuted:** A expires at 10:00 and commit is at 10:00: pair is invalid and unconsumed B retains its own expiry.
- **Remaining gate:** Reservation, valuation, trusted timestamp and precise storage mechanics remain open.

## R05-17 — Concurrent redemption of same credit

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-calculation-halves-v0.1|Domain-specific design]]. **Proposed owner:** Entitlements / authorised finance.

- **Trigger:** Two redemption attempts may have claimed the same full credit or contributing half.
- **Contain and evidence:** Record the operation identities, source fractions and authoritative committed outcomes; distinguish retries of one operation from a genuinely separate request.
- **Reconcile and recover:** Reconcile the committed state before issuing any second effect. Proposed local invariant: each fraction can be consumed at most once, and a two-half claim commits both or neither.
- **Exit / handoff:** If an external payment or order effect is unknown, handle it independently rather than silently reversing or repeating it. Escalate inconsistent evidence.
- **Synthetic probe — unexecuted:** Two concurrent requests share one valid half: no two successful consumptions, even when one response is lost.
- **Remaining gate:** Transaction implementation, correction authority and financial terms remain open.

## R05-18 — Withdrawn source remains in search

**Source:** [[academy-runbook-access-telemetry-failure-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-retrieval-design-propagation-v0.1|Domain-specific design]]. **Proposed owner:** Curriculum / source owner / retrieval operations.

- **Trigger:** A source has been withdrawn or its permitted purpose changed, but derived search results still exist.
- **Contain and evidence:** Verify source/version, admission and scope. Immediately apply the current independent eligibility check; index cleanup is not the only guard.
- **Reconcile and recover:** Track affected fragments, caches, indexes and known external destinations separately; retry safe cleanup and investigate missing acknowledgements. Do not expose withdrawn material because indexing lags.
- **Exit / handoff:** Re-admit a corrected source only after separate authorised review and version checks; an already disclosed copy cannot be recalled by changing a local index.
- **Synthetic probe — unexecuted:** A stale fragment remains after withdrawal: retrieval denies it while derivative cleanup remains pending.
- **Remaining gate:** Lineage completeness, propagation targets, processor terms and correction/continuity policy remain open.

## R05-19 — Progress save acknowledgement lost

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-data-lifecycle-curriculum-learning-v0.1|Domain-specific design]]. **Proposed owner:** Learning / support.

- **Trigger:** A learner loses the response to a progress-save operation and cannot tell whether it committed.
- **Contain and evidence:** Use the original operation identity, account, programme and content-version reference; avoid raw learning activity in broad operational logs.
- **Reconcile and recover:** Reconcile the authoritative progress state before replay. An unknown result is neither confirmed saved nor failed, and the saved progress itself is not a formal pass.
- **Exit / handoff:** If a retry is appropriate, preserve operation identity and recheck current entitlement/version; report only confirmed progress.
- **Synthetic probe — unexecuted:** Database commit succeeds but response is lost: reconciliation returns the saved fact without a second creditable completion.
- **Remaining gate:** Idempotency mechanism, version migration and user-facing language remain open.

## R05-20 — Assessment evidence and receipt disagree

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-human-assessment-intake-v0.1|Domain-specific design]]. **Proposed owner:** Assessment / authorised reviewer.

- **Trigger:** A learner reports submission, but evidence storage, assessment record or receipt disagree.
- **Contain and evidence:** Separate uploaded bytes, durable protected object, submission record, actual submission time and human review status; restrict access to evidence.
- **Reconcile and recover:** Reconcile each authoritative state and preserve the original operation identity. Do not invent timely acceptance from a receipt or create a replacement record that masks uncertainty.
- **Exit / handoff:** An eligible pre-expiry submission remains available for later independent human review; interruption is not automatic failure or a general access extension.
- **Synthetic probe — unexecuted:** Object upload succeeds but assessment commit is unknown: no accepted result until the owner reconciles it.
- **Remaining gate:** Submission cutoff evidence, object integrity, storage and fairness process remain open.

## R05-21 — Assigned assessor unavailable or conflicted

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-human-assessment-assignment-v0.1|Domain-specific design]]. **Proposed owner:** Assessment / authorised assessment coordinator.

- **Trigger:** A scheduled independent human assessor becomes unavailable or a conflict is identified.
- **Contain and evidence:** Protect evidence and capture the actual assignment and relevant scope; an AI or unassigned staff member cannot substitute as the formal decision-maker.
- **Reconcile and recover:** Pause the affected formal review and seek an independently authorised, suitable human assignment through the approved process; maintain the learner’s eligible submission and applicable disclosures.
- **Exit / handoff:** Resume only with an authorised independent human and applicable safeguards. Communicate factual interruption without declaring automatic failure or promising an unapproved deadline.
- **Synthetic probe — unexecuted:** Assessor withdraws after scheduling: evidence is not released to an unassigned replacement and no automated pass/fail is issued.
- **Remaining gate:** Conflict standards, assignment capacity and scheduling remain open.

## R05-22 — Completion confirmed but certificate not issued

**Source:** [[academy-runbook-learning-payment-disruption-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-human-assessment-credential-v0.1|Domain-specific design]]. **Proposed owner:** Assessment / Qualifications / support.

- **Trigger:** An authorised human result is recorded, but credential issuance or delivery fails or is uncertain.
- **Contain and evidence:** Read the independent human decision, completion and credential issuance states separately; delivery failure is not proof issuance failed.
- **Reconcile and recover:** Reconcile the original authorised issuance identity before retrying, preventing duplicate credentials. Correct errors only through authorised human review, not automatic revocation.
- **Exit / handoff:** Preserve verified completion while issuance is pending or unknown; give only permitted status and retain earned-certificate access boundaries.
- **Synthetic probe — unexecuted:** Issuance commits but response is lost: reconcile the existing credential instead of issuing another.
- **Remaining gate:** Credential format, issuance authority, recovery and human review procedure remain open.

## R05-23 — Denial oversight delivery unavailable

**Source:** [[academy-runbook-persona-pause-and-recovery-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-worker-candidate-denial-review-v0.1|Domain-specific design]]. **Proposed owner:** Persona / Governance / Nex oversight.

- **Trigger:** An actual persona denial is recorded but its required oversight route is unavailable or outcome unknown.
- **Contain and evidence:** Preserve every actual denial with minimum scoped evidence and distinguish it from a failed policy check. Do not merge unrelated events into one denial.
- **Reconcile and recover:** Keep the denied action denied. Reconcile the Nex-to-Founder review obligation through an independently approved process; retries may group related events only while retaining all individual records.
- **Exit / handoff:** Founder review does not itself execute the original action; recheck all separate consent, authority and request status before any later action.
- **Synthetic probe — unexecuted:** Three related denials and one unrelated denial remain four attributable events despite a queue outage.
- **Remaining gate:** Oversight durability, safe escalation, staffing and retention remain open.

## R05-24 — Persona paused during remote work

**Source:** [[academy-runbook-persona-pause-and-recovery-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-retrieval-design-persona-v0.1|Domain-specific design]]. **Proposed owner:** Founder / authorised incident responder / persona owner.

- **Trigger:** A persona capability is paused while a tool or remote request may already be in flight.
- **Contain and evidence:** Record authorised pause scope and each action as unstarted, stopped, completed, unstoppable or unknown using available evidence; do not claim a completed effect was undone.
- **Reconcile and recover:** Stop new affected work and stop in-flight work where safe; reconcile uncertain remote effects before any repeat. Do not fall back to an unapproved provider or automatically replay denied/withdrawn requests.
- **Exit / handoff:** Founder approval is required for restart, followed by fresh permission, privacy, scope and required-trace checks; unresolved affected interactions remain unavailable.
- **Synthetic probe — unexecuted:** A tool action finishes just before pause takes effect: it remains recorded as completed, not rolled back.
- **Remaining gate:** Remote cancellation, restart controls, incident roles and provider selection remain open.

## R05-25 — Restore contains stale access or withdrawn data

**Source:** [[academy-runbook-backup-restore-and-service-recovery-v1.1|Approved runbook at stated scope]]. **Related working design:** [[academy-privacy-lifecycle-contract-batch-v0.1|Domain-specific design]]. **Proposed owner:** Data owner / authorised recovery operator.

- **Trigger:** A proposed restore may contain older permissions, withdrawals, personal data or records missing newer transactions.
- **Contain and evidence:** Identify approved source, target, data classification and last trustworthy control evidence; a successful backup job alone is not proof of a usable restore.
- **Reconcile and recover:** Restore into an authorised isolated/quarantined target and reconcile current revocations, holds, deletions, source admissions and post-backup business events. If current controls are unavailable, do not activate the affected data.
- **Exit / handoff:** Return service only after authorised integrity, access, trace and reconciliation checks and any applicable Founder restart/release decision; record unresolved data loss and cases separately.
- **Synthetic probe — unexecuted:** Backup has a withdrawn private fragment and a revoked grant: neither becomes usable simply because restore succeeds.
- **Remaining gate:** Backup schedule, key custody, region, RPO/RTO, staffing and actual rehearsal remain open.

## Cross-case controls

[[academy-programme-calendar-boundary-decision-v1.0|D-603]] governs the specified programme-year calendar; it does not change the 168-hour invitation rule or silently resolve D-604 credit duration. [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] governs its narrow sponsored pre-start exception. [[academy-credit-redemption-boundary-decision-v1.0|D-605]] requires validity strictly before expiry at committed redemption. Human assessment is independent; optional external review is deferred under D-550, not a new pre-development gate. Qualified legal and privacy duties, applicable consent and human authority remain. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|34-item provisional register]] remains the status source; frontend/onboarding is a separate Founder-led discussion and completed Tech PMO approval precedes development in a separate chat.
