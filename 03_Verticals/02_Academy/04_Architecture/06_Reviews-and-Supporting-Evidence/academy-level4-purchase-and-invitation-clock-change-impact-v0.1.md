---
title: "Academy — Purchase and invitation clock change impact"
version: "0.1"
status: draft
---

# Controlled change impact: purchase and invitation clocks

> **Historical impact analysis:** the three application questions below were answered by the Founder and recorded in [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 approved clock amendment]]. For company-sponsored AG + FDE, AG starts at invitation acceptance and FDE when the learner starts FDE. Academy issue/queue is the invitation clock trigger; this does not prove email delivery. Earlier alternatives and unresolved statements below reflect the state before those answers.

## Founder direction and conflict

The Founder explicitly directed (D-540): **“paid programme starts from the date and time of purchase”** and **“from the time the invitation sent”** for the invitation period. This is a change of direction, not an approval of the earlier proposed learner-initiated-start option. The previously approved D-022 states one year per programme starts when that learner starts enrolment, and the sponsored learner first accepts an invitation. The Founder’s new purchase-time direction conflicts with the earlier start trigger. Preserve D-022 as history; prepare controlled successors and update affected current navigation after the necessary application questions below are answered. Do not silently keep the old trigger or prematurely treat prior locked text as amended.

The invitation duration remains **seven days** under D-009. The new direction anchors it to sending; exact operational definition of sending and boundary/race handling need confirmation. A message being queued is not necessarily sent, provider acceptance is not necessarily delivered and delivery may be unobservable. D-540 does not itself decide which record constitutes the send or a timezone/edge rule.

**Scope boundaries:** This direction changes clock/start, not the separate verified payment/activation checks, invitation acceptance, separate direct and sponsored accounts, FDE learner prerequisite, privacy, communication, human assessment, legal or release gates. Purchase-time validity is not proof a browser payment succeeded and does not by itself grant access. The precise application of these safeguards to the changed clock must be reconciled; do not infer new role grants, price, refund, automatic renewal or implementation authority. No live payment/message/test has taken place.

## Application questions needing Founder confirmation

1. **Organisation purchases seats before assigning learners.** If a company buys 100 seats on 1 January but invites someone on 1 April, does that learner's one-year programme period start on **1 January** (organisation purchase time), or at a later learner-specific purchase/assignment event? The latter is a different trigger and must not be assumed. Consider unassigned seats, replacements, credits and purchase before an account exists.
2. **AG + FDE bundle.** When a learner buys the combined bundle, does the one-year period for **both AG and FDE** begin at that same purchase date/time, even if FDE study is gated until full AG completion? Or is one programme clock intended to start later? The latter would qualify the purchase-time direction. FDE preview and full AG completion conditions remain separate.
3. **Invitation sent time.** For the seven-day clock, should “sent” mean when Academy **hands the invitation to the email provider and the provider accepts it**, rather than when a message is merely queued or opened/delivered? If the provider cannot confirm acceptance, what status and recovery apply? This is a suggested precise interpretation, not a selected policy.

Additional technical/operational design remains: what evidence identifies the purchase instant for delayed or manual payment confirmation, event authenticity and exact timestamp/zone, payment failure/refund/dispute, calendar-anniversary and boundary precision, duplicate/retry effects, sent-at certainty and recipient notice. Propose these in a later controlled design with financial/legal and operational review; do not treat an unverified client success as proof.

## Affected current sources and downstream work

