---
title: "Academy — Communications Event Handoff Contracts Batch"
version: "0.1"
status: draft
---

# Communications event handoffs — 25 scoped design items

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-communications-event-handoff-approval-v1.0|D-612]] approves this batch at its stated working scope; legal, operational, provider and detailed-design decisions remain open.

Following [[academy-source-design-trace-batch-02-approval-v1.0|D-611]], this batch makes **25 specific cross-module handoffs** more operational than the existing event packs: authoritative facts, recipient boundaries, dispatch revalidation, ambiguous outcomes and candidate probes are explicit. These are existing event identifiers, not 25 additional business requirements or a claim of exhaustive coverage. [[academy-communications-business-event-review-bulk-v1.0|D-551 business-event approval]] covers its stated scope; [[academy-communication-delivery-design-approval-v1.0|D-599]] approved the earlier delivery design at working scope. Later controlled decisions prevail, especially [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] and [[academy-credit-redemption-boundary-decision-v1.0|D-605]]. Earlier packs are working evidence, not final implementation or legal authority.

**Further working detail:** [[academy-notice-content-contracts-batch-v0.1|25 notice content contracts]] are approved at working scope (D-643) and propose conditional copy and source/recipient guards; wording, channels and sending are not approved.

## Shared proposed handoff controls

The fact owner supplies an opaque occurrence reference, version, scope, effective time and minimal references, not a raw token, private evidence, payment payload or conversation to a generic notice queue. The producer commits or durably reconciles the fact and notice intent together or via an equivalent recoverable boundary; no distributed atomicity is presumed. Each recipient-purpose-notice version is distinct from an external attempt. Current access, destination, fact and lawful basis must be rechecked at dispatch/presentation; missing authority or required policy holds the disclosure. Audit records state why, without unnecessary private content. A provider acceptance is not delivery or reading; unknown external effects require reconciliation, not a claim of exactly-once sending. Historical notices may remain factual but cannot be represented as current. Recalling an already delivered message is not guaranteed. Contract field names and transport are logical proposals, not a chosen API, provider, template or technology.

## H03-01 — CM-A01: Initial address verification

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-account-v0.1|Account event delivery pack]] (CM-A01). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Identity owns the challenge version and expiry; pass an opaque challenge reference, target address reference and occurrence, not an account profile or raw token in a generic queue.
- **Recipient and authority:** Resolve the destination only for the challenge; a claimed address is not an authenticated account or a grant to other account facts.
- **Current-state check:** Immediately before sending, confirm that this exact challenge remains current and unexpired; suppress superseded challenges.
- **Failure and recovery:** If dispatch outcome is unknown, reconcile attempt before any resend; a later arrival of an old challenge cannot validate against the current challenge.
- **Synthetic check — unexecuted:** Replace challenge A with B while A is queued; A is suppressed or arrives unusable, and B remains independently valid.
- **Residual gate:** Challenge delivery mechanism, expiration interval, abuse limits and provider idempotency remain open.

## H03-02 — CM-A02: Secondary-address challenge

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-account-v0.1|Account event delivery pack]] (CM-A02). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Identity owns the add-secondary request and independent B challenge; the event points to request, subject and address reference, never a generic password or profile payload.
- **Recipient and authority:** Send only to proposed B; check verified A and any applicable organisation approval independently before issuing. The target must not learn whether another account exists.
- **Current-state check:** Check the same request and approval are still live at issue/dispatch; delivery cannot verify or activate B.
- **Failure and recovery:** If required approval is unresolved hold the request; an expired or withdrawn request cannot acquire authority from a queued notice.
- **Synthetic check — unexecuted:** Withdraw required B2B approval before dispatch: no usable B challenge is issued.
- **Residual gate:** Approval actor, safe wording, challenge duration and secondary-address collision handling require detailed verification.

