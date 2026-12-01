---
title: "Academy — Notice Content Contracts"
version: "0.1"
status: draft
---

# Notice content contracts — 25 source-linked drafts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-notice-content-contracts-approval-v1.0|D-643]] approves the contracts at their stated working scope, not illustrative copy, live messaging, channels or providers.

Following [[academy-human-assessment-decision-evidence-approval-v1.0|D-642]], these contracts elaborate the approved-scope [[academy-communications-event-handoff-contracts-batch-v0.1|H03 event handoffs]] and [[academy-communications-business-event-review-bulk-v1.0|D-551 business-event requirements]]. Each proposes one audience-scoped, plain-language message example with source facts, rendering guard, privacy boundary and an unexecuted check. This is **draft copy for review**, not approved templates, a new business-event requirement, a selected provider/channel, legal notice, screen design or permission to send. The Founder-led frontend/onboarding discussion remains separate; controlled rules and later decisions prevail.

## Proposed rendering and delivery contract

The owning domain supplies the current event and authorised minimum references; the renderer independently rechecks recipient/account, purpose, current relationship, entitlement, disclosure policy, destination, source version, applicable lawful basis and factual state. Queue intent carries opaque references rather than raw proof, payment payload, personal conversation or assessment content. For ordinary email use the current active address; secondary-address proof/eligible renewal/recovery are separately controlled exceptions, not blanket alternate destinations. Each example below describes one logical recipient variant; any sponsor, staff or human-oversight version requires its own independently authorised fields and content.

Bracketed values are placeholders, not approved field names or a selected link mechanism. Before rendering, verify every required placeholder has an authorised, current, correctly scoped value; if not, withhold or select a separately approved safe unknown variant—never substitute an empty string or invented success. Optional fragments, such as a genuinely available human route, appear only when their independent condition is established. Normalize and escape untrusted data for the selected channel; never let a model or user-supplied value change template logic. Localise times from the authoritative instant with an explicit timezone and reviewed precision. No URL, code or actual recipient is supplied here; verification capabilities require a separately reviewed protected mechanism and must not leak into general logs.

A factual historical notice and a current-state message are distinct. Recheck at send/presentation; for a channel that cannot recheck on reading, visibly qualify changeable state with an authorised as-of time and do not imply it remains current upon later delivery. An as-of time must itself be supported; otherwise withhold the assertion. Record suppressed, queued, provider-accepted, delivered only when evidenced, failed and unknown separately. A provider acceptance is not learner receipt or business completion. Unknown effects are reconciled before unsafe resend, without assuming exactly-once delivery or promising recall of already delivered messages. Mandatory legal/privacy obligations, accessible presentation and human operating capacity need qualified review. All example copy and probes are **unapproved and unexecuted**; no live communication is authorised.

## N34-01 — CM-A01: Initial address verification

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-01 — CM-A01: Initial address verification|H03-01]].

- **Proposed recipient:** Address targeted by the current initial challenge.
- **Illustrative copy — unapproved:** “A request was made to verify this address for Academy. Use the current verification route if you made this request.”
- **Required source facts:** Current challenge occurrence and permitted verification route; no account profile or asserted identity.
- **Render / dispatch guard:** Only render while the exact challenge is current and unexpired; recipient receives only this challenge under the approved flow.
- **Disclosure and failure boundary:** Do not include unrelated account details or reveal whether an account exists. Credentials or challenge secrets are confined to a separately approved protected mechanism, never a generic queue or routine logs.
- **Synthetic probe — unexecuted:** A superseded challenge is delayed: no current verification status is claimed and an old proof cannot verify the replacement.
- **Remaining gate:** Proof method, expiry, abuse controls, channel, secure route and copy review.

## N34-02 — CM-A02: Secondary-address challenge

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-02 — CM-A02: Secondary-address challenge|H03-02]].

- **Proposed recipient:** Proposed secondary B only, for the exact eligible challenge.
- **Illustrative copy — unapproved:** “A request was made to verify this address. Complete the current verification step if you made this request.”
- **Required source facts:** Current B challenge and association occurrence; A-first proof and any B2B organisation approval checked by Auth.
- **Render / dispatch guard:** Issue and dispatch only while the exact flow, account scope and applicable approval remain current.
- **Disclosure and failure boundary:** Do not say another account owns the address or treat delivery as B proof; no raw proof in logs or generic intent.
- **Synthetic probe — unexecuted:** Organisation approval is withdrawn before send: no usable B challenge is issued.
- **Remaining gate:** Collision handling, approval actor, proof method, channel and legal wording.

