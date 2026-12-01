---
title: "Academy Calculation Specification — Calendar-year anniversary"
version: "0.1"
status: draft
---

# Calendar-year anniversary

> **Current decision update:** D-603 decides programme calendar and exact access cutoff; historical open wording below is superseded for that scope. [[academy-programme-calendar-boundary-decision-v1.0|Current decision]].

**Working calculation/operation specification.** Controlled sources: [[academy-founder-clock-credit-and-exception-decisions-v1.0]]. Later controlled amendments prevail. Examples are synthetic and unexecuted; this document does not settle marked open decisions, select technology, authorise implementation or define frontend interactions.

## Rule and algorithm boundary
A programme year ends at the same calendar date and time in the following year. A 29 February start maps to 28 February in a non-leap following year. This is a calendar-anniversary rule, not an instruction to add 365 elapsed days or a fixed number of seconds. The authoritative timezone/calendar representation and programme-expiry inclusivity have not been decided; do not treat the invitation's strict boundary as automatically applicable to programme expiry.

## Proposed calculation contract
Input: programme start evidence and the later-approved authoritative calendar/timezone representation. Validate that evidence is trustworthy and corresponds to the correct programme/start event. Increment the calendar year by one, preserving date/time except for the approved 29-February substitution, then resolve to an instant under an approved timezone/DST policy. Output the expiry with start evidence, calculation rule/version and any ambiguity requiring review. If timezone or DST handling cannot be determined, do not silently choose a zone or assert a definitive expiry. Access extension is a separately authorised fact, not replacement of the original expiry for credit.

## Synthetic specification — unexecuted
With UTC as an explicitly assumed fixture, `2028-02-29 10:15 UTC` maps to `2029-02-28 10:15 UTC`; `2027-03-01 10:15 UTC` maps to `2028-03-01 10:15 UTC`. The second span includes leap day, showing why fixed 365 days is wrong. Verify separately any DST ambiguity, exact access cutoff and timestamp correction after those policies are decided. No calendar implementation or test has been approved.

## Current D-603 calculation specification

For programme-year starts, convert the trusted start instant to `Asia/Kolkata`, advance the calendar year preserving local date and time, substituting 28 February for a 29 February start when necessary, and resolve the result to its corresponding instant. The original programme interval is before the resulting expiry; exactly at expiry it has ended. An independently authorised extension is a separate fact, not automatic replacement of original expiry for credit. The method is a candidate design for the controlled business rule; precise storage and trusted-clock mechanics are open.

**Unexecuted fixtures:** `2027-03-01 10:00 IST` → `2028-03-01 10:00 IST` (`04:30 UTC`); `2028-02-29 10:15 IST` → `2029-02-28 10:15 IST` (`04:45 UTC`). A request strictly before its expiry is within the period if independently entitled; a request at the expiry is not. The separate 168-hour invitation rule is unchanged.