## H03-03 — CM-A03: Secondary-address expiry reminder

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-account-v0.1|Account event delivery pack]] (CM-A03). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Identity provides B verification version and authoritative expiry to an in-experience reminder intent, keyed to that verification occurrence.
- **Recipient and authority:** Show to the authenticated account holder only; no B address or account data exposed to an unrelated organisation actor.
- **Current-state check:** Five days before expiry is the stated reminder direction; on each display re-read current B verification and stop the old reminder after re-verification.
- **Failure and recovery:** Unavailable verification state means do not claim B is about to expire; retain a recoverable pending intent.
- **Synthetic check — unexecuted:** Reverify B after the reminder was queued: the old reminder is no longer displayed.
- **Residual gate:** Display scheduling, expiry precision and accessible presentation remain to be designed separately.

## H03-04 — CM-A04: Expired secondary-address route

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-account-v0.1|Account event delivery pack]] (CM-A04). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Identity emits expiry for a specific verification and gives only a reference to current recovery eligibility; the active A notice and in-experience status are separate intents.
- **Recipient and authority:** Use the currently active A for the expiry notice; any B renewal challenge is limited to an eligible renewal route and never conveys other account information.
- **Current-state check:** Before a renewal challenge, check current post-expiry eligibility and verified A requirements; the exact 15-day endpoint remains unresolved.
- **Failure and recovery:** An indeterminate boundary or unavailable eligibility policy is held for authorised determination, not treated as a recovery grant.
- **Synthetic check — unexecuted:** Request renewal at the unresolved endpoint: no usable challenge until policy is determined.
- **Residual gate:** Exact endpoint, trusted timestamp and delivery of inaccessible-A support require decision.

## H03-05 — CM-AS01: Assessment readiness status

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-assessment-v0.1|Assessment event delivery pack]] (CM-AS01). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Assessment owns an evaluation reference tied to learner, pathway and prerequisites; the notice fetches the current permitted readiness state rather than copying evidence into the queue.
- **Recipient and authority:** Only the learner and separately authorised actors see their permitted version; readiness is not a human assessment result or certificate.
- **Current-state check:** Re-evaluate before showing current-ready language; preserve earlier evaluations as history without advertising them as current.
- **Failure and recovery:** If prerequisite evidence is stale or missing, show pending/unknown if authorised rather than ready.
- **Synthetic check — unexecuted:** A prerequisite is withdrawn after a positive evaluation: the learner is not told they are currently ready.
- **Residual gate:** Readiness rule version, prerequisite freshness and disclosure copy remain open.

## H03-06 — CM-AS02: Assessment receipt and evidence durability

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-assessment-v0.1|Assessment event delivery pack]] (CM-AS02). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Assessment owns submission identity, logical evidence reference and capture outcome; storage confirmation and assessment acceptance are distinct facts. Never put ZIP contents, raw responses or assessor notes in the notice intent.
- **Recipient and authority:** Learner receives only their own accepted, pending or unknown state; sponsor status requires an independent policy check.
- **Current-state check:** A receipt may say accepted only when the owning process confirms required evidence and durable acceptance; client upload acknowledgement is not enough.
- **Failure and recovery:** If acknowledgement is lost after a possible commit, reconcile using the submission identity before retry or confirmation; do not create a second accepted submission merely to send a receipt.
- **Synthetic check — unexecuted:** Evidence store accepts bytes but assessment commit outcome is unknown: no accepted receipt until the authoritative record is reconciled.
- **Residual gate:** Evidence durability, malware handling, timing cutoff and storage selection remain open.

## H03-07 — CM-AS03: Review disclosure and human assignment

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-assessment-v0.1|Assessment event delivery pack]] (CM-AS03). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Assessment supplies review identity, scheduled state, applicable disclosure version and verified assignment reference; the communications handoff carries no private evidence.
- **Recipient and authority:** Send required pre-review information to the relevant learner; assigned human access and any recording use require their own checks. Acknowledgement is not a substitute for a lawful basis or consent.
- **Current-state check:** Recheck current assignment and scheduled state before asserting that formal evidence collection can proceed; changed assignment does not silently authorise a replacement.
- **Failure and recovery:** If human assignment is absent or disclosure delivery cannot be established, hold the affected collection step for the authorised process rather than inventing consent.
- **Synthetic check — unexecuted:** Assessor is removed after scheduling but before formal review: no notice claims the review is ready to collect formal evidence.
- **Residual gate:** Applicable legal basis, disclosure delivery evidence, scheduling and reassignment capacity remain open.