## N34-03 — CM-A03: Secondary-address expiry reminder

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-03 — CM-A03: Secondary-address expiry reminder|H03-03]].

- **Proposed recipient:** Authenticated account holder in the approved in-experience context.
- **Illustrative copy — unapproved:** “Your secondary address verification is due to expire at [expiry_display]. Review its status before then.”
- **Required source facts:** Current verified B association, expiry and display precision; expiry_display from authorised source.
- **Render / dispatch guard:** Five days before expiry is the stated reminder direction; before display check the exact B version remains verified and has the same expiry.
- **Disclosure and failure boundary:** Do not expose B to another organisation or imply an expiry based on unknown last use. Suppress an old reminder after re-verification.
- **Synthetic probe — unexecuted:** B is reverified after reminder queued: do not show the old expiry as current.
- **Remaining gate:** Qualifying use, scheduling, clock precision, accessible presentation and recheck.

## N34-04 — CM-A04: Expired secondary-address route

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-04 — CM-A04: Expired secondary-address route|H03-04]].

- **Proposed recipient:** Account holder via currently active A or independently authenticated view.
- **Illustrative copy — unapproved:** “Your secondary address verification has expired.”
- **Required source facts:** Authoritative expiry state for the specific B and actual applicable renewal status.
- **Render / dispatch guard:** Send only when B is known expired; present any actual renewal action only after independently verifying current eligibility and the applicable route.
- **Disclosure and failure boundary:** Do not claim B remains verified or can recover the account merely because a renewal route exists; unresolved 15-day endpoint is not guessed.
- **Synthetic probe — unexecuted:** Request arrives exactly at unresolved renewal endpoint: no usable renewal challenge is promised until eligibility is determined.
- **Remaining gate:** Renewal endpoint, inaccessible-A recovery, time precision and safe presentation.

## N34-05 — CM-AS01: Assessment readiness status

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-05 — CM-AS01: Assessment readiness status|H03-05]].

- **Proposed recipient:** Learner currently authorised for the exact assessment.
- **Illustrative copy — unapproved:** “Your assessment readiness is [readiness_label]. Check the current requirements before you begin.”
- **Required source facts:** Current readiness evaluation and permitted coarse label for this assessment and learner.
- **Render / dispatch guard:** Use a ready label only if current prerequisites and permitted evaluation are established; otherwise show an authorised pending/unknown variant.
- **Disclosure and failure boundary:** Readiness is not a human result, formal submission or certificate; omit protected criteria or another learner’s details.
- **Synthetic probe — unexecuted:** Prerequisite is revoked before presentation: no notice says the learner is currently ready.
- **Remaining gate:** Readiness taxonomy, version/freshness and learner-visible details.

## N34-06 — CM-AS02: Assessment receipt and evidence durability

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-06 — CM-AS02: Assessment receipt and evidence durability|H03-06]].

- **Proposed recipient:** Learner entitled to the confirmed submission receipt.
- **Illustrative copy — unapproved:** “Your assessment submission was received. Reference: [submission_reference].”
- **Required source facts:** Confirmed Assessment-owned final submission and permitted receipt reference; not merely a successful file upload.
- **Render / dispatch guard:** Send an accepted receipt only when the authoritative finalisation and required evidence are confirmed; reconcile unknown commit before confirmation.
- **Disclosure and failure boundary:** Never include ZIP contents, answers, recording or private assessor notes. A pending outcome needs separate pending wording, not a fabricated receipt.
- **Synthetic probe — unexecuted:** Object storage accepted bytes but submission commit is unknown: no accepted-receipt wording is rendered.
- **Remaining gate:** Receipt format, evidence durability, cutoff, file validation and delivery policy.

## N34-07 — CM-AS03: Review disclosure and human assignment

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-07 — CM-AS03: Review disclosure and human assignment|H03-07]].

