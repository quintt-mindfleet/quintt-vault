---
title: "Academy PostgreSQL Physical Design Proposal — Programme starts and credits"
version: "0.1"
status: draft
---

# Programme starts and credits

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-record-contract-credit-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `entitlement` | account, organisation if applicable, programme/version, pathway if applicable, lifecycle state | Account and programme scope stay distinct; access depends on current conditions. |
| `entitlement_start` | entitlement, source type/ref, actual start instant, anniversary expiry | One attributable original anchor per entitlement unless a controlled correction is recorded. |
| `removal_determination` | removal ID, progress numerator/denominator, weight version, outcome | Exact bands: ≤20% full; >20% through 50% half; >50% none. |
| `credit_fraction` | origin, programme, FQP pathway if applicable, original expiry, available/consumed state | Each originating expiry survives combination; no invented pre-start expiry. |
| `credit_consumption` / `credit_part` | request, target scope, contributor fraction(s), result | Protect all contributing fractions from concurrent duplicate consumption. |

## Transactions and enforcement

**Start:** Direct AG and bundle AG use evidenced purchase time; sponsored prepaid AG uses invitation acceptance. Bundle FDE starts on deliberate eligible initiation after verified full AG completion including formal requirements. Paid FQP starts on deliberate initiation after eligibility, direct or sponsored, preserving role pathway. Same-date/time next year with 29 February → 28 February. Store an authoritative instant and evidence, but choose timezone/precision only after reconciling the controlled rule.

**Credit:** bind each determination to an exact progress basis and authorisation. Conditional updates or equivalent transactional protection must claim all participating fractions together; two same-programme halves combine only while both valid, and a later unused half survives earlier expiry. FQP additionally matches original programme and faculty/assessor/combined pathway. The treatment of removal before original programme start, value and expiry/consumption race remains unresolved, so no complete redemption DDL is proposed. Unexecuted: exact thresholds, leap anniversary, duplicate redemption, expired first half and pathway mismatch.
