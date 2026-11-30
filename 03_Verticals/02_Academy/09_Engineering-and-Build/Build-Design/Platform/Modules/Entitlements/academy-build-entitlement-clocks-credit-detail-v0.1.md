---
title: "Academy Detailed Build Design — 3. Programme entitlement, clocks and credit operations"
version: "0.1"
status: draft
---

# 3. Programme entitlement, clocks and credit operations

> **Working detailed design, not implementation authority.** Source requirements and controlled decisions take precedence. Candidate records, operations and checks are not final physical schema, approved technical protocols or executed tests; genuine open choices remain open.

**Source inputs:** [[academy-organisation-programme-entitlement-detailed-specification-v2.5]], [[academy-founder-clock-credit-and-exception-decisions-v1.0]], [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]], [[academy-four-programme-credit-weight-proposals-v1.2]].

### Data and ownership
Entitlements owns scoped programme allocation, access validity and credit events; Learning supplies approved completion evidence, Payments supplies verified payment evidence, and Organisations supplies approved membership/seat. Candidate data: programme/version, pathway if FQP, account and organisation where applicable, trusted start/expiry evidence, entitlement state, removal snapshot with progress numerator/denominator and weight version, each credit fraction and its original expiry. A payment or persona message never alone establishes access.

### Clock and operation table
| Event / operation | Preconditions and result |
|---|---|
| Direct AG purchase | Valid start anchor is actual purchase time supported by trustworthy evidence; pending/review while unverified. Direct bundle AG uses this same rule. |
| Sponsored AG | Begins on that learner's invitation acceptance, not organisation purchase. |
| Direct/sponsored bundle FDE | Deliberate learner start after verified full AG completion including formal requirements; free preview does not start the clock and certificate issuance can be pending. |
| Paid AG/FDE FQP | Eligible candidate deliberately starts that specific FQP, direct or sponsored; retain distinct prerequisite and selection rules. |
| Annual expiry | Same date/time next year; 29 February → 28 February in non-leap year. Access checks are independent of expiry clock. |
| Formal removal | Authorised actor; calculate fraction with approved paid-unit version: ≤20% full, >20% through 50% half, >50% none. Issue eligible standard credit automatically; suspension alone issues none. |
| Credit use | Programme-specific, unexpired credit only; halves combine only while both valid and preserve individual originating expiries. FQP additionally requires original FQP and role pathway. |
| Exceptional extension | Founder or Platform Super Admin approval on a case-by-case access extension; not a prerequisite for normal removal credit. |

### Atomicity and unknowns
Snapshot weight version and completion evidence before a traceable determination; protect credit use and expiry against concurrent double consumption. The design must not invent how to assign original programme expiry when removal occurs before the relevant programme has started, or resolve expiry/consumption race, value or actual FQP offer by assumption. Test exact fraction thresholds, late payment proof, 29 February, separate account, expired earlier half, FQP pathway mismatch, concurrent credit use and unauthorised extension. Unexecuted.

## Delivery handoff

Complete operation-to-record, policy, error, test and authorised human trace in the Tech PMO; resolve open choices before the affected approved build step. Apply change control to an approved decision or sequence. No code, environment, test, production data or release is authorised here.
