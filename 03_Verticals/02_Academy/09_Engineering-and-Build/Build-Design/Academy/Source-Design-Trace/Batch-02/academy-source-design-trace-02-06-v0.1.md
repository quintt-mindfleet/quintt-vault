---
title: "Academy Source-to-Design Trace T02-06 — Per-request seat quotation threshold"
version: "0.1"
status: draft
---

# T02-06 — Per-request seat quotation threshold

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §5 item 1]]. **Existing design evidence:** [[academy-commercial-lifecycle-detailed-design-v0.1|Commercial lifecycle]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`EvaluateSeatRequest` records a verified organisation, current single request quantity and relevant programme selection. Requests up to 25 use standard-rate direction; more than 25 goes to custom-quote flow.

## Permission and data boundary
Organisation purchase authority, verification, approved offer and payment are checked independently. Earlier requests do not accumulate into the quantity threshold. Prices and actual commercial terms are not selected.

## Failure and recovery design
Invalid count, unverified organisation or absent quote/terms stays pending; quote is not paid access or a guaranteed discount. Duplicate requests must be separately identified from retry.

## Verification example — unexecuted
A verified organisation makes two distinct 20-seat requests: each is assessed on 20, not combined into a 40-seat quote threshold. A 26-seat request enters quote review.

## Remaining dependencies
Approved prices, quote validity, taxes, payment provider, exact workflow and finance capacity remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