## H03-08 — CM-AS04: Interrupted review

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-assessment-v0.1|Assessment event delivery pack]] (CM-AS04). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Assessment records interruption against the specific review and timely-submission evidence; communications references the actual interruption and any approved next route.
- **Recipient and authority:** Disclose only to the learner and independently authorised case participants; an interruption is not a pass, fail or blanket access extension.
- **Current-state check:** Distinguish historical interruption from present scheduling; preserve eligible pre-expiry submission while the independent human route is arranged.
- **Failure and recovery:** If review status or reassessment route is unknown, communicate only the confirmed interruption and hold unsupported next-step promises.
- **Synthetic check — unexecuted:** Review stops after an eligible timely submission: no automatic failure or general study-access extension follows.
- **Residual gate:** Fair rescheduling, capacity, recording retention and exact eligibility evidence remain open.

## H03-09 — CM-AS05: Result and certificate are separate

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-assessment-v0.1|Assessment event delivery pack]] (CM-AS05). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Assessment owns the committed human decision and feedback references; Qualifications owns the distinct credential issuance state. Create separate factual notice versions when the state changes.
- **Recipient and authority:** Learner sees permitted outcome and challenge route; any sponsor sees only separately authorised status, not answers, private chat or assessor notes.
- **Current-state check:** Read current decision and credential state independently before presentation; a completion decision cannot be rendered as certificate issued.
- **Failure and recovery:** If credential status is unavailable, retain confirmed assessment result and label credential status unknown rather than suppressing or fabricating either fact.
- **Synthetic check — unexecuted:** Human decision is committed while certificate issuance is pending: result is shown without an issued-certificate claim.
- **Residual gate:** Challenge route, permitted sponsor fields, credential corrections and retention remain open.

## H03-10 — CM-F01: FQP nomination status

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-faculty-v0.1|Faculty event delivery pack]] (CM-F01). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Qualifications owns nomination/application occurrence and its review state; pass candidate and nominator relationship references rather than application contents.
- **Recipient and authority:** Candidate and authorised nominator receive separately resolved minimum status; nomination is neither admission nor qualification.
- **Current-state check:** Recheck the nominator’s current relationship and scope immediately before dispatch.
- **Failure and recovery:** When nominator authority is revoked, suppress that recipient’s restricted notice without preventing the candidate’s independently eligible status.
- **Synthetic check — unexecuted:** Organisation nominator loses authority while a notice waits: candidate may receive their status; former nominator receives no candidate details.
- **Residual gate:** Nomination authority, retention and recipient notice rules require further policy and legal review.

## H03-11 — CM-F02: Offer and payment preconditions

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-faculty-v0.1|Faculty event delivery pack]] (CM-F02). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Qualifications and Payments provide references to verified eligibility and an actually approved offer/version; the message does not calculate a discount.
- **Recipient and authority:** Candidate may see their own applicable offer before self-funded payment; no employer gets personal pricing or eligibility merely by nomination.
- **Current-state check:** At presentation ensure the offer applies to this candidate, pathway and current version; unverified experience is not offer evidence.
- **Failure and recovery:** Missing verification or expired/replaced offer means pending or no offer, not a guessed amount or payment obligation.
- **Synthetic check — unexecuted:** Applicant claims teaching experience but verification is pending: no discount or approved offer is asserted.
- **Residual gate:** Actual FQP offers, amounts, eligibility terms and legal copy remain open.

## H03-12 — CM-F05: Qualification versus assignment

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-faculty-v0.1|Faculty event delivery pack]] (CM-F05). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Qualifications supplies the human qualification decision; the separate assignment owner supplies any scoped learner assignment. These are independent notice facts.
- **Recipient and authority:** Candidate can receive their own decision; an assignment actor must have separate authority for the specific assignment. Qualification does not grant self-assessment or access to learners.
- **Current-state check:** Recheck actual assignment and, for relevant demonstration, supervision before asserting a real-learner activity is scheduled.
- **Failure and recovery:** If qualification exists but assignment or required supervision is absent, notify only confirmed qualification and retain a pending operational step.
- **Synthetic check — unexecuted:** Qualified candidate has no assignment: no message says they are assigned or may independently assess learners.
- **Residual gate:** Assignment policy, real supervision capacity and role grant mechanisms remain open.

