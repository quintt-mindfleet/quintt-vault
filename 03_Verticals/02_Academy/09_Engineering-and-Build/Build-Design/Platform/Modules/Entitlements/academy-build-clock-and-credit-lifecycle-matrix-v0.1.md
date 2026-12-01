---
title: "Academy Build Design — Clock, invitation and credit lifecycle matrix"
version: "0.1"
status: draft
---

# Clock, invitation and credit lifecycle matrix

> **Current decision update:** D-603–D-605 decide the programme calendar/cutoff, specified pre-start credit exception and credit redemption boundary; historical statements below that these are open are superseded only for those scopes. [[academy-programme-calendar-boundary-decision-v1.0|Calendar]], [[academy-prestart-sponsored-credit-decision-v1.0|pre-start credit]], [[academy-credit-redemption-boundary-decision-v1.0|redemption]].

> Connected working draft following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]]. Approved requirements prevail; unresolved choices, candidate records and unexecuted tests are not implementation, operational or release authority.

## Approved anchors and candidate transition controls

| Lifecycle | Approved anchor / guard | Effect and important non-effect | Test boundary |
|---|---|---|---|
| Invitation | Academy issues/queues invitation; exact expiry = anchor + 168 elapsed hours | Valid strictly before expiry; delivery failure never silently resets. New invitation after expiry needs fresh checks. | At expiry reject; acceptance vs expiry/cancel must not both win. |
| Direct AG | Actual purchase time supported by trustworthy evidence | One year; activation checks independent; unverified time pending/review. | Successful payment delay does not require second payment. |
| Sponsored AG | That learner accepts their invitation | One year from acceptance, not bulk purchase. | Accepted invitation and separate B2B account; prior personal history stays separate. |
| Bundled FDE | Eligible learner deliberately initiates FDE | One year; free preview does not start; full AG completion must be verified, certificate may be pending. | Study action alone is not the chosen start event. |
| Paid FQP | Eligible candidate deliberately starts that FQP | One year; AG/FDE and role pathway remain separate; actual commercial offer not invented. | No start at purchase/acceptance alone. |
| Annual period | Same date/time next year, Feb 29 → Feb 28 if non-leap | Preserve independent programme clocks. | Timezone/display and exact programme expiry boundary still open. |
| Formal removal | Approved paid-weight progress snapshot | ≤20% full, >20% through 50% half, >50% none; automatic eligible standard credit. | Exact fractions, not rounded percentages; suspension alone produces no credit. |
| Unused credit | Removed learner's original same-programme expiry | Each half retains expiry; only combine while both valid; FQP requires same role pathway. | Later half remains if earlier expires unused. |
| Exceptional access extension | Founder or Platform Super Admin case-by-case approval | Access extension only; not a gate on standard credit. | Unauthorised or automatic blanket extensions rejected. |

## Worked boundaries (unexecuted)

- 2/10 =20% full; 3/10 =30% half; 5/10 =50% half; 6/10 =60% none. Use the actual approved programme-unit version in a real calculation, not this illustrative denominator.
- Half A expires first; after it expires unused, half B remains a half until B expires. A and B may not be combined after A expires. A single valid half does not become a full credit.
- FQP pre-start removal may have no established original expiry. Do not invent a start, expiry or resolution; route to the open design/Founder decision before implementation.

Concurrency, valuation, evidence timestamp, timezone/display and credit-at-expiry policy remain open. These examples are candidate checks, not executed tests.
