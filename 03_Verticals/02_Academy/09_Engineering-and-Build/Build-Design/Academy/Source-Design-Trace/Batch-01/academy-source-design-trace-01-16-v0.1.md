---
title: "Academy Source-to-Design Trace T01-16 — Redemption at credit expiry"
version: "0.1"
status: draft
---

# T01-16 — Redemption at credit expiry

**Controlled source:** [[academy-credit-redemption-boundary-decision-v1.0|D-605 credit validity at redemption]]; [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0|D-552 half-credit combination]]. **Existing design evidence:** [[academy-calculation-halves-v0.1|Half-credit calculation]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`RedeemCredit` checks exact programme and pathway, unused status and each credit’s own expiry at the actual committed redemption instant; claim all contributing fractions in one protected transaction or none.

## Permission and data boundary
Authorised organisation scope is required. Both halves must be valid strictly before their own expiries at commit; original FQP pathway matching remains mandatory.

## Failure and recovery design
If an earlier half expires unused during a pending request, it cannot be consumed at/after expiry; the later unused half survives. A request or unapproved hold is not redemption.

## Verification example — unexecuted
Half A expires 1 June 10:00 IST; a commit at 10:00 fails to consume A, and valid unused half B remains.

## Remaining dependencies
Reservation/compensation, valuation and transaction mechanism remain open; none may override D-605 by assumption.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