## H03-13 — CM-I01: Invitation delivery after issue

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-invitations-v0.1|Invitations event delivery pack]] (CM-I01). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Organisations owns issue/queue timestamp, invitation reference, version and seat reservation. Communications records attempts separately; queue/provider delivery does not own invitation validity.
- **Recipient and authority:** Only the intended address receives the scoped acceptance route; issuer status is separately authorised and must not expose another account.
- **Current-state check:** Check invitation remains current before dispatch; acceptance independently enforces expiry at or after 168 elapsed hours from issue/queue.
- **Failure and recovery:** A provider outage, late delivery or unknown send result does not reset the clock; new issuance requires fresh capacity and identity checks.
- **Synthetic check — unexecuted:** Provider delivers an old invitation after 168 hours: the acceptance route rejects it without restarting the clock.
- **Residual gate:** Exact issue/queue evidence, token protection, reissue authority and clock trust remain open.

## H03-14 — CM-I02: Cancellation and acceptance race

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-invitations-v0.1|Invitations event delivery pack]] (CM-I02). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Organisations commits the authoritative invitation transition and seat-reservation outcome; each notice references the winning version, not client request order.
- **Recipient and authority:** The intended learner and organisation representative receive only their separately permitted state and release information.
- **Current-state check:** Re-read the authoritative transition before presenting current state; distinguish a requested cancellation from committed cancellation and pending seat release.
- **Failure and recovery:** If acceptance and cancellation race, resolve the committed winner in the owner before sending contradictory current-state notices; unknown outcome is investigated.
- **Synthetic check — unexecuted:** Acceptance commits before cancellation: do not report the same invitation as both currently accepted and successfully cancelled.
- **Residual gate:** Concurrency control, release timing, retained event history and correction workflow remain open.

## H03-15 — CM-I04: Suspension and removal notices

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-invitations-v0.1|Invitations event delivery pack]] (CM-I04). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Organisations supplies a specific confirmed action and scope; Entitlements supplies independently verified effect, if available. A suspension and a formal removal are different occurrences.
- **Recipient and authority:** Notify the affected learner and separately authorised organisation actors with only their permitted facts; no unrelated programme or private activity details.
- **Current-state check:** Recheck whether suspension is currently active; an expired or reversed historical suspension must not be described as present.
- **Failure and recovery:** Suspend does not by itself pause the clock or create credit. If credit assessment after formal removal is pending, say pending rather than assigning a value.
- **Synthetic check — unexecuted:** Suspension is reversed before a queued current-status notice: suppress or replace the stale notice; no credit is generated.
- **Residual gate:** Permitted recipient fields, reversal semantics and actual terms remain open.

## H03-16 — CM-I05: Credit determination notice

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-invitations-v0.1|Invitations event delivery pack]] (CM-I05). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Entitlements owns the actual removal decision, progress snapshot, credit size, eligible programme/pathway and applicable expiry rule. The notice references that determination and its rule version.
- **Recipient and authority:** Only an authorised organisation actor receives the scoped credit status; a message is not a reservation, valuation or credit grant.
- **Current-state check:** Use ≤20% full, >20–50% half, >50% none where the standard rule applies. D-604 grants a full same-programme credit expiring one year after removal for the specified paid sponsored pre-start case with no paid unit completed; precise calendar/leap-day calculation is open.
- **Failure and recovery:** If applicability or expiry cannot be determined, hold the expiry claim; D-605 requires credit valid strictly before each expiry at committed redemption, and unused halves retain separate expiries.
- **Synthetic check — unexecuted:** Specified paid sponsored pre-start removal with no paid unit complete: do not report a fictional programme start or automatically use original-programme expiry.
- **Residual gate:** Credit valuation, offer terms, D-604 exact duration calendar and two-half reservation remain open.

