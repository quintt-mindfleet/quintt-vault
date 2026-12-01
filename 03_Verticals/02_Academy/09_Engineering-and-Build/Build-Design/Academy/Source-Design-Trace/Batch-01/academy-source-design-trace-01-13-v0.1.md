---
title: "Academy Source-to-Design Trace T01-13 — Programme-year expiry in India calendar"
version: "0.1"
status: draft
---

# T01-13 — Programme-year expiry in India calendar

**Controlled source:** [[academy-programme-calendar-boundary-decision-v1.0|D-603 programme calendar and cutoff]]. **Existing design evidence:** [[academy-calculation-annual-v0.1|Annual calculation specification]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
Convert the verified programme start to Asia/Kolkata, advance one calendar year preserving local date/time, with 29 February mapping to 28 February in a non-leap next year; resolve the expiry instant.

## Permission and data boundary
Only the applicable programme clock governs that access; access is valid before, not at, the expiry instant subject to other restrictions and authorised extension.

## Failure and recovery design
Invalid/untrusted start or conflicting evidence stays pending; do not calculate a year as a fixed 365 days or reset a clock on replay.

## Verification example — unexecuted
29 February 2028 10:15 IST yields 28 February 2029 10:15 IST; access at that instant is expired unless independently extended.

## Remaining dependencies
Technical clock precision, correction authority and secure evidence mechanisms remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