- **Proposed recipient:** Learner in the applicable AG/FDE formal-review flow.
- **Illustrative copy — unapproved:** “This formal review uses a recorded AI-conducted conversation. An assigned approved human will independently assess the relevant evidence. Review the applicable rules and permitted assistance before continuing.”
- **Required source facts:** Approved programme/standard, applicable disclosure version, recording/AI role and current human-assignment status.
- **Render / dispatch guard:** Present advance disclosure under the exact programme rule; do not claim ready-to-collect if required current assignment or disclosure conditions are unavailable.
- **Disclosure and failure boundary:** Acknowledgement is not by itself legal consent or approval of provider processing; do not imply a mandatory live human interview.
- **Synthetic probe — unexecuted:** Assessor is removed before a review requiring current assignment: no ready-to-proceed claim is sent.
- **Remaining gate:** Legal basis, disclosure delivery, programme-specific assistance, scheduling and provider.

## N34-08 — CM-AS04: Interrupted review

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-08 — CM-AS04: Interrupted review|H03-08]].

- **Proposed recipient:** Learner whose authorised review interruption is confirmed.
- **Illustrative copy — unapproved:** “Your review was interrupted.”
- **Required source facts:** Actual interruption occurrence and current review state; an available next action only if confirmed.
- **Render / dispatch guard:** Describe the confirmed interruption, not a speculative reschedule. Keep a valid earlier submission separate from later review arrangements.
- **Disclosure and failure boundary:** Do not imply pass, fail, misconduct, automatic extension or a fixed response time.
- **Synthetic probe — unexecuted:** Review stops after an eligible submission: notice does not mark failure or extend general learning access.
- **Remaining gate:** Interruption policy, accessible continuation, capacity and retention.

## N34-09 — CM-AS05: Result and certificate are separate

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-09 — CM-AS05: Result and certificate are separate|H03-09]].

- **Proposed recipient:** Learner authorised to see the actual human decision.
- **Illustrative copy — unapproved:** “Your assessment result is [result_label]. Certificate status: [credential_status_label].”
- **Required source facts:** Committed independently authorised human decision and separately verified credential state; current disclosure scope.
- **Render / dispatch guard:** Render each label from its own owner; if credential status is unknown, use an authorised unknown label rather than implying issuance.
- **Disclosure and failure boundary:** Do not include project, private review transcript or assessor notes. Feedback and challenge route require independently approved content/availability.
- **Synthetic probe — unexecuted:** Human decision is recorded but certificate remains pending: no issued-certificate claim appears.
- **Remaining gate:** Outcome vocabulary, feedback, challenge, credential disclosure and correction.

## N34-10 — CM-F01: FQP nomination status

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-10 — CM-F01: FQP nomination status|H03-10]].

- **Proposed recipient:** Candidate; authorised nominator gets a separately scoped version only.
- **Illustrative copy — unapproved:** “Your FQP nomination is [nomination_status]. Nomination does not itself confirm admission or qualification.”
- **Required source facts:** Current nomination status for candidate and current recipient relationship.
- **Render / dispatch guard:** Recheck candidate and nominator authority independently at dispatch; suppress restricted nominator version when relationship has ended.
- **Disclosure and failure boundary:** Do not include application contents or assume the employer can view personal eligibility; no admission or qualification claim without its own decision.
- **Synthetic probe — unexecuted:** Organisation nominator is revoked while notice waits: candidate may receive their status, former nominator receives no restricted details.
- **Remaining gate:** Nominator authority, allowable statuses, retention and message policy.

## N34-11 — CM-F02: Offer and payment preconditions

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-11 — CM-F02: Offer and payment preconditions|H03-11]].

- **Proposed recipient:** The eligible FQP candidate, for their own confirmed current offer.
- **Illustrative copy — unapproved:** “An offer is available for your FQP pathway. Review the approved terms before deciding whether to pay.”
- **Required source facts:** Actually approved applicable offer/version and verified pathway eligibility; any permitted term is sourced from the offer owner.
- **Render / dispatch guard:** Render offer wording only when that exact offer applies to this candidate and remains current; otherwise do not invent an offer or price.
- **Disclosure and failure boundary:** Do not send employer personal pricing merely on nomination; no discount, deadline or payment obligation is implied without approved terms.
- **Synthetic probe — unexecuted:** Experience is claimed but verification is pending: no discount or approved offer is asserted.
- **Remaining gate:** Actual FQP offer, price, eligibility, legal terms and channel.

## N34-12 — CM-F05: Qualification versus assignment

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-12 — CM-F05: Qualification versus assignment|H03-12]].