## H03-17 — CM-L03: Programme-term expiry

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-learning-v0.1|Learning event delivery pack]] (CM-L03). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Entitlements owns each programme-specific start, expiry, extension and status; an expiry reminder references the programme and calculation version.
- **Recipient and authority:** Only the learner and independently permitted actors receive scoped programme status; no automatic charge or renewal is implied.
- **Current-state check:** At dispatch recompute from current authoritative expiry, including an approved extension; D-603 applies to programme-year anniversaries and strict-before expiry.
- **Failure and recovery:** If time, extension or source evidence is unavailable, hold the current-status assertion; do not extrapolate a clock from delivery or another programme.
- **Synthetic check — unexecuted:** Extension is approved while an old expiry notice waits: no notice describes the superseded date as current.
- **Residual gate:** Reminder schedule, timezone display and source-clock trust are not selected.

## H03-18 — CM-L04: Saved progress and content change

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-learning-v0.1|Learning event delivery pack]] (CM-L04). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Learning owns progress commit outcome and its content-version reference; Curriculum owns published version changes. A message distinguishes these two facts.
- **Recipient and authority:** Learner receives only their own state; a programme change announcement must not expose another learner’s progress.
- **Current-state check:** Report saved only after authoritative confirmation; a new content version is presented only after authorised publication.
- **Failure and recovery:** If the save response is lost, reconcile the operation identity before saying saved or offering a duplicate effect; never infer publication from a draft edit.
- **Synthetic check — unexecuted:** Progress write may have committed but acknowledgement is lost: show pending/unknown until reconciled, not a fabricated completion.
- **Residual gate:** Content migration rules, persistence mechanism and notice timing remain open.

## H03-19 — CM-O03: Organisation verification delay

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-organisation-v0.1|Organisation event delivery pack]] (CM-O03). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Organisation review owns receipt of the required-information set, current case state and any confirmed delay; pass the case reference and factual next route only.
- **Recipient and authority:** Send only to an authorised registrant or representative, after checking current relationship; evidence documents and identifiers do not travel in a broad notice.
- **Current-state check:** The source gives 24 working hours as direction after required-information submission; do not calculate a promised deadline without an approved working calendar and capacity.
- **Failure and recovery:** When calendar or completeness is unknown, communicate only verified case status; do not treat delay or elapsed time as verification.
- **Synthetic check — unexecuted:** Working calendar is unresolved: a case may show pending, but no exact deadline or verified status is invented.
- **Residual gate:** Working calendar, staffing, escalation and legal communication obligations remain open.

## H03-20 — CM-P02: Verified payment with pending activation

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-payments-v0.1|Payments event delivery pack]] (CM-P02). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Payments owns verified payment evidence; Entitlements owns a separate activation state. Correlate the buyer, purchase and programme without forwarding raw provider payload.
- **Recipient and authority:** Only an authorised buyer sees the relevant purchase and access status; payment confirmation is not qualification or AG completion.
- **Current-state check:** Resolve both owner states independently: confirmed payment may coexist with pending or unknown activation.
- **Failure and recovery:** A retry of activation must not create another payment. If payment is verified but access is delayed, route investigation rather than asking the learner to pay again solely for activation.
- **Synthetic check — unexecuted:** Verified charge and delayed entitlement: state payment confirmed, access pending; do not emit a repeat-charge instruction.
- **Residual gate:** Provider verification, entitlement correlation, incident ownership and approved terms remain open.

## H03-21 — CM-P03: Unknown remote payment outcome

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-payments-v0.1|Payments event delivery pack]] (CM-P03). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Payments owns an attempt identity, reconciliation case and trusted provider evidence; a timeout after submission is an unknown outcome, not a confirmed failure.
- **Recipient and authority:** Give the authorised buyer a minimal case reference and factual uncertainty; do not expose callback payload, another buyer or payment secrets.
- **Current-state check:** Recheck the provider/authorised review state before replacing an unknown notice with a definitive payment result.
- **Failure and recovery:** Do not blindly repeat a potentially non-idempotent charge after timeout; reconcile or use a separately verified provider idempotency contract and authorised remediation.
- **Synthetic check — unexecuted:** Provider times out after possibly charging: no false failed/paid notice and no automatic second charge.
- **Residual gate:** Provider capabilities, retry policy, manual reconciliation staffing and refund policy remain open.

