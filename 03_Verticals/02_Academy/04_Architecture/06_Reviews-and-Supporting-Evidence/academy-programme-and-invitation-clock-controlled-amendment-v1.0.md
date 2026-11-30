---
title: "Academy — Programme and invitation clock controlled amendment"
version: "1.0"
status: locked
---

# Founder-approved programme and invitation clock amendment

## Approval and scope

D-540 records the Founder's direction that paid programme validity starts at purchase and invitation timing from sending. In response to explicit application questions, the Founder selected: a company-sponsored prepaid learner's one-year period begins on invitation acceptance; in an AG + FDE bundle, AG begins at purchase and FDE when the learner starts FDE; for a company-sponsored AG + FDE bundle, AG begins at invitation acceptance and FDE when the learner starts FDE; and the invitation clock begins when Academy **issues** the invitation. These clarifications are recorded as D-541. The latter means the chosen trigger is Academy's issue/queue event, **not a claim that the email provider accepted or delivered it**. No exact deadline edge, timezone or send guarantee is implied.

This amendment supersedes the contrary D-022 **start-trigger wording only** for the scoped AG/FDE learner cases below. D-022 remains historical; all unaffected conditions persist. Approved source successors identify this amendment. It does not itself authorise implementation, database changes, communication sending, tests, deployment or release. Onboarding and frontend presentation remain deferred.

## Approved rule and preserved boundaries

| Case | One-year validity anchor |
|---|---|
| Direct learner AG purchase, including the AG component of an AG + FDE learner bundle | The date and time of the learner's AG purchase. |
| Sponsored learner using an organisation's prepaid seat: AG, including AG in a sponsored AG + FDE bundle | The date and time that learner accepts the invitation, not the earlier organisation bulk seat purchase. |
| FDE component of an AG + FDE learner bundle, direct or sponsored | When that learner starts FDE; a sponsored learner's AG clock starts at invitation acceptance. The FDE start action/time and detailed clock implementation remain to be specified. |
| Invitation — separate seven-day reservation clock | From the time Academy issues/queues the invitation; not provider acceptance, message opening or confirmed delivery. Before-acceptance expiry/cancellation releases reservation; fresh resend requires a new invitation and fresh checks. |

The rules above describe **validity clocks**, not automatic access. Trusted payment confirmation or authorised reconciliation, current action-specific activation authority, email/account/organisation verification, invitation validity, seat and entitlement conditions remain independently applicable. Never treat a browser success assertion as trusted payment. A delayed activation must not trigger a second payment solely because access is delayed. A valid FDE entitlement does not permit FDE learner study beyond the existing free preview until verified full Quintuple AG completion including formal requirements; certificate may be pending. Free preview itself does not start a validity clock. Direct and sponsored accounts and their histories remain separate.

One learner seat may carry AG alone or AG + FDE; programme-specific removal/credit, suspension without automatic clock pause, certificate retention, human assessment, audit/privacy, lawful exceptions and all other unchanged rules remain. This clarification does **not** decide validity for complimentary access, other products or FQP pathways beyond existing approved rules; no new standalone FDE learner purchase is authorised. User-facing terms, notices, operational capacity, legal/financial review and frontend experience remain separate.

## Unresolved design and verification

- Define purchase time evidence and treatment of unconfirmed, delayed or manual verification, disputes and adjustments without client-derived payment proof; keep actual validity anchor and activation decision distinct.
- Define the actual FDE start action, one-year calendar/anniversary calculation, timezone and inclusive/exclusive expiry; no exception, refund, extension or retroactive migration is selected.
- Define a durable issue/queue event, exact seven-day boundary, acceptance-vs-expiry concurrency, failed/unknown delivery and appropriate authorised notice. Issued/queued is not delivered; no provider or delivery guarantee is selected.
- Obtain qualified financial/legal, privacy/security and accessibility review and actual operational capacity; review affected current documents and update controls and candidate tests. Existing communications documents remain drafts.

**Candidate cases — not executed:** direct AG purchase followed by later first lesson; sponsored AG acceptance months after company seat purchase; direct and sponsored bundle where AG clock begins as above but FDE begins on learner's later start; incomplete AG with an FDE entitlement; invitation queued and email delivery fails; duplicate purchase events and invitation acceptance/expiry races. These are requirements/design cases, not tested controls or production events.
