---
title: "Academy Build Design — Entitlement, clocks and credit operations trace"
version: "0.1"
status: draft
---

# Entitlement, clocks and credit operations: operation, record, policy and verification trace

> **Working design — not runnable or complete.** The [[academy-contract-integrity-verification-batch-approval-v1.0|D-560 cohort]] is approved at its stated scope. These new operation traces are proposals; data names are logical, not DDL, and all checks below are unexecuted. Approved requirements and controlled amendments govern.

**Sources:** [[academy-build-entitlement-clocks-credit-detail-v0.1]], [[academy-build-clock-and-credit-lifecycle-matrix-v0.1]], [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]].

| Operation | Trusted inputs / context | Candidate records read/written | Required guard and atomicity | Factual output | Candidate verification |
|---|---|---|---|---|---|
| Establish AG direct anchor | verified actual purchase-time evidence, programme/version, direct account | purchase evidence and programme clock | actual purchase time for direct AG including bundle; pending/review if unknown; eligibility and activation separate | recorded start/expiry or pending evidence | E-01 delayed activation is not another payment |
| Start bundled FDE or paid FQP | deliberate eligible initiation by candidate and relevant programme | identity, eligibility evidence, programme clock | FDE bundle requires verified full AG completion; FQP has distinct eligibility and deliberate start; preview never starts | traceable start and annual expiry; certificate can be pending for FDE gate | E-02 preview leaves clock unchanged; E-03 ineligible start denied |
| Evaluate programme access | trusted actor, current programme/relationship, status and applicable time | allocation, programme clock and policy facts | distinct programme clocks, role and scope; access not implied by payment alone | authorised decision and safe reason or unavailable | E-04 cross-account access; E-05 unverified payment |
| Remove programme and calculate credit | authorised organisation actor, paid weighted progress evidence and current programme | entitlement, unit/version snapshot, credit event and original expiry | ≤20% full, >20–50% half, >50% none using exact fraction and actual version; eligible standard credit automatic; suspension is not removal | local attributable removal and calculated eligible credit; unresolved original expiry cannot be guessed | E-06 exact 20% and 50%; E-07 removal before FQP start needs decision |
| Apply available credit | same organisation, eligible programme/pathway and current policy | individual credit fractions, original expiries and consumption references | each half keeps own expiry; combine only while both valid; FQP must be same FQP and role pathway; protect against concurrent reuse | one attributable application or safe failure; no value/expiry invented | E-08 earlier half expires; E-09 FQP pathway mismatch; E-10 simultaneous use |

## Open dependencies and implementation boundary

Credit use at exact expiry, pre-start FQP removal expiry, fractional accounting/value and current programme-version mapping remain open. Exceptional access extension needs case-by-case Founder or Platform Super Admin approval, not approval of ordinary credit.

Resolve exact field types, per-resource policy, error and transaction interfaces, test fixtures, approved packages and environment before authorising development. Do not infer execution, provider integrations, passed tests or release from this document.