| Source | Previously locked/current wording or dependency | Required controlled reconciliation after scope clarification |
|---|---|---|
| [[academy-authorization-architecture-v1.2|Authorization v1.2]] §5.3 | Invitation expires seven days after issue; suspension does not automatically pause the one-year period. This architecture does not itself specify the old one-year start trigger in §5. | Apply D-541 without disturbing role/seat/prerequisite rules; an Authorization §5 start-trigger amendment is not required solely to remove wording that is not present there. |
| [[academy-organisation-programme-entitlement-detailed-specification-v1.8|Organisation v1.8]] OE-05, OE-10, lifecycle and OE-T05/T10 | Issue/expiry and learner-start, including purchase/preview/acceptance not start and separate programme start cases. | Controlled successor for new agreed rule, preserving seat, acceptance, payment, preview, FDE eligibility, suspension and certificate requirements; update candidate checks. |
| [[academy-data-design-entitlement-payment-v1.1|Entitlement data v1.1]] | `invitation.issued_at/expires_at` and `programme_entitlement.start_at/expires_at`; purchase not start. | Controlled successor proposes how verified purchase/sent instants and account/seat/programme scope link, including unknown/delayed events, without assuming a selected physical schema. |
| [[academy-contract-design-organisation-payment-v1.1|Organisation/payment contracts v1.1]] | `invitation.issue` calculates expiry; `programme.start` sets one-year term at learner action. | Controlled successor separates purchase-linked validity from activation/access and defines proposed send-confirmation contract and uncertain outcomes. Do not change transport or client trust by assumption. |
| [[academy-payment-entitlement-reconciliation-lifecycle-v1.0|Payment/entitlement lifecycle v1.0]] and [[academy-organisation-seat-invitation-lifecycle-v1.0|seat/invitation lifecycle v1.0]] | Source-linked lifecycle and examples use old learner-start/issue assumptions. | Controlled successors and checks after Founder answers; preserve truthful payment uncertainty, review and safe reservation release. |
| [[academy-learning-content-eligibility-lifecycle-v1.0|Learning/content lifecycle]] and [[academy-contract-design-learning-assessment-v1.1|learning/assessment contracts]] | Preview, FDE eligibility, access and progress are linked to programme/entitlement and validity. | Check whether any source actually requires a timing change; retain verified-email preview, FDE prerequisites, same-account/version progress and protected content. Do not amend unrelated rules unnecessarily. |
| [[academy-payments-communications-detailed-specification-v1.2|Payments/communications v1.2]] and [[academy-communications-specification-batch-v0.1|communications drafts]] | Payment, invitation and expiry communications refer to known facts; drafts not approved. | Specify the new terms and timing truthfully, no provider success/delivery assumption. Exact notices, terms, legal basis, provider and capacity remain independently open. |
| Level 4 working extractions, links and scenarios | Several approved working documents explicitly say purchase is not start or propose learner-initiated start. | They are **historical as to the old start trigger** after D-540; issue controlled successors or a clearly linked current reconciliation, not silent edits to locked history. Update scenario expectations only after the affected scope is clear. |

## Source-backed invariants to preserve

- One-year period remains per programme unless Founder explicitly changes it; FDE later learner study requires verified full Quintuple AG completion and applicable access; certificate can be pending. No general external credential substitutes.
- Trusted payment evidence and action-specific activation checks remain independent of clock start. A delayed activation must not lead to a second payment merely because access is delayed.
- One invitation reserves one learner seat and may carry selected AG/FDE entitlements; seven-day expiry and release before acceptance, fresh resend and privacy-safe address handling remain. Acceptance and account verification remain separate from clock.
- Formal removal credit, suspension, earned-certificate retention, approved programme content, privacy and independently authorised human decisions remain unchanged unless a later controlled decision explicitly changes them.

## Candidate scenarios — not executed

1. A direct AG buyer purchases at a verified purchase instant and opens a lesson later: proposed clock starts at purchase, not later lesson access; no access merely from an unverified client assertion.
2. An organisation buys seats but does not invite/assign until later: **do not determine clock or implement until question 1 is answered**.
3. A learner purchases an AG + FDE bundle and completes AG later: **do not determine each programme clock until question 2 is answered**; enforce FDE study prerequisite independently.
4. Invitation queued, provider accepts later, message delivery is delayed or unknown: **do not select the sent event until question 3 is answered**. Never claim delivery from a queued/provider-accepted state.
5. A verified payment event arrives late or is replayed, and an invitation is resent after expiry: preserve original attributable events, avoid duplicate financial/seat effects, use a fresh invitation and review exact clock rules once decided.

This is a controlled change-impact pack, not a source amendment, approval of its proposed interpretations, executable policy, test result or release authorisation. Decisions and controlled successors remain to be completed.