- **Proposed recipient:** Qualified candidate, for their own confirmed qualification.
- **Illustrative copy — unapproved:** “Your FQP qualification has been recorded. Any operational assignment is a separate decision.”
- **Required source facts:** Attributable human qualification decision; independent assignment only if one exists and is authorised.
- **Render / dispatch guard:** Confirm qualification only from its owning human decision; describe assignment/supervision only from the separately current authorised facts.
- **Disclosure and failure boundary:** Qualification does not grant an operational role, self-assessment or access to real learners.
- **Synthetic probe — unexecuted:** Qualified candidate has no assignment: notice does not imply they may independently assess learners.
- **Remaining gate:** Assignment scope, supervision capacity and qualification disclosure.

## N34-13 — CM-I01: Invitation delivery after issue

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-13 — CM-I01: Invitation delivery after issue|H03-13]].

- **Proposed recipient:** Intended invitation address only.
- **Illustrative copy — unapproved:** “An Academy invitation was issued. Its original expiry is [expiry_display]. Eligibility and validity are checked when you accept.”
- **Required source facts:** Current issue/queue time, original expiry, invitation identity and permitted acceptance route.
- **Render / dispatch guard:** Dispatch only while invitation is current under the selected policy; calculate expiry as 168 elapsed hours from original issue/queue, not delivery.
- **Disclosure and failure boundary:** Late delivery cannot revive an expired invitation. Acceptance and account eligibility are separately checked; token material requires a protected route and must not enter broad logs.
- **Synthetic probe — unexecuted:** Provider delivers after original expiry: acceptance is refused and no new expiry is asserted.
- **Remaining gate:** Trusted time/precision, acceptance commit boundary, token, delivery and reissue policy.

## N34-14 — CM-I02: Cancellation and acceptance race

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-14 — CM-I02: Cancellation and acceptance race|H03-14]].

- **Proposed recipient:** Each independently authorised affected recipient, using their own permitted variant.
- **Illustrative copy — unapproved:** “The current invitation status is [invitation_status].”
- **Required source facts:** Authoritative winning transition/version and any separately permitted claim or seat status.
- **Render / dispatch guard:** Read the committed winner before rendering; if the source is unresolved, use an authorised unknown status and avoid presenting the request as cancellation.
- **Disclosure and failure boundary:** Do not disclose another person’s account or promise a seat release before its owning fact is confirmed.
- **Synthetic probe — unexecuted:** Acceptance commits before a competing cancellation: one current accepted state, not contradictory accepted/cancelled notices.
- **Remaining gate:** Transition concurrency, history, release timing and recipient fields.

## N34-15 — CM-I04: Suspension and removal notices

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-15 — CM-I04: Suspension and removal notices|H03-15]].

- **Proposed recipient:** Learner or organisation actor only within independently authorised programme scope.
- **Illustrative copy — unapproved:** “Your programme status is [programme_status]. Any credit determination is separate.”
- **Required source facts:** Current suspension or formal-removal decision and authorised programme identity; credit state from its separate owner.
- **Render / dispatch guard:** Use suspension or formal removal only when that specific state is established; recheck reversal before asserting present status.
- **Disclosure and failure boundary:** Suspension alone is not removal, clock pause or credit. Do not invent a credit amount or disclose unrelated programme data.
- **Synthetic probe — unexecuted:** Suspension is reversed before a queued current-status notice: suppress or update the stale assertion.
- **Remaining gate:** Authority, reversal semantics, reason visibility and recipient rules.

## N34-16 — CM-I05: Credit determination notice

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-16 — CM-I05: Credit determination notice|H03-16]].

- **Proposed recipient:** Authorised organisation actor for the exact programme and determined credit.
- **Illustrative copy — unapproved:** “The credit determination for this programme is [credit_status].”
- **Required source facts:** Attributable formal-removal and credit decision, programme, original FQP pathway if applicable, fraction state and confirmed expiry only if known.
- **Render / dispatch guard:** Render full/half/none only from actual determination; D-604 qualifying paid sponsored pre-start cases use full same-programme credit for one year and FQP original pathway.
- **Disclosure and failure boundary:** Do not invent a D-604 exact leap-day expiry, cash refund, price or reservation; D-605 requires validity strictly before each expiry at actual redemption commit.
- **Synthetic probe — unexecuted:** Qualifying pre-start removal has no approved precise D-604 calendar result: notice must not fabricate an exact deadline or programme start.
- **Remaining gate:** D-604 calculation, valuation, approved offer terms, recipient permissions and copy.

