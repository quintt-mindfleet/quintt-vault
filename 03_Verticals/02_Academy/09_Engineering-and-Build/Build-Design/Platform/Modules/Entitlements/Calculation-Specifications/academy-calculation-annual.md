---
title: "Academy Calculation Specification — Calendar-year anniversary"
version: "0.1"
status: draft
---

# Calendar-year anniversary

> **Current decision update:** D-603 decides programme calendar and exact access cutoff; historical open wording below is superseded for that scope. [[academy-programme-calendar-boundary-decision-v1.0|Current decision]].

**Working calculation/operation specification.** Controlled sources: [[academy-founder-clock-credit-and-exception-decisions-v1.0]]. Later controlled amendments prevail. Examples are synthetic and unexecuted; this document does not settle marked open decisions, select technology, authorise implementation or define frontend interactions.

## Rule and algorithm boundary
A programme year ends at the same calendar date and time in the following year in `Asia/Kolkata`, with 29 February mapped to 28 February in a non-leap following year. Access is valid strictly before the expiry instant, subject to independent permissions and separately authorised extensions. This is a calendar-anniversary rule, not a fixed 365 days; the invitation remains a separate 168-elapsed-hour rule. See [[academy-programme-calendar-boundary-decision-v1.0|D-603]].

## Proposed calculation contract
Input: trusted programme-start evidence for the correct programme and start event. Convert the start to the approved India business calendar, increment the year while preserving local date/time except for the approved 29-February substitution, then resolve the result to an instant. Output the expiry with start evidence and rule version; untrustworthy or conflicting evidence requires review. Access extension is a separately authorised fact, not replacement of the original expiry for credit. Timestamp precision, source-clock trust and display remain open.

## Synthetic specification — unexecuted
See the India-time fixtures below, including the leap day and the exact access cutoff. The span may contain a leap day, showing why fixed 365 days is wrong. Source timestamp correction and precision remain open. No calendar implementation or test has been approved.

## Current D-603 calculation specification

For programme-year starts, convert the trusted start instant to `Asia/Kolkata`, advance the calendar year preserving local date and time, substituting 28 February for a 29 February start when necessary, and resolve the result to its corresponding instant. The original programme interval is before the resulting expiry; exactly at expiry it has ended. An independently authorised extension is a separate fact, not automatic replacement of original expiry for credit. The method is a candidate design for the controlled business rule; precise storage and trusted-clock mechanics are open.

**Unexecuted fixtures:** `2027-03-01 10:00 IST` → `2028-03-01 10:00 IST` (`04:30 UTC`); `2028-02-29 10:15 IST` → `2029-02-28 10:15 IST` (`04:45 UTC`). A request strictly before its expiry is within the period if independently entitled; a request at the expiry is not. The separate 168-hour invitation rule is unchanged.