## H03-22 — CM-P05: Dispute or refund request

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-payments-v0.1|Payments event delivery pack]] (CM-P05). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Payments or Support owns the request identity and actual review state, separate from the payment transaction and any later refund effect.
- **Recipient and authority:** Only an authorised requester receives their case status; sponsor or support access requires its own scoped policy.
- **Current-state check:** Acknowledgement means request captured, not approved, paid or resolved; any outcome must come from authorised review and actual payment evidence.
- **Failure and recovery:** If capture outcome or external refund effect is uncertain, reconcile before asserting receipt or retrying a potentially duplicate refund.
- **Synthetic check — unexecuted:** Refund request is received but not reviewed: acknowledge the request without promising an amount, deadline or entitlement.
- **Residual gate:** Applicable rights, policies, staffing and external payment/refund mechanisms remain open.

## H03-23 — CM-X01: Each persona denial reaches oversight

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-safety-v0.1|Safety event delivery pack]] (CM-X01). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Persona/Auth records each actual denial with its own reference, action and minimal policy reason; Nex routes necessary review evidence to Founder without disclosing full conversations by default.
- **Recipient and authority:** Requester receives a safe inability/status; Founder review and any subsequent execution require separate scope and privacy authority.
- **Current-state check:** Related retries may be grouped for triage but must retain each underlying denial and not merge unrelated events.
- **Failure and recovery:** Unavailable oversight transport leaves the denial denied and review pending; retry delivery of the review intent without silently granting or executing the request.
- **Synthetic check — unexecuted:** Three related denials and one unrelated denial: four attributable records exist and the unrelated case remains distinguishable.
- **Residual gate:** Oversight availability, grouping policy, retention, staffing and execution authority remain open.

## H03-24 — CM-S03: AI support limit and human route

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-support-v0.1|Support event delivery pack]] (CM-S03). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Support owns confirmed usage/exhaustion and the availability of a human request route; the intent references the configured rule and case, not sensitive conversation text.
- **Recipient and authority:** Only the requester sees their own support state. A handoff shares only independently authorised minimum context; it does not grant persona access to protected human support data.
- **Current-state check:** Before describing a limit as exhausted, confirm the applicable configured rule and current count. Describe a human request route only if it actually exists.
- **Failure and recovery:** If quota configuration or human availability is unknown, do not fabricate a count, fee, reset time or immediate service promise.
- **Synthetic check — unexecuted:** Quota is not configured: no exhaustion statement is sent and no fee is inferred.
- **Residual gate:** Limit, counting, reset, staffing, channel and response commitments remain open.

## H03-25 — CM-T04: Suspected teaching error report

**Source and working evidence:** [[academy-communications-business-event-review-bulk-v1.0|Approved business-event review]]; [[academy-communication-delivery-persona-v0.1|Persona event delivery pack]] (CM-T04). Controlled source restrictions and later decisions prevail.

- **Fact owner and contract:** Persona/Support records a learner’s report and case reference; Curriculum alone records a reviewed content correction and published version.
- **Recipient and authority:** Report status belongs to the learner and separately authorised reviewers; do not disclose unrelated content or another learner’s report.
- **Current-state check:** Distinguish report received, under review and approved publication; an AI report is not itself a lesson change.
- **Failure and recovery:** If a review or publication outcome is unknown, preserve the report and communicate only the confirmed stage; no silent rewrite.
- **Synthetic check — unexecuted:** Report is accepted but no content change is approved: do not tell the learner the curriculum has been corrected.
- **Residual gate:** Human review ownership, correction lifecycle, retention and communication policy remain open.

## Cross-batch operating dependencies

These contracts propose safe processing and actionable human queues; they do not claim people have been staffed, a legal basis determined, channels approved, or technical delivery selected. Qualified privacy/legal review, applicable mandatory duties and independent human assessment remain. A held notice needs accountable ownership, visibility and a reviewed resolution process, not an invented deadline. If recipient authority is later removed, prevent further disclosure but do not promise retraction. Supplier callbacks must be authenticated/correlated once a provider is selected. Specify retention, lawful deletion/hold, accessibility, schedule, template and alert thresholds before operation.

[[academy-tech-pmo-authoring-and-delivery-register-v0.1|The 34-item provisional register]] remains the status authority: this batch is not item completion, technology selection, product testing, development authorisation or release approval. Frontend and onboarding remain a separate screen-by-screen Founder discussion. The item list is not an exhaustive inventory of communications or requirements.