## N34-17 — CM-L03: Programme-term expiry

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-17 — CM-L03: Programme-term expiry|H03-17]].

- **Proposed recipient:** Learner or independently authorised actor for the exact programme.
- **Illustrative copy — unapproved:** “The current access period for [programme_label] ends at [expiry_display].”
- **Required source facts:** Authoritative programme start/expiry, applicable current extension and permitted programme label.
- **Render / dispatch guard:** Render only after current entitlement, expiry and any authorised extension are confirmed. Apply D-603 Asia/Kolkata programme-year rule; access is valid strictly before expiry.
- **Disclosure and failure boundary:** Do not imply automatic renewal, payment or changed credit expiry. Suppress a superseded expiry after an authorised extension.
- **Synthetic probe — unexecuted:** An extension commits while the old notice waits: it cannot present the superseded expiry as current.
- **Remaining gate:** Reminder timing, display precision, extension visibility and trusted clock.

## N34-18 — CM-L04: Saved progress and content change

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-18 — CM-L04: Saved progress and content change|H03-18]].

- **Proposed recipient:** Learner for their own confirmed progress or separately authorised publication information.
- **Illustrative copy — unapproved:** “Your progress update was saved.”
- **Required source facts:** Committed Learning progress occurrence; separate Curriculum publication state if a content-change notice is actually sent.
- **Render / dispatch guard:** Say saved only when the owning commit is confirmed; present a content change only after approved publication and applicable permission.
- **Disclosure and failure boundary:** A draft edit or lost acknowledgement is not proof of publication or completion; omit another learner’s progress.
- **Synthetic probe — unexecuted:** Save response is lost after possible commit: pending/unknown until reconciliation, not a false saved confirmation.
- **Remaining gate:** Progress identity, content version migration, notice timing and accessibility.

## N34-19 — CM-O03: Organisation verification delay

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-19 — CM-O03: Organisation verification delay|H03-19]].

- **Proposed recipient:** Current authorised registrant or organisation representative.
- **Illustrative copy — unapproved:** “Your organisation verification is still under review.”
- **Required source facts:** Current organisation case state, recipient relationship and confirmed receipt of required information where relevant.
- **Render / dispatch guard:** Say under review only when source confirms it. The 24 working-hour direction does not become an exact promised deadline without approved calendar and capacity.
- **Disclosure and failure boundary:** Elapsed time does not establish verification; omit evidence documents, personal identifiers and an unsupported response promise.
- **Synthetic probe — unexecuted:** Working calendar is unavailable: present confirmed pending status without a calculated deadline.
- **Remaining gate:** Working calendar, staffing, escalation, privacy and communication obligations.

## N34-20 — CM-P02: Verified payment with pending activation

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-20 — CM-P02: Verified payment with pending activation|H03-20]].

- **Proposed recipient:** Authorised buyer for the exact purchase.
- **Illustrative copy — unapproved:** “Your payment is confirmed. Access activation is still pending.”
- **Required source facts:** Provider-verified payment fact and separately current entitlement activation state for this buyer and purchase.
- **Render / dispatch guard:** Render payment confirmation only after authenticated matching evidence; activation must independently be pending, not simply unknown.
- **Disclosure and failure boundary:** Do not ask for repeat payment solely due to delayed access; no raw provider data, automatic qualification or completion claim.
- **Synthetic probe — unexecuted:** Payment is verified but activation is delayed: message contains no instruction to pay again.
- **Remaining gate:** Provider evidence, activation correlation, owner and approved investigation route.

## N34-21 — CM-P03: Unknown remote payment outcome

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-21 — CM-P03: Unknown remote payment outcome|H03-21]].

- **Proposed recipient:** Authorised buyer for the relevant payment attempt.
- **Illustrative copy — unapproved:** “We cannot yet confirm the outcome of this payment attempt. Please check its status before making another payment.”
- **Required source facts:** Attempt identity and current authorised unknown/reconciliation state; optional safe case reference if permitted.
- **Render / dispatch guard:** Recheck current provider/authorised review state before sending; use the unknown wording only while outcome is unresolved.
- **Disclosure and failure boundary:** Do not claim paid or failed from a timeout; do not send payment credentials, other buyer details or an unsafe automatic retry instruction.
- **Synthetic probe — unexecuted:** Provider times out after a possible charge: no false failure or automatic second-charge message.
- **Remaining gate:** Provider status semantics, idempotency, human reconciliation, support and safe copy.

