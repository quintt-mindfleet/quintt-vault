---
title: "Academy PostgreSQL Physical Design Proposal — Programme starts and credits"
version: "0.1"
status: draft
---

# Programme starts and credits

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-record-contract-credit-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `entitlement` | account, organisation if applicable, programme/version, pathway if applicable, lifecycle state | Account and programme scope stay distinct; access depends on current conditions. |
| `entitlement_start` | entitlement, source type/ref, actual start instant, anniversary expiry | One attributable original anchor per entitlement unless a controlled correction is recorded. |
| `removal_determination` | removal ID, progress numerator/denominator, weight version, outcome | Exact bands: ≤20% full; >20% through 50% half; >50% none. |
| `credit_fraction` | origin, programme, FQP pathway if applicable, applicable expiry/rule, available/consumed state | Each originating expiry survives combination; D-604 ([[academy-prestart-sponsored-credit-decision-v1.0]]) defines one year after removal for its specified pre-start case, without inventing a start. |
| `credit_consumption` / `credit_part` | request, target scope, contributor fraction(s), result | Protect all contributing fractions from concurrent duplicate consumption. |

## Transactions and enforcement

**Start:** Direct AG, including direct-bundle AG, uses evidenced purchase time; sponsored prepaid AG uses invitation acceptance. Bundle FDE starts on deliberate eligible initiation after verified full AG completion including formal requirements. Paid FQP starts on deliberate initiation after eligibility, direct or sponsored, preserving role pathway. Same-date/time next year with 29 February → 28 February. Under [[academy-programme-calendar-boundary-decision-v1.0|D-603]], calculate programme-year expiry in Asia/Kolkata and require access strictly before expiry; trusted time and precision remain open.

**Credit:** bind each determination to an exact progress basis and authorisation. Conditional updates or equivalent transactional protection must claim all participating fractions together; two same-programme halves combine only while both valid, and a later unused half survives earlier expiry. FQP additionally matches original programme and faculty/assessor/combined pathway. [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] settles only its specified paid sponsored pre-start exception; exact credit-duration calendar and other cases remain open. [[academy-credit-redemption-boundary-decision-v1.0|D-605]] requires each contributor valid strictly before expiry at committed redemption; concurrency mechanism, reservation and valuation remain open, so no complete redemption DDL is proposed. Unexecuted: exact thresholds, leap anniversary, duplicate redemption, expired first half and pathway mismatch.
