---
title: "Academy Logical Record and Operation Contract — Programme entitlement and clock facts"
version: "0.1"
status: draft
---

# Programme entitlement and clock facts

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Items:** BD-M06, BD-F01. Source: [[academy-logical-record-programme-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Programme entitlement | learner account, programme/version, sponsorship scope when relevant, permitted state and source references | Entitlements; current access is not established merely by a payment notice. |
| Start evidence | entitlement, start event type, trustworthy event time and source evidence | Entitlements records the applicable approved start once. |
| Expiry | entitlement, start and one-year anniversary derived according to approved rule | Same date/time next year; 29 February maps to 28 February where needed. |
| Eligibility fact | target programme/pathway, prerequisite source/version, result and evaluation time | Owning source supplies facts; entitlement owner makes the scoped access decision. |
| Exception | scope, authorised human approver, decision/effective period and trace | Case-by-case extension requires Founder or Platform Super Admin; no general automatic extension. |

## Operations and recovery

**Start contract.** Direct AG, including bundle AG, uses actual evidenced purchase time; sponsored prepaid AG uses invitation acceptance. Bundle FDE uses deliberate eligible initiation after verified full AG completion including formal requirements; preview does not start it and pending certificate issuance alone does not prevent eligibility. Paid direct or sponsored AG/FDE FQP starts upon deliberate initiation after eligibility; preserve the pathway. Complimentary FQP timing and exact initiation evidence are unresolved.

**Access contract.** A clock fact and current access are distinct: evaluate current account, relationship, programme entitlement, suspension and other conditions at use. A retry must not restart an entitlement or substitute a new timestamp. If independent evidence conflicts, preserve both and route for authorised reconciliation; do not invent an effective time. Precise timezone/precision and correction semantics remain open. Unexecuted: late payment proof, sponsored replay, FDE preview, certificate pending, FQP ineligible initiation and February 29.