## N34-22 — CM-P05: Dispute or refund request

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-22 — CM-P05: Dispute or refund request|H03-22]].

- **Proposed recipient:** Authorised requester for their own confirmed case.
- **Illustrative copy — unapproved:** “Your request has been received. Its outcome is not yet determined.”
- **Required source facts:** Actually committed request/case receipt and current human review state.
- **Render / dispatch guard:** Confirm receipt only after the case owner verifies it; a later outcome requires separate authorised review and actual payment evidence.
- **Disclosure and failure boundary:** No refund amount, right, deadline or completed payment is invented; unknown capture or refund effect must be reconciled.
- **Synthetic probe — unexecuted:** Refund request is received but not reviewed: acknowledge receipt without promising payment or a decision date.
- **Remaining gate:** Applicable rights, legal notice, staffing, refund operation and provider.

## N34-23 — CM-X01: Each persona denial reaches oversight

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-23 — CM-X01: Each persona denial reaches oversight|H03-23]].

- **Proposed recipient:** Requester receives safe inability/status; Founder receives separately protected individual review information through Nex.
- **Illustrative copy — unapproved:** “The requested action could not be completed. Review is pending.”
- **Required source facts:** For requester wording, a confirmed actual persona denial and permitted safe state; for oversight, individual denial identity and minimal approved evidence.
- **Render / dispatch guard:** Render this pending variant only while an actual denial review is pending. Retain each denial’s Nex-to-Founder review obligation even if related retries group; missing context or technical unavailability is not labelled an actual denial.
- **Disclosure and failure boundary:** Do not expose internal policy rationale or full conversations by default; no approval, execution or decision is implied by notification alone.
- **Synthetic probe — unexecuted:** Three related actual denials and one unrelated denial retain four review obligations; failed routing keeps review pending.
- **Remaining gate:** Grouping, Founder/Nex availability, message scope, durability and retention.

## N34-24 — CM-S03: AI support limit and human route

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-24 — CM-S03: AI support limit and human route|H03-24]].

- **Proposed recipient:** Requester for their own confirmed configured support usage.
- **Illustrative copy — unapproved:** “The current AI support allowance has been reached. [available_human_route]”
- **Required source facts:** Confirmed applicable configured limit/count and a human request route only if it is genuinely available and authorised.
- **Render / dispatch guard:** Do not render exhaustion until the applicable rule and count are verified. Omit the route placeholder entirely if its approved availability condition is not met.
- **Disclosure and failure boundary:** No invented reset time, price, quota, immediate human response or implied access to private conversations.
- **Synthetic probe — unexecuted:** Usage rule is not configured: no exhaustion message or fee is generated.
- **Remaining gate:** Limit/count/reset, human availability, route, staffing and channel.

## N34-25 — CM-T04: Suspected teaching error report

**Trace:** [[academy-communications-event-handoff-contracts-batch-v0.1#H03-25 — CM-T04: Suspected teaching error report|H03-25]].

- **Proposed recipient:** Learner who owns the confirmed report, under current access policy.
- **Illustrative copy — unapproved:** “Your report has been received. Its current review status is [report_status].”
- **Required source facts:** Committed report identity and allowed current status; Curriculum publication decision is separate.
- **Render / dispatch guard:** Render receipt and status only from owning facts; say corrected only if an authorised correction was actually published and the recipient may see it.
- **Disclosure and failure boundary:** An AI report or accepted case is not a curriculum correction; do not disclose other learners’ reports or unpublished changes.
- **Synthetic probe — unexecuted:** Report is received with no approved publication: message cannot claim the lesson was corrected.
- **Remaining gate:** Human review owner, publication lifecycle, retention and notice policy.

## Scope and approval boundary

These 25 examples refine selected existing events, not the entire 49-event catalogue or a finished communication programme. They do not settle policy, translation, accessibility, lawful basis, channel, provider, operational staffing, recipient eligibility or customer-facing wording. D-603/604/605, the 168-hour invitation rule, independent human assessment and individual persona denial review retain their scopes. Expiry-at-commit proof and D-604 exact calendar calculation remain open. All 34 provisional Tech PMO items remain in progress; completed Tech PMO and explicit Founder approval precede development in a separate chat. Frontend/onboarding and release remain separate decisions.
