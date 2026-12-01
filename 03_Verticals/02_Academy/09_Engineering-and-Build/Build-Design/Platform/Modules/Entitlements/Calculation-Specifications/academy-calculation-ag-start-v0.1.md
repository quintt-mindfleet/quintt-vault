---
title: "Academy Calculation Specification — Direct and sponsored AG starts"
version: "0.1"
status: draft
---

# Direct and sponsored AG starts

**Working calculation/operation specification.** Controlled sources: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0]]; [[academy-founder-clock-credit-and-exception-decisions-v1.0]]. Later controlled amendments prevail. Examples are synthetic and unexecuted; this document does not settle marked open decisions, select technology, authorise implementation or define frontend interactions.

## Accepted anchors
Direct AG, including direct bundle AG, starts at the **actual purchase time supported by trustworthy payment evidence**. Sponsored prepaid AG starts at the individual learner's accepted invitation, not the organisation's purchase. These are separate evidence types and must not be replaced by email send, browser success, account creation or eventual provider callback time.

## Decision procedure
For direct purchase, independently verify payment, associate the evidence with the correct order/account/programme and establish actual purchase time. If payment or time is unverified or conflicting, retain pending/review; do not invent a later start or request another payment solely because activation is delayed. For sponsored prepaid AG, verify the matching eligible acceptance and its trusted time, then create the scoped programme start once. Both paths require independently valid access context; a clock is not itself an authorisation grant. Record source reference, event time, calculation version and attributable corrections. A duplicate fact or retry must not restart the year.

## Synthetic specification — unexecuted
An order's trustworthy purchase evidence states `10:00`; payment confirmation arrives `10:20`: once validated, the anchor is `10:00`, not `10:20`. If only an unsupported browser success exists, outcome remains pending/review. A sponsored organisation purchased seats on day 1 and eligible learner accepts on day 4: that learner's AG start is day 4 acceptance, subject to other controls. Test replay, conflicting evidence and lost activation response. Open: acceptable proof, exact timestamp correction, storage and provider.
