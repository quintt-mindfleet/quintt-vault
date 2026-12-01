---
title: "Academy Source-to-Design Trace T01-11 — Direct and sponsored AG start evidence"
version: "0.1"
status: draft
---

# T01-11 — Direct and sponsored AG start evidence

**Controlled source:** [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549 direct purchase and programme access clauses]]. **Existing design evidence:** [[academy-calculation-ag-start-v0.1|AG start specification]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`StartAG` for direct purchase uses actual purchase time supported by trustworthy payment evidence; sponsored prepaid AG starts on that learner’s valid invitation acceptance. Record separate source, event time, verification and activation status.

## Permission and data boundary
Payments owns verified purchase facts; Organisations owns acceptance; Entitlements applies the relevant start, subject to current authorisation.

## Failure and recovery design
A browser success or later callback alone is not the purchase instant. Conflicting/unverified facts remain pending; do not ask for repeat payment solely due to delayed access or restart on replay.

## Verification example — unexecuted
Actual purchase evidenced at 10:00 and callback received 10:20: if verified, anchor is 10:00; a browser-only claim remains pending.

## Remaining dependencies
Provider, trusted evidence types, correction authority and underlying payment terms remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
